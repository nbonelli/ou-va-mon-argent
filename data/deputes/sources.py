"""Dumps de la page Députés. Chaque fichier est relu avec un GET conditionnel.

Le barème REMUNERATION (fiche n° 7) n'est pas ici : ce n'est pas une API.
"""
from __future__ import annotations

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "data"))
sys.path.insert(0, str(RACINE))

from connectors.base import http_get_json  # noqa: E402
from lib.telecharger import vers_fichier  # noqa: E402

BASE = "https://data.assemblee-nationale.fr/static/openData/repository/17"
ZIPS = {
    "amo10": BASE + "/amo/deputes_actifs_mandats_actifs_organes/AMO10_deputes_actifs_mandats_actifs_organes.json.zip",
    "scrutins": BASE + "/loi/scrutins/Scrutins.json.zip",
    "agenda": BASE + "/vp/reunions/Agenda.json.zip",
    "amo30": BASE + "/amo/tous_acteurs_mandats_organes_xi_legislature/AMO30_tous_acteurs_tous_mandats_tous_organes_historique.json.zip",
    "questions": BASE + "/questions/questions_ecrites/Questions_ecrites.json.zip",
    "qag": BASE + "/questions/questions_gouvernement/Questions_gouvernement.json.zip",
    "qosd": BASE + "/questions/questions_orales_sans_debat/Questions_orales_sans_debat.json.zip",
}
HATVP = "https://www.hatvp.fr/livraison/merge/declarations.xml"
JEU_RNE = "https://www.data.gouv.fr/api/1/datasets/repertoire-national-des-elus-1/"
# Titre data.gouv → nom lu par extra.lire_rne. Un seul fichier par titre.
CIBLES_RNE = (
    ("elus-maire.csv", "elus-maires"),
    ("elus-cm.csv", "elus-conseillers-municipaux"),
    ("elus-epci.csv", "elus-conseillers-communautaires"),
    ("elus-cd.csv", "elus-conseillers-departementaux"),
    ("elus-cr.csv", "elus-conseillers-regionaux"),
)


def choisir_rne(resources: list[dict]) -> dict[str, dict]:
    """Un CSV local par famille d'élus. Lève SystemExit si le jeu est ambigu."""
    choisis = {}
    for nom, debut in CIBLES_RNE:
        hits = [r for r in resources if (r.get("title") or "").startswith(debut)]
        if len(hits) != 1:
            titres = [r.get("title") for r in hits]
            raise SystemExit(f"RNE : {debut!r} correspond à {len(hits)} fichiers ({titres})")
        if not hits[0].get("url"):
            raise SystemExit(f"RNE : {debut!r} sans URL")
        choisis[nom] = hits[0]
    return choisis


def date_snapshot(jeu: dict) -> str:
    """Date AAAA-MM-JJ du jeu data.gouv (last_modified), pas une date écrite en dur."""
    jour = (jeu.get("last_modified") or "")[:10]
    if len(jour) != 10 or jour[4] != "-" or jour[7] != "-":
        raise SystemExit("RNE : last_modified absent")
    return jour


def preparer(raw: Path) -> str:
    """Télécharge les dumps. Retourne la date du snapshot RNE. N'écrit pas le JSON de la page."""
    raw.mkdir(parents=True, exist_ok=True)
    for nom, url in ZIPS.items():
        if vers_fichier(url, raw / f"{nom}.zip", timeout=300):
            print("changé", nom, file=sys.stderr)
    if vers_fichier(HATVP, raw / "declarations.xml", timeout=300):
        print("changé declarations.xml", file=sys.stderr)
    jeu = http_get_json(JEU_RNE, timeout=60, revalidate=True)
    jour = date_snapshot(jeu)
    for nom, ressource in choisir_rne(jeu.get("resources") or []).items():
        if vers_fichier(ressource["url"], raw / nom, timeout=180):
            print("changé", nom, file=sys.stderr)
    (raw / "rne-date.txt").write_text(jour + "\n", encoding="utf-8")
    return jour
