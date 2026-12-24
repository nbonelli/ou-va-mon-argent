#!/usr/bin/env python3
"""Chiffres de la page « Le ticket de la France » (app/src/data/recap.json). Rien n'est saisi à la main, sauf la dette.

- Équilibre du budget de l'État 2026 : extrait de l'article 147 de la loi de finances pour 2026 (data/simulateur/lfi2026-texte-adopte.html),
  tableau « Budget général » (en M€) et tableau des ressources et charges de trésorerie (en Md€). Les valeurs sont vérifiées par regex.
- Dette publique (dette de Maastricht de toutes les administrations publiques) : Eurostat, table gov_10q_ggdebt (API officielle,
  trimestrielle, secteur S13), dernier trimestre publié. Lue en ligne à chaque lancement : plus aucun chiffre saisi à la main.
- Écart entre les dépenses de l'article 147 (452,7 Md€) et l'état B hors remboursements (448,3 Md€) : l'article 147 ne retire que le
  programme 200 (remboursements d'impôts d'État) ; la mission entière, programme 201 (dégrèvements d'impôts locaux) compris, est retirée
  de l'état B. Les deux montants du programme 201 et de l'écart sont lus dans le texte de la loi et dans simulateur.json.
- Marchés et prix : data/ (offre-unique.json, prix-unitaires.json, copies dans app/public/).
Lancer : python3 data/recap/build_recap.py
"""
import html, json, re, pathlib, sys

R = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
from connectors.base import http_get  # noqa: E402

t = (R / 'data/simulateur/lfi2026-texte-adopte.html').read_text(encoding='utf-8', errors='ignore')
t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))
i = t.index('Article 147')
bloc = t[i:i + 5000]

def nombre(s):
    return int(s.replace(' ', '').replace('\u202f', '').replace('\xa0', '').replace('‑', '-').replace('−', '-'))

# Valeurs relevées dans le tableau (colonnes : ressources, dont fonctionnement/investissement ; charges, dont ...).
rf = re.search(r'Recettes fiscales\*\* / dépenses\*\*\* (\d{3} \d{3}) \d{3} \d{3} (\d{3} \d{3})', bloc)
rnf = re.search(r'Recettes non fiscales (\d{2} \d{3})', bloc)
psr = re.search(r'Prélèvements sur recettes au profit des collectivités territoriales et de l’Union européenne (\d{2} \d{3})', bloc)
net = re.search(r'Montants nets pour le budget général (\d{3} \d{3}) \d{3} \d{3} [\d ]+? (\d{3} \d{3}) \d{3} \d{3} \d{2} \d{3} ([\-‑−]\d{3} \d{3})', bloc)
sg = re.search(r'Solde général ([\-‑−]\d{3} \d{3})', bloc)
df = re.search(r'Déficit à financer ([\d,]+)', bloc)
em = re.search(r'Émission de dette à moyen et long termes, nette des rachats ([\d,]+)', bloc)
ba = re.search(r'Totaux pour les budgets annexes .*?([+\-‑−]\d{1,3}(?: \d{3})*) Évaluation', bloc)
cs = re.search(r'Solde pour les comptes spéciaux ([+\-‑−]\d{1,3}(?: \d{3})*)', bloc)
am = re.search(r'Amortissement de la dette à moyen et long termes ([\d,]+)', bloc)
for k, v in dict(ba=ba, cs=cs, rf=rf, rnf=rnf, psr=psr, net=net, sg=sg, df=df, em=em, am=am).items():
    assert v, k
mm = lambda x: nombre(x)
p201 = re.search(r'dégrèvements d’impôts locaux \(crédits évaluatifs\) (\d{1,3}(?: \d{3})+) \1 Santé', t)
p200 = re.search(r'dégrèvements d’impôts d’État \(crédits évaluatifs\) (\d{1,3}(?: \d{3})+) \1 Remboursements', t)
assert p201 and p200, 'programmes 200/201'
sim = json.load(open(R / 'app/public/simulateur.json'))
miss = sim['budget']['missions']
etat_b_hors = sum(m['cp'] for m in miss if 'Remboursements' not in m['nom'])
f = lambda x: float(x.replace(',', '.'))
out = {
    'meta': {'note': 'Généré par data/recap/build_recap.py. Aucun chiffre saisi à la main hors dette (voir script).'},
    'etat_2026': {
        'recettes_fiscales_nettes_meur': mm(rf.group(1)),
        'recettes_non_fiscales_meur': mm(rnf.group(1)),
        'prelevements_sur_recettes_meur': mm(psr.group(1)),
        'recettes_nettes_meur': mm(net.group(1)),
        'depenses_meur': mm(net.group(2)),
        'solde_budget_general_meur': mm(net.group(3)),
        'solde_general_meur': mm(sg.group(1)),
        'budgets_annexes_meur': mm(ba.group(1)),
        'comptes_speciaux_meur': mm(cs.group(1)),
        'deficit_a_financer_md': f(df.group(1)),
        'emission_dette_md': f(em.group(1)),
        'amortissement_dette_md': f(am.group(1)),
        'source': 'Loi n° 2026-103 du 19 février 2026 de finances pour 2026, article 147 (équilibre des ressources et des charges)',
        'source_url': 'https://www.assemblee-nationale.fr/dyn/17/textes/l17t0227_texte-adopte-seance',
    },
}
# Dette de Maastricht des administrations publiques (APU) : Eurostat, trimestrielle.
URL_DETTE = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10q_ggdebt?geo=FR&sector=S13&na_item=GD&unit=MIO_EUR&unit=PC_GDP&sinceTimePeriod=2025-Q1&format=JSON&lang=EN'
ev = json.loads(http_get(URL_DETTE, timeout=60, revalidate=True))
temps = ev['dimension']['time']['category']['index']
unites = ev['dimension']['unit']['category']['index']
def serie(u):
    return {q: ev['value'].get(str(unites[u] * len(temps) + i)) for q, i in temps.items()}
md, pc = serie('MIO_EUR'), serie('PC_GDP')
dernier = max(q for q in temps if md[q] is not None)
avant = max(q for q in temps if md[q] is not None and q.endswith('Q4') and q < dernier)
out['dette'] = {
    'periode': dernier, 'md': round(md[dernier] / 1000, 1), 'pct_pib': round(pc[dernier], 1),
    'periode_avant': avant, 'md_avant': round(md[avant] / 1000, 1), 'pct_pib_avant': round(pc[avant], 1),
    'source': 'Eurostat, dette brute des administrations publiques au sens de Maastricht (gov_10q_ggdebt), publiée le ' + ev.get('updated', '')[:10],
    'source_url': 'https://ec.europa.eu/eurostat/databrowser/view/gov_10q_ggdebt/default/table?lang=fr',
    'api_url': URL_DETTE,
}
out['ecart_budget'] = {
    'depenses_art147_meur': out['etat_2026']['depenses_meur'],
    'etat_b_hors_remboursements_meur': round(etat_b_hors / 1e6),
    'programme_200_meur': mm(p200.group(1)) // 10**6,
    'programme_201_dont_impots_locaux_meur': mm(p201.group(1)) // 10**6,
}
o = json.load(open(R / 'app/public/offre-unique.json'))
out['marches'] = {'annee': o['meta']['annee'], 'taux_offre_unique_pct': o['reference']['taux_national_pct'], 'source': o['meta']['source']}
a = json.load(open(R / 'data/aide-app.json'))['canaux_2024']
out['aide'] = {'annee': a['annee'], 'total_musd': a['total'], 'source': a['source'], 'source_url': a['source_url']}
p = json.load(open(R / 'app/public/prix-unitaires.json'))
out['prix'] = {'acheteurs_avec_prix_unitaires': len(p['groupes']['chaise']['acheteurs']), 'lignes_chaise': p['groupes']['chaise']['lignes']}
# Cohérence : recettes nettes − dépenses = solde du budget général.
assert out['etat_2026']['recettes_nettes_meur'] - out['etat_2026']['depenses_meur'] == out['etat_2026']['solde_budget_general_meur'], 'solde incohérent'
# Article 147 : montants arrondis au million, d'où un écart d'au plus 1 M€ entre la somme des soldes et le solde général.
_e = out['etat_2026']
assert abs(_e['solde_budget_general_meur'] + _e['budgets_annexes_meur'] + _e['comptes_speciaux_meur'] - _e['solde_general_meur']) <= 1, 'autres comptes incohérents'
dest = R / 'app/src/data/recap.json'
dest.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
print('écrit', dest)
print(json.dumps(out['etat_2026'], ensure_ascii=False))
