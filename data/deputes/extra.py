"""Faits supplémentaires de la page Députés. Aucun montant saisi ici : tout est lu dans les fichiers.

Jointure des personnes : prénom + nom normalisés (sans accent, apostrophe et tiret devenus espaces) + date de naissance.
"""
from __future__ import annotations

import csv
import html
import json
import re
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date
from pathlib import Path

UNPUB = "[Données non publiées]"


def cle_nom(prenom: str, nom: str) -> str:
    s = f"{prenom or ''} {nom or ''}"
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("’", " ").replace("'", " ").replace("-", " ")
    s = re.sub(r"[^A-Za-z ]", " ", s)
    return re.sub(r"\s+", " ", s).strip().upper()


def personne(prenom: str, nom: str, naissance: str | None) -> str:
    return f"{cle_nom(prenom, nom)}|{naissance or ''}"


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.lower()


def fonction_exec(libelle: str) -> str | None:
    """maire, adjoint ou président (y compris vice-président). None si simple conseiller."""
    f = _norm(libelle)
    if not f.strip():
        return None
    if "adjoint" in f and "maire" in f:
        return "adjoint"
    if re.search(r"\bmaire\b", f):
        return "maire"
    if "president" in f:
        return "president"
    return None


def classer_mandat(source: str, fonction: str) -> dict:
    """inc = incompatibilité applicable maintenant. tr = clause transitoire des conseils départementaux."""
    if source == "rne-maire":
        return {"inc": True, "tr": False, "f": "Maire"}
    kind = fonction_exec(fonction)
    if source == "rne-cm":
        return {"inc": kind in ("maire", "adjoint"), "tr": False, "f": fonction or "Conseiller municipal"}
    if source == "rne-epci":
        return {"inc": kind == "president", "tr": False, "f": fonction or "Conseiller communautaire"}
    if source == "rne-cr":
        return {"inc": kind == "president", "tr": False, "f": fonction or "Conseiller régional"}
    if source == "rne-cd":
        # LO141-1, rédaction 2025 : la partie conseils départementaux s'applique au prochain renouvellement général.
        return {"inc": False, "tr": kind == "president", "f": fonction or "Conseiller départemental"}
    raise ValueError(source)


def cout_par_vote(brut: float, jours: int, pris: int) -> float | None:
    """Indemnité mensuelle brute × mois / scrutins où un vote est enregistré à son nom. None si aucun vote."""
    if pris <= 0 or jours <= 0:
        return None
    mois = jours / (365.25 / 12)
    return round(brut * mois / pris, 2)


def _lt(el) -> str:
    return el.tag.split("}")[-1]


def _clean(text: str | None) -> str:
    s = (text or "").strip()
    if not s or s == UNPUB:
        return ""
    return re.sub(r"\s+", " ", s)


def _nombre(texte: str) -> float | None:
    try:
        return round(float(texte.replace("\u00a0", " ").replace(" ", "").replace(",", ".")), 2)
    except ValueError:
        return None


def _mois_annee(texte: str | None) -> tuple[int | None, int | None]:
    """« 06/2022 » → (6, 2022). « 2022 » → (None, 2022). Texte absent ou illisible → (None, None)."""
    m = re.fullmatch(r"(?:(\d{1,2})/)?(\d{4})", (texte or "").strip())
    return (int(m.group(1)) if m and m.group(1) else None, int(m.group(2)) if m else None)


def _annee_partielle(annee: str, debut: str | None, fin: str | None) -> bool:
    """Vrai si la source montre que l'activité a commencé après janvier ou fini avant décembre de cette année."""
    mois_debut, an_debut = _mois_annee(debut)
    mois_fin, an_fin = _mois_annee(fin)
    commence_en_cours = an_debut == int(annee) and mois_debut is not None and mois_debut > 1
    finit_en_cours = an_fin == int(annee) and mois_fin is not None and mois_fin < 12
    return commence_en_cours or finit_en_cours


def _enfant_texte(item, nom: str) -> str | None:
    for el in item:
        if _lt(el) == nom:
            return _clean(el.text) or None
    return None


def _montants(item) -> tuple[list[list], str | None]:
    """Tous les couples année / montant publiés, du plus ancien au plus récent : [année, montant, partielle (0/1)]. Plus brut ou net."""
    brut = ""
    annee = None
    paires: list[tuple[str, float]] = []
    for el in item.iter():
        t = _lt(el)
        tx = _clean(el.text)
        if t == "brutNet" and tx:
            brut = tx
        elif t == "annee" and tx:
            annee = tx
        elif t == "montant" and tx and annee:
            valeur = _nombre(tx)
            if valeur is not None:
                paires.append((annee, valeur))
            annee = None
    debut, fin = _enfant_texte(item, "dateDebut"), _enfant_texte(item, "dateFin")
    annees = [[int(a), v, int(_annee_partielle(a, debut, fin))] for a, v in sorted(paires)]
    return annees, brut or None


def _ligne(item, kind: str, champs: tuple[str, ...]) -> dict | None:
    trouve: dict[str, str] = {}
    for el in item.iter():
        t = _lt(el)
        tx = _clean(el.text)
        if tx and t not in trouve:
            trouve[t] = tx
    parts = [trouve[k] for k in champs if trouve.get(k)]
    if any(UNPUB in p for p in parts):
        if kind != "part":
            return None
        parts = [p for p in parts if UNPUB not in p]
    if not parts and not (kind == "part" and trouve.get("evaluation")):
        return None
    annees, brut = _montants(item)
    # L'évaluation d'une participation (valeur de parts) n'est pas un revenu : on la qualifie, on ne la mélange pas au libellé.
    if kind == "part" and trouve.get("evaluation"):
        ev = trouve["evaluation"].replace("\u00a0", " ").replace(" ", "").replace(",", ".")
        try:
            ev_n = f"{float(ev):,.2f}".replace(",", " ").replace(".", ",")
            ev_n = ev_n.rstrip("0").rstrip(",")
        except ValueError:
            ev_n = trouve["evaluation"]
        base = ", ".join(parts) if parts else "société non nommée"
        ligne = {"k": kind, "t": f"{base} (évaluation déclarée : {ev_n} €)"[:200]}
    else:
        ligne = {"k": kind, "t": ", ".join(parts)[:200]}
    if annees:
        ligne["ys"] = annees
        if brut:
            ligne["bn"] = brut
    return ligne


def _items(node) -> list:
    out = []
    for bloc in node:
        if _lt(bloc) != "items":
            continue
        for it in bloc:
            if _lt(it) == "items":
                out.append(it)
    return out


_KINDS = {
    "activProfCinqDerniereDto": ("act", ("description", "employeur")),
    "activConsultantDto": ("cons", ("description", "employeur")),
    "mandatElectifDto": ("man", ("descriptionMandat",)),
    "activProfConjointDto": ("conj", ("activiteProf", "employeurConjoint")),
    "collaborateurDto": ("col", ("nom", "employeur", "descriptionActivite")),
    "participationFinanciereDto": ("part", ("nomSociete", "commentaire")),
    "participationDirigeantDto": ("dir", ("nomSociete", "descriptionActivite")),
}


def _date_depot(el) -> str:
    for e in el.iter():
        if _lt(e) == "dateDepot" and _clean(e.text):
            return _clean(e.text)
    return ""


def _declarant(el) -> tuple[str, str]:
    prenom = nom = ""
    for c in el:
        if _lt(c) != "general":
            continue
        for e in c.iter():
            t = _lt(e)
            tx = _clean(e.text)
            if t == "prenom" and tx and not prenom:
                prenom = tx
            elif t == "nom" and tx and not nom:
                nom = tx
    return prenom, nom


def lire_hatvp(path: Path) -> dict[str, list]:
    """Dernière déclaration dont le mandat est « Député », par prénom + nom. Pas le patrimoine."""
    if not path.exists():
        return {}
    meilleur: dict[str, tuple[str, list]] = {}
    for _ev, el in ET.iterparse(path, events=("end",)):
        if _lt(el) != "declaration":
            continue
        mandat = ""
        for e in el.iter():
            if _lt(e) == "typeMandat" and e.text and "éput" in e.text:
                mandat = e.text
                break
        if "éput" not in mandat:
            el.clear()
            continue
        prenom, nom = _declarant(el)
        if not prenom or not nom:
            el.clear()
            continue
        lignes = []
        for c in el:
            spec = _KINDS.get(_lt(c))
            if not spec:
                continue
            kind, champs = spec
            for it in _items(c):
                ligne = _ligne(it, kind, champs)
                if ligne:
                    lignes.append(ligne)
        cle = cle_nom(prenom, nom)
        depot = _date_depot(el)
        prev = meilleur.get(cle)
        if prev is None or depot >= prev[0]:
            meilleur[cle] = (depot, lignes[:24])
        el.clear()
    return {k: v[1] for k, v in meilleur.items()}


def _rows(path: Path):
    with path.open(encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter=";")


def lire_rne(raw: Path, cles: set[str]) -> dict[str, list]:
    """Mandats locaux des députés déjà connus, indexés par prénom + nom + date de naissance."""
    out: dict[str, list] = defaultdict(list)

    def add(source: str, row: dict, lieu: str, fonction: str, debut: str):
        cle = personne(row["Prénom de l'élu"], row["Nom de l'élu"], row["Date de naissance"])
        if cle not in cles:
            return
        flag = classer_mandat(source, fonction)
        if source != "rne-maire" and not flag["inc"] and not flag["tr"] and not (fonction or "").strip():
            # Conseiller sans fonction exécutive : on le garde, une seule fois par lieu.
            pass
        item = {"s": source, "l": lieu, "f": flag["f"], "deb": debut or "", "inc": flag["inc"]}
        if flag["tr"]:
            item["tr"] = True
        if item not in out[cle]:
            out[cle].append(item)

    for row in _rows(raw / "elus-maire.csv"):
        add("rne-maire", row, row["Libellé de la commune"], "Maire", row["Date de début de la fonction"] or row["Date de début du mandat"])
    for row in _rows(raw / "elus-cm.csv"):
        add("rne-cm", row, row["Libellé de la commune"], row["Libellé de la fonction"], row["Date de début de la fonction"] or row["Date de début du mandat"])
    for row in _rows(raw / "elus-epci.csv"):
        add("rne-epci", row, row["Libellé de l'EPCI"], row["Libellé de la fonction"], row["Date de début de la fonction"] or row["Date de début du mandat"])
    for row in _rows(raw / "elus-cd.csv"):
        add("rne-cd", row, row["Libellé du département"], row["Libellé de la fonction"], row["Date de début de la fonction"] or row["Date de début du mandat"])
    for row in _rows(raw / "elus-cr.csv"):
        add("rne-cr", row, row["Libellé de la région"], row["Libellé de la fonction"], row["Date de début de la fonction"] or row["Date de début du mandat"])
    return out


def _texte(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def lire_deports(z: zipfile.ZipFile) -> dict[str, list]:
    out: dict[str, list] = defaultdict(list)
    for n in z.namelist():
        if "/deport/" not in n or not n.endswith(".json"):
            continue
        d = json.loads(z.read(n))["deport"]
        if str(d.get("legislature")) != "17":
            continue
        cible = (d.get("cible") or {}).get("referenceTextuelle") or ""
        out[d["refActeur"]].append({
            "d": (d.get("datePublication") or "")[:10],
            "c": cible,
            "t": _texte(d.get("explication") or ""),
        })
    return out


def lire_missions(z: zipfile.ZipFile) -> dict[str, list]:
    organes = {}
    for n in z.namelist():
        if n.startswith("json/organe/") and n.endswith(".json"):
            o = json.loads(z.read(n))["organe"]
            organes[o["uid"]] = o
    out: dict[str, list] = defaultdict(list)
    for n in z.namelist():
        if not n.startswith("json/acteur/") or not n.endswith(".json"):
            continue
        a = json.loads(z.read(n))["acteur"]
        uid = a["uid"]["#text"]
        mandats = a["mandats"]["mandat"]
        if isinstance(mandats, dict):
            mandats = [mandats]
        for m in mandats:
            if m.get("dateFin"):
                continue
            t = m.get("typeOrgane")
            if t not in ("GOUVERNEMENT", "MINISTERE"):
                continue
            ref = (m.get("organes") or {}).get("organeRef")
            if isinstance(ref, list):
                ref = ref[0] if ref else None
            if isinstance(ref, dict):
                ref = ref.get("#text")
            lib = (organes.get(ref) or {}).get("libelle") or t if isinstance(ref, str) else t
            if "République" in lib:
                continue
            q = (m.get("infosQualite") or {}).get("codeQualite") or ""
            out[uid].append({"o": lib, "q": q, "d": (m.get("dateDebut") or "")[:10], "k": t})
    return out


HORS_DE_FRANCE = "Français établis hors de France"


def _mandats(acteur: dict) -> list[dict]:
    mandats = acteur["mandats"]["mandat"]
    return [mandats] if isinstance(mandats, dict) else mandats


def _mandats_assemblee(path: Path, legislature: str = "17"):
    """(acteur, mandat de député de la législature) pour chaque mandat lu dans AMO30."""
    z = zipfile.ZipFile(path)
    for nom in z.namelist():
        if not nom.startswith("json/acteur/") or not nom.endswith(".json"):
            continue
        acteur = json.loads(z.read(nom))["acteur"]
        for m in _mandats(acteur):
            if m.get("typeOrgane") == "ASSEMBLEE" and str(m.get("legislature")) == legislature:
                yield acteur, m


def _occupe_au(mandat: dict, jour: str) -> bool:
    fin = (mandat.get("dateFin") or "")[:10]
    return mandat["dateDebut"][:10] <= jour and (not fin or fin > jour)


def lire_sieges_vacants(path: Path, jour: str) -> list[dict]:
    """Circonscriptions sans député au jour donné : le dernier titulaire, la date et la cause de fin de mandat (champs AMO30)."""
    par_circo: dict[tuple[str, int], list[tuple[dict, dict]]] = defaultdict(list)
    for acteur, m in _mandats_assemblee(path):
        lieu = m["election"]["lieu"]
        par_circo[(lieu.get("numDepartement") or "", int(lieu["numCirco"]))].append((acteur, m))
    vacants = []
    for mandats in par_circo.values():
        if any(_occupe_au(m, jour) for _, m in mandats if m["dateDebut"][:10] <= jour):
            continue
        acteur, m = max(mandats, key=lambda am: am[1].get("dateFin") or "")
        lieu, ident = m["election"]["lieu"], acteur["etatCivil"]["ident"]
        hors_de_france = lieu["regionType"] == HORS_DE_FRANCE
        vacants.append({
            "civ": ident["civ"], "prenom": ident["prenom"], "nom": ident["nom"],
            "d": HORS_DE_FRANCE if hors_de_france else lieu["departement"], "dn": lieu.get("numDepartement"), "c": int(lieu["numCirco"]),
            "fin": m["dateFin"][:10], "cause": m["mandature"].get("causeFin"),
        })
    return sorted(vacants, key=lambda v: (v["fin"], v["nom"]))


def lire_anciennete(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    z = zipfile.ZipFile(path)
    out = {}
    for n in z.namelist():
        if not n.startswith("json/acteur/") or not n.endswith(".json"):
            continue
        a = json.loads(z.read(n))["acteur"]
        uid = a["uid"]["#text"]
        mandats = a["mandats"]["mandat"]
        if isinstance(mandats, dict):
            mandats = [mandats]
        legs = set()
        debuts = []
        for m in mandats:
            if m.get("typeOrgane") != "ASSEMBLEE":
                continue
            if m.get("legislature"):
                legs.add(str(m["legislature"]))
            if m.get("dateDebut"):
                debuts.append(m["dateDebut"][:10])
        if legs:
            out[uid] = {"n": len(legs), "d": min(debuts) if debuts else None}
    return out


def _auteur(obj: dict) -> str | None:
    q = obj.get("question") or obj
    auteur = q.get("auteur") or {}
    ident = auteur.get("identite") or {}
    ref = ident.get("acteurRef") or auteur.get("acteurRef")
    return ref if isinstance(ref, str) else None


def compter_questions(path: Path, ids: set[str]) -> dict[str, int]:
    c: dict[str, int] = defaultdict(int)
    if not path.exists():
        return c
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if not n.endswith(".json"):
            continue
        ref = _auteur(json.loads(z.read(n)))
        if ref in ids:
            c[ref] += 1
    return c


def profession(libelle: str | None) -> str | None:
    if not libelle:
        return None
    return re.sub(r"^\(\d+\)\s*-\s*", "", libelle).strip() or None


def age_au(naissance: str | None, jour: str) -> int | None:
    if not naissance:
        return None
    n = date.fromisoformat(naissance)
    j = date.fromisoformat(jour)
    return j.year - n.year - ((j.month, j.day) < (n.month, n.day))


def enrichir(raw: Path, deps: dict, jour: str, dernier_scrutin: str) -> dict[str, dict]:
    """deps : uid → {prenom, nom, naiss}. Retourne uid → champs ajoutés, sans le coût (calculé par le script principal)."""
    cles = {personne(d["prenom"], d["nom"], d.get("naiss")) for d in deps.values()}
    rne = lire_rne(raw, cles)
    hat = lire_hatvp(raw / "declarations.xml")
    z = zipfile.ZipFile(raw / "amo10.zip")
    deports = lire_deports(z)
    missions = lire_missions(z)
    ancien = lire_anciennete(raw / "amo30.zip")
    ids = set(deps)
    qe = compter_questions(raw / "questions.zip", ids)
    qg = compter_questions(raw / "qag.zip", ids)
    qo = compter_questions(raw / "qosd.zip", ids)
    fin = date.fromisoformat(dernier_scrutin)
    out = {}
    for uid, dep in deps.items():
        loc = list(rne.get(personne(dep["prenom"], dep["nom"], dep.get("naiss")), []))
        # Un maire est aussi dans le fichier des conseillers municipaux : on retire le doublon de la même commune.
        maires = {x["l"] for x in loc if x["s"] == "rne-maire"}
        loc = [x for x in loc if not (x["s"] == "rne-cm" and x["l"] in maires)]
        ht = hat.get(cle_nom(dep["prenom"], dep["nom"]), [])
        deb = date.fromisoformat(dep["debut"])
        out[uid] = {
            "ag": age_au(dep.get("naiss"), jour),
            "lo": loc,
            "inc": any(x["inc"] for x in loc),
            "ht": ht,
            "qs": [qe.get(uid, 0), qg.get(uid, 0), qo.get(uid, 0)],
            "dx": deports.get(uid, []),
            "ms": missions.get(uid, []),
            "al": [ancien.get(uid, {}).get("n"), ancien.get(uid, {}).get("d")],
            "jr": max(0, (fin - deb).days),
        }
    return out
