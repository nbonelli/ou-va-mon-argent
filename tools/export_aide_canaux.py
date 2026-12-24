"""Ajoute `canaux_2024` à data/aide-app.json (et app/public/aide-app.json) depuis les CSV OCDE déjà téléchargés.
Aucune valeur saisie à la main : tout vient de data/raw/dac1_5y.csv (DAC1, décaissements nets, USD courants) et
data/raw/dac2a_{201,204,205}.csv (DAC2A, receveur DPGC = pays en développement, bilatéral).
N'écrit rien si le bloc canaux_2024 est déjà égal. Ne touche pas aux packs Maghreb, Ukraine, Israël, Palestine.
usage : python3 tools/export_aide_canaux.py [--rafraichir]
--rafraichir retélécharge dac1_5y.csv (GET conditionnel). Les CSV DAC2A viennent de `python3 -m connectors oecd_apd`.
"""
import csv, datetime, json, pathlib, sys
RACINE = pathlib.Path(__file__).resolve().parents[1]
RAW = RACINE / 'data/raw'
AN = '2024'
DAC1 = 'https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC1@DF_DAC1,1.8/FRA......?startPeriod=2020&endPeriod={annee}&format=csvfilewithlabels'

def dac1(mesure):
    v = [float(r['OBS_VALUE']) for r in csv.DictReader(open(RAW / 'dac1_5y.csv'))
         if r['TIME_PERIOD'] == AN and r['FLOW_TYPE'] == '1140' and r['MEASURE'] == mesure and r['SECTOR'] == '_Z' and r['UNIT_MEASURE'] == 'USD' and r['PRICE_BASE'] == 'V']
    assert len(v) == 1, (mesure, v)
    return round(v[0], 2)

def dac2a(mesure, receveur='DPGC'):
    v = [float(r['OBS_VALUE']) for r in csv.DictReader(open(RAW / f'dac2a_{mesure}.csv'))
         if r['TIME_PERIOD'] == AN and r['RECIPIENT'] == receveur and r['PRICE_BASE'] == 'V']
    assert len(v) == 1, (mesure, v)
    return round(v[0], 2)

def canaux():
    c = {
        'annee': AN, 'unite': 'millions de dollars US courants',
        'total': dac1('1010'), 'bilateral': dac1('1015'), 'multilateral': dac1('2000'),
        'ue_institutions': dac1('2102'),
        'bilateral_dons': dac2a('201'), 'bilateral_prets_bruts': dac2a('204'),
        'bilateral_remboursements': dac2a('205'), 'bilateral_recouvrements_dons': dac1('1900'),
        'en_france_etudiants': dac1('1500'), 'en_france_refugies_et_autres': dac1('1800'), 'en_france_administration': dac1('1700'),
        'source': 'OCDE, DAC1 (mesures 1010, 1015, 2000, 2102, 1500, 1800, 1700, 1900) et DAC2A (mesures 201, 204, 205, receveur DPGC)',
        'source_url': 'https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC1@DF_DAC1,1.8/FRA.',
    }
    # Contrôles de cohérence : les pièces s'additionnent aux totaux publiés (à 0,1 M$ près).
    assert abs(c['total'] - c['bilateral'] - c['multilateral']) < 0.1
    assert abs(c['bilateral_dons'] + c['bilateral_prets_bruts'] + c['bilateral_remboursements'] + c['bilateral_recouvrements_dons'] - c['bilateral']) < 0.1, c
    return c


def ecrire(c):
    touche = False
    for p in (RACINE / 'data/aide-app.json', RACINE / 'app/public/aide-app.json'):
        d = json.loads(p.read_text(encoding='utf-8'))
        if d.get('canaux_2024') == c:
            continue
        d['canaux_2024'] = c
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        touche = True
    print('canaux inchangés' if not touche else 'canaux mis à jour')
    print(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    if '--rafraichir' in sys.argv:
        sys.path.insert(0, str(RACINE / 'data'))
        from lib.telecharger import vers_fichier
        vers_fichier(DAC1.format(annee=datetime.date.today().year), RAW / 'dac1_5y.csv', timeout=180)
    ecrire(canaux())
