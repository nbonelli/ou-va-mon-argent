"""Choix du snapshot RNE. Lancer : python3 -m unittest data/deputes/test_sources.py"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sources  # noqa: E402


def ressource(titre: str) -> dict:
    return {"title": titre, "url": "https://example/" + titre, "last_modified": "2026-11-20T10:52:15+00:00"}


CLASSE = [
    ressource("elus-maires-mai.csv"),
    ressource("elus-conseillers-municipaux-cm.csv"),
    ressource("elus-conseillers-communautaires-epci.csv"),
    ressource("elus-conseillers-departementaux-cd.csv"),
    ressource("elus-conseillers-regionaux-cr.csv"),
    ressource("elus-deputes-dep.csv"),
    ressource("elus-senateurs-sen.csv"),
]


class TestRne(unittest.TestCase):
    def test_cinq_fichiers(self):
        choisis = sources.choisir_rne(CLASSE)
        self.assertEqual(set(choisis), {"elus-maire.csv", "elus-cm.csv", "elus-epci.csv", "elus-cd.csv", "elus-cr.csv"})
        self.assertTrue(choisis["elus-maire.csv"]["url"].endswith("elus-maires-mai.csv"))

    def test_titre_ambigu(self):
        with self.assertRaises(SystemExit):
            sources.choisir_rne(CLASSE + [ressource("elus-maires-autre.csv")])

    def test_date(self):
        self.assertEqual(sources.date_snapshot({"last_modified": "2026-11-20T10:52:15.875000+00:00"}), "2026-11-20")

    def test_date_absente(self):
        with self.assertRaises(SystemExit):
            sources.date_snapshot({})


if __name__ == "__main__":
    unittest.main()
