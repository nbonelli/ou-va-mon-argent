#!/usr/bin/env python3
"""Page « Niches fiscales » (app/src/data/niches.json) : dépenses fiscales du PLF 2026, d'après le « Budget vert » (data.gouv.fr).
Lit data/fiscal/budget_vert_plf2026.csv (copie du fichier officiel ; `--verifier` le compare au fichier en ligne par empreinte SHA-256).
Colonnes utilisées : « Type dépense » = « Dépenses fiscales », « Impôt », « Code dépense », « Libellé », « Mission », et les montants
(euros dans le fichier, convertis en M€) « Exécution 2024 », « LFI 2025 (prévision 2025 si dépense fiscale) », « PLF 2026 (prévision 2026 si dépense fiscale) ».
Les valeurs « ε » (moins de 0,5 M€) et « nc » (non chiffrable) ne sont pas comptées.
Un dispositif peut occuper plusieurs lignes (cotations vertes différentes, montants déjà proratisés) : on agrège par « Code dépense »
avant de classer le top 12 et de compter les dispositifs (n_lignes, n_chiffrees). Rien n'est saisi à la main.
Lancer : python3 data/niches/build_niches.py [--verifier] [--rafraichir]
--rafraichir : si le CSV en ligne diffère, le remplacer puis réécrire niches.json.
S'il est identique, le JSON en place est conservé. Un invariant cassé n'écrit rien.
"""
import csv, io, json, hashlib, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from lib import invariants  # noqa: E402

R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / 'data'))
sys.path.insert(0, str(R))
SRC = R / 'data/fiscal/budget_vert_plf2026.csv'
JEU_BUDGET_VERT = 'https://www.data.gouv.fr/api/1/datasets/plf-2026-budget-vert/'
DEST = R / 'app/src/data/niches.json'


def indices(entete):
    def col(deb):
        return next(i for i, c in enumerate(entete) if c.replace('\n', ' ').strip().startswith(deb))
    return (col('Type dépense'), col('Mission'), col('Impôt'), col('Code dépense'), col('Libellé'),
            col('Exécution 2024'), col('LFI 2025'), col('PLF 2026'))

def val(s):
    s = (s or '').strip().replace('\u202f', '').replace('\xa0', '').replace(' ', '').replace(',', '.')
    try:
        return float(s) / 1e6  # le fichier est en euros
    except ValueError:
        return None


def somme_si_chiffree(valeurs):
    """Somme des montants chiffrés ; None si aucun n'est chiffré (« ε », « nc »)."""
    chiffres = [v for v in valeurs if v is not None]
    return sum(chiffres) if chiffres else None


def libelle_dispositif(libelles):
    """Libellé sans le suffixe de cotation verte (« - part rénovation énergétique 23% »)."""
    bases = {l.split(' - part')[0].strip() for l in libelles}
    return min(bases, key=len)


def agreger_par_code(lignes):
    """Un dispositif = un « Code dépense » : le Budget vert l'éclate parfois en plusieurs lignes selon la cotation."""
    par_code = {}
    for l in lignes:
        par_code.setdefault(l['code'], []).append(l)
    return [{
        'code': code,
        'libelle': libelle_dispositif([l['libelle'] for l in groupe]),
        'impot': groupe[0]['impot'],
        'mission': groupe[0]['mission'],
        'm2024': somme_si_chiffree([l['m2024'] for l in groupe]),
        'm2025': somme_si_chiffree([l['m2025'] for l in groupe]),
        'm2026': somme_si_chiffree([l['m2026'] for l in groupe]),
    } for code, groupe in par_code.items()]

def construire(raw: str) -> str:
    """JSON de la page. Lève si un invariant casse : l'appelant n'écrit alors rien."""
    rows = list(csv.reader(io.StringIO(raw), delimiter=';'))
    iT, iM, iI, iC, iL, i24, i25, i26 = indices(rows[0])
    niches = []
    for r in rows[1:]:
        if len(r) <= i26 or r[iT].strip() != 'Dépenses fiscales':
            continue
        m26 = val(r[i26])
        niches.append({'code': r[iC].strip(), 'libelle': ' '.join(r[iL].split()), 'impot': r[iI].strip(), 'mission': r[iM].strip(),
                       'm2024': val(r[i24]), 'm2025': val(r[i25]), 'm2026': m26})
    chiffrees = [n for n in niches if n['m2026'] is not None]
    total = sum(n['m2026'] for n in chiffrees)
    par_impot = {}
    for n in chiffrees:
        par_impot[n['impot']] = par_impot.get(n['impot'], 0) + n['m2026']
    dispositifs = agreger_par_code(niches)
    dispositifs_chiffres = [d for d in dispositifs if d['m2026'] is not None]
    top = sorted(dispositifs_chiffres, key=lambda n: -n['m2026'])[:12]
    unite = 'entites'  # un dispositif = un « Code dépense » (le fichier peut l'éclater en plusieurs lignes)
    invariants.unite_de_comptage(unite, 'niches : décompte des dispositifs')
    invariants.cles_uniques(dispositifs, 'code', 'niches : un dispositif par « Code dépense »')
    invariants.cles_uniques(top, 'code', 'niches : top 12 sans dispositif en double')
    invariants.somme_egale_total([d['m2026'] for d in dispositifs_chiffres], total, 1e-6, 'niches : somme des dispositifs chiffrés = total')
    invariants.somme_egale_total(par_impot.values(), total, 1e-6, 'niches : somme par impôt = total')
    out = {
        'meta': {'note': 'Généré par data/niches/build_niches.py. Aucun chiffre saisi à la main.',
                 'source': 'Budget vert du projet de loi de finances pour 2026 (ministère de l’Économie et des Finances), lignes « Dépenses fiscales »',
                 'source_url': 'https://www.data.gouv.fr/datasets/plf-2026-budget-vert', 'annee': 'PLF 2026 (prévision)', 'unite': 'millions d’euros',
                 'unite_comptage': unite},
        'total_meur': round(total, 1), 'total_2025_meur': round(sum(n['m2025'] or 0 for n in chiffrees), 1),
        'n_lignes': len(dispositifs), 'n_chiffrees': len(dispositifs_chiffres),
        'par_impot_meur': {k: round(v, 1) for k, v in sorted(par_impot.items(), key=lambda kv: -kv[1])},
        'top': top,
        'part_des_12_premieres_pct': round(100 * sum(n['m2026'] for n in top) / total, 1),
    }
    return json.dumps(out, ensure_ascii=False, indent=1) + '\n', out


def csv_officiel() -> tuple[str, bytes]:
    from connectors.base import http_get, http_get_json
    api = http_get_json(JEU_BUDGET_VERT, timeout=60, revalidate=True)
    res = [x for x in api.get('resources') or [] if (x.get('format') or '').lower() == 'csv']
    if len(res) != 1 or not res[0].get('url'):
        raise SystemExit(f'budget vert : {len(res)} CSV')
    return res[0]['url'], http_get(res[0]['url'], timeout=180, retries=3, revalidate=True)


def ecrire(raw: str) -> None:
    texte, out = construire(raw)
    DEST.write_text(texte, encoding='utf-8')
    print('écrit', DEST, '| total', out['total_meur'], 'M€ |', out['n_chiffrees'], 'chiffrées sur', out['n_lignes'])


def main() -> None:
    if '--rafraichir' in sys.argv:
        url, en_ligne = csv_officiel()
        identique = hashlib.sha256(en_ligne).hexdigest() == hashlib.sha256(SRC.read_bytes()).hexdigest()
        print('fichier en ligne', url)
        print('identique à la copie locale :', identique)
        if identique:
            print('niches : CSV identique, JSON conservé')
            return
        ecrire(en_ligne.decode('utf-8-sig').lstrip('\ufeff'))
        SRC.write_bytes(en_ligne)
        print('CSV remplacé')
        return
    ecrire(SRC.read_text(encoding='utf-8-sig').lstrip('\ufeff'))
    if '--verifier' in sys.argv:
        url, en_ligne = csv_officiel()
        identique = hashlib.sha256(en_ligne).hexdigest() == hashlib.sha256(SRC.read_bytes()).hexdigest()
        print('fichier en ligne', url)
        print('identique à la copie locale :', identique)


if __name__ == '__main__':
    main()
