#!/usr/bin/env python3
"""Notes pour la pull request du dimanche. N'écrit aucun JSON du site.

- Jaune européen : compare l'empreinte du PDF. Si elle change, le dit, et ne touche pas à europe.json.
- Marchés : note la date du dernier fichier mensuel DECP, sans le télécharger.
- DET2, barèmes, prix unitaires : rappel qu'ils ne sont pas réécrits.
"""
from __future__ import annotations

import hashlib
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))
from connectors.base import http_get, http_get_json  # noqa: E402

SHA_JAUNE = "1b79637b3dbd8815875a1cd5751f32e477f7013ad6f862fd7690e98abee0ff1a"
URL_JAUNE = (
    "https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1129751/file/"
    "13-Jaune%202027%20-%20Relations%20financi%C3%A8res%20avec%20l%27Union%20europ%C3%A9enne.pdf"
)
JEU_DECP = "https://www.data.gouv.fr/api/1/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides/"


def ligne(texte: str) -> None:
    print(texte)


def jaune() -> None:
    try:
        corps = http_get(URL_JAUNE, timeout=180, retries=2, revalidate=True)
    except Exception as e:
        ligne(f"- Europe : PDF non relu ({type(e).__name__}). europe.json inchangé.")
        return
    empreinte = hashlib.sha256(corps).hexdigest()
    if empreinte == SHA_JAUNE:
        ligne("- Europe : le PDF du Jaune a la même empreinte. europe.json inchangé.")
        return
    ligne(f"- Europe : le PDF du Jaune a changé (empreinte {empreinte[:12]}…). europe.json n'a pas été réécrit : relecture page par page.")


def marches() -> None:
    try:
        jeu = http_get_json(JEU_DECP, timeout=60, revalidate=True)
    except Exception as e:
        ligne(f"- Marchés : date du fichier DECP non lue ({type(e).__name__}). offre-unique.json inchangé.")
        return
    mensuels = []
    for r in jeu.get("resources") or []:
        titre = (r.get("title") or "").replace(".json", "")
        if (r.get("title") or "").startswith("decp-") and len(titre) == 12:
            mensuels.append(r)
    if not mensuels:
        ligne("- Marchés : aucun fichier mensuel DECP listé. offre-unique.json inchangé.")
        return
    dernier = max(mensuels, key=lambda r: r.get("last_modified") or "")
    ligne(
        f"- Marchés : dernier fichier listé « {dernier.get('title')} », modifié le {(dernier.get('last_modified') or '')[:10]}. "
        "Le mois n'est pas téléchargé. offre-unique.json inchangé."
    )


def main() -> None:
    ligne("## Ce que cette action n'a pas réécrit")
    ligne("")
    jaune()
    marches()
    ligne("- Détenteurs DET2 : pas de clé Webstat. Le CSV commité n'est pas retéléchargé. dette.json inchangé.")
    ligne("- Barèmes d'impôt et prix unitaires : pas de scrape. fiscalite-2026.json et prix-unitaires.json inchangés.")
    ligne("")
    ligne("Les JSON modifiés, s'il y en a, viennent des scripts déjà en place (députés, Eurostat, niches, simulateur, canaux OCDE).")


if __name__ == "__main__":
    main()
