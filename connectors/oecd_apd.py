"""OCDE — APD de la France par receveur (DAC2A), API SDMX publique sans clé.

URL : https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC2A,1.7/FRA..<mesure>.USD.V
Mesures : 206 net, 240 brut, 201 dons, 204 prêts bruts, 205 remboursements, 106 multilatéral imputé, 216 humanitaire.
--since AAAA → startPeriod (défaut 2020). Retries/backoff via base.http_get (l'API OCDE limite le débit : 429).
Sorties :
  data/raw/dac2a_<mesure>.csv (brut, consommé par tools/build_aides.py)
  data/international/apd_receveurs_<debut>_<fin>.{json,csv} (normalisé, long : receveur × année × mesure)
  data/international/apd_multilaterales.{json,csv} (organisations : Commission européenne, FED, IDA, UNRWA, HCR…)
Receveurs : pays (ISO3), agrégats régionaux (F, F6…), organisations multilatérales (codes 1UN…, 4EU…, 5WB…).
"""
from __future__ import annotations
import csv
import io
import time

from .base import Report, http_get, now_iso, since_year, write_normalized, RAW, NORM, ROOT
from .registry import register

BASE = "https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC2A,1.7/FRA..{m}.USD.V?startPeriod={a}&endPeriod={b}&format=csvfilewithlabels"
MESURES = {"206": "net", "240": "brut", "201": "dons", "204": "prets_bruts", "205": "remboursements",
           "106": "multilateral_impute", "216": "humanitaire"}


def _kind(code: str) -> str:
    if code[:1].isdigit():
        return "organisation"
    if len(code) == 3 and code.isalpha() and code not in {"ACP", "LDC"}:
        return "pays"
    return "agregat"


@register("oecd_apd")
def fetch(since: str | None = None) -> Report:
    a, b = since_year(since, 2020), time.localtime().tm_year
    long_rows: list[dict] = []
    files = []
    try:
        for m, label in MESURES.items():
            raw = http_get(BASE.format(m=m, a=a, b=b), timeout=180, retries=4, backoff=3, revalidate=True)
            p = RAW / f"dac2a_{m}.csv"
            p.write_bytes(raw)
            files.append(p)
            for r in csv.DictReader(io.StringIO(raw.decode("utf-8"))):
                if not r.get("OBS_VALUE"):
                    continue
                long_rows.append({"receveur_code": r["RECIPIENT"], "receveur": r["Recipient"], "type": _kind(r["RECIPIENT"]),
                                  "annee": int(r["TIME_PERIOD"]), "mesure": label, "mesure_code": m,
                                  "valeur_musd": round(float(r["OBS_VALUE"]), 3)})
            time.sleep(1.5)  # politesse vis-à-vis du quota OCDE
        long_rows.sort(key=lambda r: (r["type"], r["receveur_code"], r["mesure_code"], r["annee"]))
        fin = max(r["annee"] for r in long_rows)
        u = BASE.format(m="<mesure>", a=a, b=b)
        files += write_normalized(NORM / "international" / f"apd_receveurs_{a}_{fin}", long_rows, source="OCDE DAC2A (SDMX)",
                                  url=u, fiabilite="vérifié", unite="M USD courants", annee=f"{a}-{fin}",
                                  note="Format long. 'organisation' = contribution APD de la France à l'organisation (pas un pays).")
        multi = [r for r in long_rows if r["type"] == "organisation" and r["mesure"] == "net"]
        files += write_normalized(NORM / "international" / "apd_multilaterales", multi, source="OCDE DAC2A (SDMX)", url=u,
                                  fiabilite="vérifié", unite="M USD courants", annee=f"{a}-{fin}",
                                  note="Contributions nettes de la France aux organisations multilatérales (Commission européenne, FED, IDA, UNRWA, HCR, PAM…).")
        n_pays = len({r["receveur_code"] for r in long_rows if r["type"] == "pays"})
        return Report("oecd_apd", True, now_iso(), since=str(a), files=[str(p.relative_to(ROOT)) for p in files],
                      records=len(long_rows), endpoint=u, notes=f"{n_pays} pays, {len(multi)} lignes multilatérales nettes, {a}–{fin}.")
    except Exception as e:  # noqa: BLE001
        return Report("oecd_apd", False, now_iso(), since=str(a), error=str(e), endpoint=BASE)
