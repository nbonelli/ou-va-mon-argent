"""Télécharge une URL vers un fichier, sans le réécrire si les octets sont les mêmes.

Utilise connectors.base.http_get(..., revalidate=True) : If-None-Match / If-Modified-Since,
un 304 renvoie la copie en cache. Le fichier de destination n'est remplacé qu'après
réception complète (écriture temporaire, puis rename).
"""
from __future__ import annotations

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
if str(RACINE) not in sys.path:
    sys.path.insert(0, str(RACINE))

from connectors.base import http_get  # noqa: E402


def vers_fichier(url: str, dest: Path, timeout: int = 180) -> bool:
    """Écrit dest. Retourne True si les octets ont changé."""
    corps = http_get(url, timeout=timeout, retries=3, revalidate=True)
    if dest.exists() and dest.read_bytes() == corps:
        return False
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporaire = dest.with_suffix(dest.suffix + ".tmp")
    temporaire.write_bytes(corps)
    temporaire.replace(dest)
    return True
