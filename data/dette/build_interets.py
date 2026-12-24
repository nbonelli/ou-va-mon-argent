#!/usr/bin/env python3
"""Bloc « Ce que coûte la dette chaque année » (app/src/data/dette-interets.json).

Contour principal : intérêts (opération D.41, « intérêts à payer ») versés par
toutes les administrations publiques (S13 : État, collectivités locales,
Sécurité sociale), en comptabilité nationale. Source : Eurostat, jeu
gov_10a_main, API JSON-stat sans clé. Fichiers bruts archivés dans
data/dette/raw/eurostat-gov_10a_main-*.json.

Repères tirés du même jeu, même année : part du PIB (unité PC_GDP) et total des
dépenses des administrations publiques (TE).

Comparaison avec le budget de l'État (comptabilité budgétaire) :
- exécution 2025 : PLRG 2025, annexe 1 (crédits de paiement constatés) ;
- loi de finances 2026 : LFI 2026 (crédits de paiement votés) ;
- projet de loi de finances 2027 : PLF 2027 (crédits de paiement proposés).
Programme 117 « Charge de la dette et trésorerie de l'État » ; la mission
« Engagements financiers de l'État » est plus large (garanties, épargne,
dette de SNCF Réseau reprise par l'État, etc.).

Contrôles (le script s'arrête si l'un échoue) :
- chaque année de 2005 à la dernière année publiée a une valeur D.41 (S13) ;
- la part du PIB et le total des dépenses existent pour la dernière année ;
- les fichiers budgétaires contiennent le programme 117 et la mission.

Lancer : python3 data/dette/build_interets.py

Au lancement, les quatre JSON Eurostat sont retéléchargés (GET conditionnel).
Un échec arrête le script avant d'écrire le JSON de la page.
"""
from __future__ import annotations

import csv
import json
import pathlib
import sys

R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "data"))
from lib.telecharger import vers_fichier  # noqa: E402

RAW = R / "data/dette/raw"
PREMIERE_ANNEE = 2005
_EUROSTAT = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_main"
_Q = "format=JSON&lang=fr&geo=FR&sinceTimePeriod=2005"
EUROSTAT = {
    "eurostat-gov_10a_main-D41PAY-S13.json": f"{_EUROSTAT}?{_Q}&sector=S13&na_item=D41PAY&unit=MIO_EUR",
    "eurostat-gov_10a_main-D41PAY-S1311.json": f"{_EUROSTAT}?{_Q}&sector=S1311&na_item=D41PAY&unit=MIO_EUR",
    "eurostat-gov_10a_main-D41PAY-S13-PC_GDP.json": f"{_EUROSTAT}?{_Q}&sector=S13&na_item=D41PAY&unit=PC_GDP",
    "eurostat-gov_10a_main-TE-S13.json": f"{_EUROSTAT}?{_Q}&sector=S13&na_item=TE&unit=MIO_EUR",
}
SORTIES = (R / "app/src/data/dette-interets.json", R / "app/public/dette-interets.json")

PROGRAMME_117 = "Charge de la dette"
MISSION = "Engagements financiers"


def arret(message: str) -> None:
    sys.exit(f"build_interets : {message}")


def serie_eurostat(nom: str) -> tuple[dict[int, float], str]:
    """Année -> valeur, et date de mise à jour du jeu (AAAA-MM-JJ)."""
    d = json.loads((RAW / nom).read_text(encoding="utf-8"))
    index = d["dimension"]["time"]["category"]["index"]
    valeurs = d["value"]
    serie = {int(an): valeurs[str(i)] for an, i in index.items() if str(i) in valeurs}
    maj = next((a.get("date", "") for a in d.get("extension", {}).get("annotation", [])
                if a.get("type") == "DISSEMINATION_TIMESTAMP_DATA"), "")
    return serie, maj[:10]


def programmes_budget(chemin: pathlib.Path, delim: str, colonne_cp: str) -> dict[str, float]:
    """Crédits de paiement (euros) de la mission « Engagements financiers » et de ses programmes."""
    montants: dict[str, float] = {}
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        for ligne in csv.DictReader(f, delimiter=delim):
            mission = ligne.get("Mission") or ligne.get("mission") or ""
            if not mission.startswith(MISSION):
                continue
            programme = ligne.get("Programme") or ligne.get("programme") or ""
            niveau = ligne.get("niveau", "programme" if programme else "mission")
            cle = "mission" if niveau == "mission" else programme
            montants[cle] = montants.get(cle, 0.0) + float(ligne[colonne_cp].replace(",", "."))
    if "mission" not in montants:
        montants["mission"] = sum(v for k, v in montants.items())
    return montants


def programme_117(montants: dict[str, float]) -> float:
    trouves = [v for k, v in montants.items() if k.startswith(PROGRAMME_117) and "SNCF" not in k]
    if len(trouves) != 1:
        arret(f"programme 117 introuvable ou ambigu : {list(montants)}")
    return trouves[0]


def md(euros: float) -> float:
    return round(euros / 1e9, 3)


def budget_etat() -> list[dict]:
    execution = programmes_budget(R / "data/simulateur/plrg2025-annexe1-etat-cp.csv", ";", "Depenses_constatees")
    lfi = programmes_budget(R / "data/raw/lfi-2026.csv", ",", "cp")
    plf = programmes_budget(R / "data/raw/plf-2027.csv", ",", "cp")
    return [
        {"annee": 2025, "statut": "exécuté",
         "libelle": "Budget de l’État 2025, dépenses constatées",
         "source": "Projet de loi relatif aux résultats de la gestion 2025 (PLRG), annexe 1, crédits de paiement",
         "source_url": "https://data.economie.gouv.fr/explore/dataset/projet-de-loi-relatif-aux-resultats-de-la-gestion-et-portant-approbation-des-comptes-de-lannee-plrg-2025/",
         "programme_117_md": md(programme_117(execution)), "mission_md": md(execution["mission"])},
        {"annee": 2026, "statut": "voté",
         "libelle": "Budget de l’État 2026, voté en loi de finances",
         "source": "Loi de finances 2026, état B (fichier Comptes Publics lfi-2026.csv)",
         "source_url": "https://comptespublics.fr/donnees/budget/lfi-2026.csv",
         "programme_117_md": md(programme_117(lfi)), "mission_md": md(lfi["mission"])},
        {"annee": 2027, "statut": "proposé",
         "libelle": "Budget de l’État 2027, proposé (projet de loi de finances)",
         "source": "Projet de loi de finances 2027 (fichier Comptes Publics plf-2027.csv)",
         "source_url": "https://comptespublics.fr/donnees/budget/plf-2027.csv",
         "programme_117_md": md(programme_117(plf)), "mission_md": md(plf["mission"])},
    ]


def telecharger_eurostat() -> None:
    for nom, url in EUROSTAT.items():
        if vers_fichier(url, RAW / nom, timeout=120):
            print("changé", nom, file=sys.stderr)


def main() -> None:
    telecharger_eurostat()
    d41, maj = serie_eurostat("eurostat-gov_10a_main-D41PAY-S13.json")
    d41_centrale, _ = serie_eurostat("eurostat-gov_10a_main-D41PAY-S1311.json")
    pct_pib, _ = serie_eurostat("eurostat-gov_10a_main-D41PAY-S13-PC_GDP.json")
    depenses, _ = serie_eurostat("eurostat-gov_10a_main-TE-S13.json")

    derniere = max(d41)
    manquantes = [a for a in range(PREMIERE_ANNEE, derniere + 1) if a not in d41]
    if manquantes:
        arret(f"années manquantes dans D.41 S13 : {manquantes}")
    for nom, serie in (("PC_GDP", pct_pib), ("TE", depenses), ("S1311", d41_centrale)):
        if derniere not in serie:
            arret(f"{nom} absent pour {derniere}")

    serie = [
        {"annee": a, "md": round(d41[a] / 1000, 3), "pct_pib": pct_pib.get(a)}
        for a in range(PREMIERE_ANNEE, derniere + 1)
    ]
    creux = min(serie, key=lambda p: p["md"])
    budget = budget_etat()
    execution_2025 = next(b for b in budget if b["annee"] == 2025)

    out = {
        "meta": {
            "note": "Généré par data/dette/build_interets.py. Aucun chiffre saisi à la main.",
            "source": "Eurostat, « Principaux agrégats des administrations publiques » (gov_10a_main), intérêts à payer (D.41), toutes les administrations publiques (S13)",
            "source_url": "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr",
            "licence": "Réutilisation libre avec mention de la source (Eurostat).",
            "maj": maj,
            "annee": derniere,
            "unite": "milliards d'euros",
            "perimetre": "Intérêts (D.41) payés par toutes les administrations publiques : État, collectivités locales et Sécurité sociale. Comptabilité nationale (droits constatés), intérêts consolidés entre administrations.",
        },
        "derniere": {
            "annee": derniere,
            "md": round(d41[derniere] / 1000, 3),
            "pct_pib": pct_pib[derniere],
            "depenses_publiques_md": round(depenses[derniere] / 1000, 3),
            "pct_depenses_publiques": round(d41[derniere] / depenses[derniere] * 100, 2),
            "administration_centrale_md": round(d41_centrale[derniere] / 1000, 3),
        },
        "creux": {"annee": creux["annee"], "md": creux["md"]},
        "serie": serie,
        "budget_etat": budget,
        "ecart_centrale_execution_md": round(d41_centrale[derniere] / 1000 - execution_2025["mission_md"], 3),
    }
    texte = json.dumps(out, ensure_ascii=False, indent=1) + "\n"
    for dest in SORTIES:
        dest.write_text(texte, encoding="utf-8")
    print(f"OK {derniere} : D.41 S13 = {out['derniere']['md']} Md€ ; creux {creux['annee']} = {creux['md']} Md€")
    for b in budget:
        print(f"  budget {b['annee']} ({b['statut']}) : P117 {b['programme_117_md']} ; mission {b['mission_md']}")


if __name__ == "__main__":
    main()
