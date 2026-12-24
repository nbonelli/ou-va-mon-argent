"""Construit app/public/simulateur.json à partir des fichiers officiels de data/simulateur/.

Sources (téléchargées le 4 déc. 2026, voir data/simulateur/SOURCES.md) :
- LFI 2026 (loi n° 2026-103 du 19 février 2026), état B : crédits de paiement par mission du budget général.
- INSEE, population au 1er janvier 2026 (provisoire).
- BCE, taux de change annuel moyen USD pour 1 EUR (EXR.A.USD.EUR.SP00.A).
Aucun chiffre n'est saisi à la main : tout est relu dans les fichiers.
"""
import csv, html, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'simulateur'
OUT = ROOT / 'app' / 'public' / 'simulateur.json'
# Date du dernier extrait déjà dans le JSON. --rafraichir ne la bouge que si un fichier source change.
EXTRAIT = '2026-12-04'
FICHIERS = {
    'lfi2026-texte-adopte.html': 'https://www.assemblee-nationale.fr/dyn/opendata/PRJLANR5L17BTA0227.html',
    'insee-population-1er-janvier.html': 'https://www.insee.fr/fr/statistiques/5225246',
    'bce-usd-eur-annuel.csv': 'https://data-api.ecb.europa.eu/service/data/EXR/A.USD.EUR.SP00.A?format=csvdata&startPeriod=2020',
    'plrg2025-annexe1-etat-cp.csv': 'https://data.economie.gouv.fr/api/v2/catalog/datasets/projet-de-loi-relatif-aux-resultats-de-la-gestion-et-portant-approbation-des-comptes-de-lannee-plrg-2025/attachments/annexe1_etat_cp_2025csv',
    'T_3307_fr.xlsx': 'https://www.insee.fr/fr/statistiques/fichier/8988847/T_3307_fr.xlsx',
}


class Rows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell, self.bold, self.in_td = [], None, [], False, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'tr':
            self.row = {'cells': [], 'bold': False}
        elif tag in ('td', 'th') and self.row is not None:
            self.in_td, self.cell = True, []
        if self.row is not None and self.in_td and ('GRAS' in (a.get('class') or '') or 'bold' in (a.get('style') or '') or tag in ('b', 'strong')):
            self.row['bold'] = True

    def handle_endtag(self, tag):
        if tag in ('td', 'th') and self.row is not None and self.in_td:
            self.row['cells'].append(re.sub(r'\s+', ' ', ''.join(self.cell)).strip())
            self.in_td = False
        elif tag == 'tr' and self.row is not None:
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, d):
        if self.in_td:
            self.cell.append(d)


def num(s):
    s = s.replace('\u202f', '').replace('\xa0', '').replace(' ', '')
    return int(s) if re.fullmatch(r'-?\d+', s) else None


def etat_b():
    t = (RAW / 'lfi2026-texte-adopte.html').read_text(encoding='utf-8')
    start = t.find('DES CRÉDITS DU BUDGET GÉNÉRAL')
    end = t.find('DES CRÉDITS DES BUDGETS ANNEXES', start)
    assert start > 0 and end > start, 'état B introuvable'
    p = Rows()
    p.feed(t[start:end])
    missions = []
    for r in p.rows:
        cells = [c for c in r['cells'] if c]
        if len(cells) != 3:
            continue
        name, ae, cp = cells[0], num(cells[1]), num(cells[2])
        if ae is None or cp is None or name.startswith('Dont titre'):
            continue
        missions.append({'nom': name, 'ae': ae, 'cp': cp, 'bold': r['bold']})
    return missions


def main():
    rows = etat_b()
    bold = [r for r in rows if r['bold']]
    # Les missions sont en gras dans le texte adopté ; on vérifie que la somme de leurs programmes tombe juste.
    missions, cur = [], None
    for r in rows:
        if r['bold']:
            cur = {'nom': r['nom'], 'cp': r['cp'], 'ae': r['ae'], 'progs': 0}
            missions.append(cur)
        elif cur:
            cur['progs'] += r['cp']
    bad = [m['nom'] for m in missions if m['progs'] != m['cp']]
    if bad:
        print('Contrôle programmes ≠ mission :', bad, file=sys.stderr)
    total_brut = None
    out_m = [{'nom': m['nom'], 'cp': m['cp']} for m in missions if m['nom'].lower() != 'totaux']
    for m in missions:
        if m['nom'].lower().startswith('total'):
            total_brut = m['cp']
    out_m = [m for m in out_m if not m['nom'].lower().startswith('total')]
    s = sum(m['cp'] for m in out_m)
    print(len(out_m), 'missions ; somme CP', s, '; total déclaré', total_brut, file=sys.stderr)
    for m in out_m:
        print(f"{m['cp']:>15,}  {m['nom']}", file=sys.stderr)

    # Population INSEE
    ins = html.unescape((RAW / 'insee-population-1er-janvier.html').read_text(encoding='utf-8'))
    mpop = re.search(r'2026\s*\(p\)\s*</t[hd]>\s*<td[^>]*>\s*([\d\s\u00a0\u202f]+)</td>', ins)
    assert mpop, 'population 2026 introuvable'
    pop = int(re.sub(r'\D', '', mpop.group(1))) * 1000

    # BCE
    fx = {}
    with open(RAW / 'bce-usd-eur-annuel.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            fx[r['TIME_PERIOD']] = float(r['OBS_VALUE'])

    # PLRG 2025, annexe 1 : crédits votés (LFI 2025) et dépenses constatées 2025, par mission
    exe = {}
    with open(RAW / 'plrg2025-annexe1-etat-cp.csv', encoding='utf-8-sig') as f:
        for r in csv.DictReader(f, delimiter=';'):
            nom = r['Mission'].strip().replace("'", '’')
            d = exe.setdefault(nom, {'nom': nom, 'vote': 0.0, 'depense': 0.0})
            d['vote'] += float(r['LFI'].replace(',', '.') or 0)
            d['depense'] += float(r['Depenses_constatees'].replace(',', '.') or 0)
    exe_m = sorted(({'nom': d['nom'], 'vote': round(d['vote']), 'depense': round(d['depense'])} for d in exe.values()), key=lambda m: -m['depense'])

    # Insee, comptes nationaux 2025, tableau 3.307 : dépenses publiques consolidées par sous-secteur et par fonction (COFOG)
    import openpyxl
    ws = openpyxl.load_workbook(RAW / 'T_3307_fr.xlsx', read_only=True, data_only=True)['T_3307']
    lignes = list(ws.iter_rows(values_only=True))
    entete = [str(c) for c in lignes[3]]
    annee = max(c for c in entete if c.isdigit())
    col = entete.index(annee)
    val = {(r[0], r[2]): float(r[col] or 0) for r in lignes[5:] if r[0] and r[2]}
    fonctions = [{'code': r[2], 'nom': r[3].split(' - ', 1)[1].strip(), 'md': val[('S13', r[2])]}
                 for r in lignes[5:] if r[0] == 'S13' and r[2] and len(r[2]) == 4]
    total = val[('S13', '_Z')]
    secteurs = [{'code': c, 'nom': n, 'md': val[(c, '_Z')]} for c, n in [
        ('S13111', 'État'), ('S13112', 'Organismes liés à l’État (opérateurs)'),
        ('S1313', 'Collectivités locales'), ('S1314', 'Sécurité sociale')]]
    assert abs(sum(x['md'] for x in secteurs) - total) < 0.01, 'sous-secteurs ≠ total'
    assert abs(sum(x['md'] for x in fonctions) - total) < 0.01, 'fonctions ≠ total'
    dette = val[('S13', 'GF0107')]

    data = {
        'meta': {
            'extrait_le': EXTRAIT,
            'note': 'Généré par tools/build_simulateur.py à partir de data/simulateur/. Aucun chiffre saisi à la main.',
        },
        'budget': {
            'titre': 'Budget général de l’État, crédits de paiement votés pour 2026 (LFI 2026, état B)',
            'loi': 'Loi n° 2026-103 du 19 février 2026 de finances pour 2026',
            'source_url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17t0227_texte-adopte-seance',
            'fichier_url': 'https://www.assemblee-nationale.fr/dyn/opendata/PRJLANR5L17BTA0227.html',
            'unite': 'euros',
            'missions': out_m,
            'total_etat_b': total_brut,
        },
        'population': {
            'valeur': pop, 'date': '2026-01-01', 'statut': 'provisoire',
            'source': 'INSEE, population au 1er janvier (bilan démographique 2025)',
            'source_url': 'https://www.insee.fr/fr/statistiques/5225246',
        },
        'execution_2025': {
            'titre': 'Budget général de l’État 2025 : crédits votés en loi de finances initiale et dépenses constatées',
            'source': 'Projet de loi relatif aux résultats de la gestion 2025 (PLRG), annexe 1, crédits de paiement',
            'source_url': 'https://data.economie.gouv.fr/explore/dataset/projet-de-loi-relatif-aux-resultats-de-la-gestion-et-portant-approbation-des-comptes-de-lannee-plrg-2025/',
            'fichier_url': 'https://data.economie.gouv.fr/api/v2/catalog/datasets/projet-de-loi-relatif-aux-resultats-de-la-gestion-et-portant-approbation-des-comptes-de-lannee-plrg-2025/attachments/annexe1_etat_cp_2025csv',
            'unite': 'euros',
            'missions': exe_m,
        },
        'depense_publique': {
            'annee': int(annee),
            'titre': f'Dépenses des administrations publiques en {annee}, consolidées, par sous-secteur et par fonction (COFOG)',
            'source': 'Insee, comptes nationaux annuels 2025 (base 2020), tableau 3.307',
            'source_url': 'https://www.insee.fr/fr/statistiques/8988847?sommaire=8988934',
            'fichier_url': 'https://www.insee.fr/fr/statistiques/fichier/8988847/T_3307_fr.xlsx',
            'unite': 'milliards d’euros',
            'total_md': total,
            'secteurs': secteurs,
            'fonctions': fonctions,
            'dette_md': dette,
        },
        'change': {
            'usd_pour_1_eur': fx, 'serie': 'EXR.A.USD.EUR.SP00.A (moyenne annuelle)',
            'source': 'Banque centrale européenne, taux de référence',
            'source_url': 'https://data.ecb.europa.eu/data/datasets/EXR/EXR.A.USD.EUR.SP00.A',
        },
    }
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print('écrit', OUT, file=sys.stderr)


def rafraichir():
    """Retélécharge les cinq fichiers. Ne réécrit simulateur.json que si l'un a changé."""
    global EXTRAIT
    import datetime
    sys.path.insert(0, str(ROOT / 'data'))
    from lib.telecharger import vers_fichier
    change = False
    for nom, url in FICHIERS.items():
        if vers_fichier(url, RAW / nom, timeout=180):
            print('changé', nom, file=sys.stderr)
            change = True
    if not change:
        print('simulateur : sources inchangées, JSON conservé', file=sys.stderr)
        return
    EXTRAIT = datetime.date.today().isoformat()
    main()


if __name__ == '__main__':
    if '--rafraichir' in sys.argv:
        rafraichir()
    else:
        main()
