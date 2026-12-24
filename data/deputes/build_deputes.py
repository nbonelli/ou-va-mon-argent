#!/usr/bin/env python3
"""Données de la page /deputes/ (app/src/data/deputes.json). Reproductible : python3 data/deputes/build_deputes.py

Sources officielles (Licence Ouverte / Open Licence, Assemblée nationale), relues dans data/raw/deputes/ (ignoré par git).
Chaque lancement refait un GET conditionnel (data/deputes/sources.py) : un 304 garde la copie. Le JSON n'est écrit qu'à la fin, donc un échec laisse le fichier précédent.
Le barème REMUNERATION (fiche n° 7) n'est pas relu en ligne.
- AMO10  : députés actifs, mandats actifs et organes (groupe, circonscription, place dans l'hémicycle, fonctions au Bureau et en commission).
- Scrutins : tous les scrutins publics de la XVIIe législature, avec le vote nominatif de chaque député (pour, contre, abstention, délégation).
- Agenda : réunions (dont les 8 commissions permanentes) avec présence nominative (« présent », « excusé », « absent »).
Les montants de rémunération et d'avantages sont ceux de la « Fiche de synthèse n° 7 » de l'Assemblée (actualisée janvier 2026) et
du budget 2026 de l'Assemblée. Ils sont recopiés dans REMUNERATION ci-dessous avec leur source : aucun n'est estimé.

Métriques (aucun classement, aucune note) :
- scrutins_solennels : part des scrutins publics solennels (SPS) et des motions de censure (MOC) auxquels le député a pris part.
  C'est le périmètre de l'article 159 du Règlement (retenue sur l'indemnité de fonction si moins des 2/3 des scrutins sur une session).
- scrutins_ordinaires : part de tous les scrutins publics ordinaires (SPO). Beaucoup ont lieu pendant des réunions de commission.
- commission : réunions de la commission permanente du député où il est « présent », « excusé » ou « absent ».
« A pris part » = vote enregistré à son nom (pour, contre, abstention), en personne ou par délégation (champ parDelegation).
Dénominateur : scrutins postérieurs à la prise de fonction du député, hors scrutins où il figure comme non-votant
pour cause de fonction (membre du gouvernement, président de l'Assemblée, président de séance).
"""
import json, pathlib, sys, zipfile, datetime, collections

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from extra import cout_par_vote, enrichir, lire_sieges_vacants, profession  # noqa: E402
from sorties import ecrire_sorties  # noqa: E402
from sources import ZIPS, preparer  # noqa: E402

R = pathlib.Path(__file__).resolve().parents[2]
RAW = R / 'data/raw/deputes'
OUT = R / 'app/src/data/deputes.json'
PUBLIC = R / 'app/public/deputes.json'
TODAY = datetime.date.today().isoformat()

# Fiche de synthèse n° 7 (janvier 2026) et budget 2026 de l'Assemblée nationale.
URL_FICHE = 'https://www.assemblee-nationale.fr/dyn/synthese/deputes-groupes-parlementaires/la-situation-materielle-du-depute'
URL_DFP = 'https://www.assemblee-nationale.fr/dyn/deontologie/fiches-pratiques/frais-de-mandat'
URL_BUDGET = 'https://www.assemblee-nationale.fr/dyn/17/divers/budget/Presentation-Budget-AN-2026.html'
URL_REGLEMENT = 'https://www.assemblee-nationale.fr/dyn/17/divers/texte_reference/02_reglement_assemblee_nationale.pdf'
REMUNERATION = {
    'indemnite_base': 5931.95, 'indemnite_residence': 177.96, 'indemnite_fonction': 1527.48, 'brut_mensuel': 7637.39,
    'retenues': {'caisse_pensions': 828.66, 'csg_crds': 740.83, 'famdre': 76.37, 'transition_pro': 38.19},
    'net_mensuel': 5953.34,
    'indemnites_speciales': {'Président': 7698.50, 'Questeur': 5300.36, 'Vice-Président': 1099.79,
                             'Président de commission': 931.76, 'Rapporteur général': 931.76, 'Secrétaire': 733.19},
    'dfp_mensuelle': {'metropole': 7238.04, 'outre_mer': 7512.75, 'pacifique': 7720.17, 'hfe_europe': 7768.85, 'hfe_hors_europe': 8239.10},
    'credit_collaborateurs_mensuel': 11463.00, 'collaborateurs_max': 5,
    'hebergement_dotation_mensuelle_max': 1200.00, 'garde_enfant_mensuelle': 323.76,
    'ecretement_mandats_locaux_mensuel': 2965.98,
    # DGCL, page lue le 6 décembre 2026 : total après cotisations sociales, « au 1er janvier 2025 ». Pas le plafond 2026, et pas un calcul par personne.
    'plafond_cumul_net_2025': 8897.93,
    'pension_cotisation_taux': 10.85,
    'budget_2026_meur': {'indemnites': 53.81, 'charges_sociales': 76.83, 'credit_collaborateurs': 83.80,
                         'dfp': 54.07, 'deplacements': 7.60, 'total_assemblee': 644.01, 'dotation_etat': 607.65},
}
# Circonscriptions des Français de l'étranger : 3 à 8 = « principalement en Europe » (6 circonscriptions), 1, 2, 9, 10, 11 = hors Europe (5).
HFE_EUROPE = {3, 4, 5, 6, 7, 8}
PACIFIQUE = {'Polynésie française', 'Nouvelle-Calédonie', 'Wallis-et-Futuna'}


def fetch(name):
    """Ouvre un zip déjà relu par preparer. Ne télécharge pas une seconde fois."""
    p = RAW / (name + '.zip')
    if not p.exists():
        raise SystemExit(f'{name}.zip absent ({ZIPS[name]})')
    return zipfile.ZipFile(p)


def jsons(z, prefix):
    for n in z.namelist():
        if n.startswith(prefix) and n.endswith('.json'):
            yield json.loads(z.read(n))


def aslist(x):
    return [] if x is None else (x if isinstance(x, list) else [x])


def main():
    rne_date = preparer(RAW)
    zam = fetch('amo10')
    organes = {d['organe']['uid']: d['organe'] for d in jsons(zam, 'json/organe/')}
    groupes = {u: o for u, o in organes.items() if o['codeType'] == 'GP' and not (o.get('viMoDe') or {}).get('dateFin')}
    comper = {u: o for u, o in organes.items() if o['codeType'] == 'COMPER'}

    deps = {}
    for d in jsons(zam, 'json/acteur/'):
        a = d['acteur']
        uid = a['uid']['#text']
        ass = None; gp = None; roles = []; roles_nus = []; comm = None
        for m in aslist(a['mandats']['mandat']):
            if m.get('dateFin'):
                continue
            t = m['typeOrgane']
            if t == 'ASSEMBLEE':
                ass = m
            elif t == 'GP':
                gp = m['organes']['organeRef']
            elif t == 'BUREAU':
                q = (m.get('infosQualite') or {}).get('codeQualite') or ''
                # La fiche n° 7 indemnise « Secrétaire », pas « Secrétaire d'âge » ni « Président d'âge ».
                if q in ('Président', 'Questeur', 'Vice-Président', 'Secrétaire'):
                    roles.append(q)
                elif q:
                    roles_nus.append(q)
            elif t == 'COMPER':
                q = (m.get('infosQualite') or {}).get('codeQualite') or ''
                oref = m['organes']['organeRef']
                if oref in comper:
                    comm = oref if comm is None else comm
                    if q == 'Président':
                        roles.append('Président de commission')
                    elif q == 'Rapporteur général':
                        roles.append('Rapporteur général')
                    elif q and q != 'Membre':
                        roles_nus.append(q + ' de commission')
        if not ass or gp not in groupes:
            continue
        lieu = ass['election']['lieu']
        mand = ass.get('mandature') or {}
        start = mand.get('datePriseFonction') or ass['dateDebut']
        rt, reg, circ = lieu['regionType'], lieu.get('region'), int(lieu['numCirco'])
        if rt == 'Métropolitain': zone = 'metropole'
        elif rt == 'Dom': zone = 'outre_mer'
        elif rt.startswith('Collectivités'): zone = 'pacifique' if reg in PACIFIQUE else 'outre_mer'
        else: zone = 'hfe_europe' if circ in HFE_EUROPE else 'hfe_hors_europe'
        ident = a['etatCivil']['ident']
        naiss = (a['etatCivil'].get('infoNaissance') or {}).get('dateNais')
        prof = a.get('profession') if isinstance(a.get('profession'), dict) else None
        deps[uid] = dict(
            id=uid, civ=ident['civ'], prenom=ident['prenom'], nom=ident['nom'], groupe=groupes[gp]['libelleAbrev'],
            siege=int(mand['placeHemicycle']) if (mand.get('placeHemicycle') or '').isdigit() else None,
            dep=lieu['departement'] if rt != 'Français établis hors de France' else 'Français établis hors de France',
            depNum=lieu.get('numDepartement'), circo=circ, zone=zone, debut=start, commission=comm, roles=roles,
            roles_nus=list(dict.fromkeys(roles_nus)), naiss=naiss, prof=profession((prof or {}).get('libelleCourant')),
            hatvp=a.get('uri_hatvp') if isinstance(a.get('uri_hatvp'), str) else None)
    print(len(deps), 'députés', file=sys.stderr)

    # Scrutins
    zs = fetch('scrutins')
    stats = {u: dict(sol=0, sol_pris=0, sol_pers=0, ord=0, ord_pris=0, ord_pers=0) for u in deps}
    nsc = collections.Counter(); dates = []
    scr = []
    for d in jsons(zs, 'json/'):
        s = d['scrutin']
        scr.append(s)
    scr.sort(key=lambda s: s['dateScrutin'])
    for s in scr:
        dt = s['dateScrutin']; dates.append(dt)
        solennel = s['typeVote']['codeTypeVote'] in ('SPS', 'MOC')
        nsc['solennels' if solennel else 'ordinaires'] += 1
        vote = {}; nonvot = set()
        for g in aslist(s['ventilationVotes']['organe']['groupes']['groupe']):
            dn = g['vote']['decompteNominatif']
            for k in ('pours', 'contres', 'abstentions'):
                blk = dn.get(k)
                for v in aslist(blk['votant'] if blk else None):
                    vote[v['acteurRef']] = (v.get('parDelegation') == 'true')
            blk = dn.get('nonVotants')
            for v in aslist(blk['votant'] if blk else None):
                nonvot.add(v['acteurRef'])
        for u, dep in deps.items():
            if dt < dep['debut']:
                continue
            if u in nonvot and u not in vote:
                continue
            k = 'sol' if solennel else 'ord'
            st = stats[u]; st[k] += 1
            if u in vote:
                st[k + '_pris'] += 1
                if not vote[u]:
                    st[k + '_pers'] += 1

    # Commissions permanentes
    za = fetch('agenda')
    cm = {u: collections.Counter() for u in deps}
    nreu = collections.Counter()
    for d in jsons(za, 'json/'):
        r = d['reunion']
        o = comper.get(r.get('organeReuniRef'))
        if not o or r['timeStampDebut'][:10] > TODAY:
            continue
        p = (r.get('participants') or {}).get('participantsInternes')
        if not p:
            continue
        nreu[o['uid']] += 1
        for x in aslist(p['participantInterne']):
            u = x['acteurRef']
            if u in deps and r['timeStampDebut'][:10] >= deps[u]['debut'] and o['uid'] == deps[u]['commission']:
                cm[u][x['presence']] += 1

    extra = enrichir(RAW, deps, TODAY, max(dates))
    print('incompatibilités', sum(1 for x in extra.values() if x['inc']), file=sys.stderr)
    out_deps = []
    for u, dep in sorted(deps.items(), key=lambda kv: (kv[1]['nom'].lower(), kv[1]['prenom'].lower())):
        st = stats[u]; c = cm[u]; ex = extra[u]
        spe = max([REMUNERATION['indemnites_speciales'][r] for r in dep['roles']] or [0])
        ct = c['présent'] + c['excusé'] + c['absent']
        pris = st['sol_pris'] + st['ord_pris']
        out_deps.append(dict(
            id=u, civ=dep['civ'], prenom=dep['prenom'], nom=dep['nom'], g=dep['groupe'], s=dep['siege'],
            d=dep['dep'], dn=dep['depNum'], c=dep['circo'], z=dep['zone'], debut=dep['debut'],
            ns=dep['naiss'], ag=ex['ag'], pf=dep['prof'], al=ex['al'],
            roles=dep['roles'], rx=dep['roles_nus'], spe=spe,
            sol=[st['sol'], st['sol_pris'], st['sol_pers']], ord=[st['ord'], st['ord_pris'], st['ord_pers']],
            com=(comper[dep['commission']]['libelle'] if dep['commission'] else None), cm=[c['présent'], c['excusé'], c['absent']] if ct else None,
            hatvp=dep['hatvp'], lo=ex['lo'], inc=ex['inc'], ht=ex['ht'], qs=ex['qs'], dx=ex['dx'], ms=ex['ms'],
            jr=ex['jr'], cv=cout_par_vote(REMUNERATION['brut_mensuel'] + spe, ex['jr'], pris)))

    gout = []
    for u, g in groupes.items():
        mem = [x for x in out_deps if x['g'] == g['libelleAbrev']]
        gout.append(dict(code=g['libelleAbrev'], nom=g['libelle'], couleur=g['couleurAssociee'], n=len(mem)))
    gout.sort(key=lambda g: -g['n'])

    meta = dict(
        genere=TODAY, nb_deputes=len(out_deps), sieges=577,
        scrutins=dict(total=sum(nsc.values()), solennels=nsc['solennels'], ordinaires=nsc['ordinaires'], premier=min(dates), dernier=max(dates)),
        reunions_commission=dict(sum(nreu.values()) and {comper[u]['libelle']: n for u, n in nreu.items()}),
        sources=[
            dict(nom="Assemblée nationale, Open data : députés actifs, mandats et organes (AMO10)", url='https://data.assemblee-nationale.fr/acteurs/deputes-en-exercice', licence='Licence Ouverte / Open Licence'),
            dict(nom='Assemblée nationale, Open data : scrutins publics de la XVIIe législature', url='https://data.assemblee-nationale.fr/travaux-parlementaires/votes', licence='Licence Ouverte / Open Licence'),
            dict(nom='Assemblée nationale, Open data : agenda et présence en réunion', url='https://data.assemblee-nationale.fr/travaux-parlementaires/agendas', licence='Licence Ouverte / Open Licence'),
            dict(nom='Assemblée nationale, fiche de synthèse n° 7 « La situation matérielle du député » (janvier 2026)', url=URL_FICHE, licence='Documents officiels'),
            dict(nom='Assemblée nationale, « L’usage de la dotation de fonctionnement parlementaire »', url=URL_DFP, licence='Documents officiels'),
            dict(nom="Assemblée nationale, présentation du budget 2026", url=URL_BUDGET, licence='Documents officiels'),
            dict(nom="Règlement de l'Assemblée nationale (juillet 2025), art. 42 et 159", url=URL_REGLEMENT, licence='Documents officiels'),
            dict(nom='Assemblée nationale, open data : acteurs et mandats depuis 1997 (AMO30)', url='https://data.assemblee-nationale.fr/acteurs/historique-des-deputes', licence='Licence Ouverte / Open Licence'),
            dict(nom='Assemblée nationale, questions écrites, questions au gouvernement et questions orales sans débat (XVIIe)', url='https://data.assemblee-nationale.fr/travaux-parlementaires/questions', licence='Licence Ouverte / Open Licence'),
            dict(nom=f'Répertoire national des élus, snapshot du {rne_date} (maires, conseillers municipaux, départementaux, régionaux, EPCI)', url='https://www.data.gouv.fr/datasets/repertoire-national-des-elus-1', licence='Licence Ouverte 2.0'),
            dict(nom='HATVP, déclarations (fichier fusionné) et liste des mandats', url='https://www.hatvp.fr/opendata/', licence='Licence Ouverte'),
            dict(nom='Code électoral, article LO141-1', url='https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052081093', licence='Données publiques'),
            dict(nom='DGCL, indemnité de fonction des élus locaux (plafond au 1er janvier 2025)', url='https://www.collectivites-locales.gouv.fr/connaitre-les-acteurs-et-les-institutions/elus-locaux/conditions-dexercice-des-mandats-locaux/indemnite-de-fonction', licence='Documents officiels'),
        ],
        rne=rne_date,
        )
    donnees = dict(meta=meta, remuneration=REMUNERATION, groupes=gout, deputes=out_deps, vacants=lire_sieges_vacants(RAW / 'amo30.zip', TODAY))
    ecrire_sorties(donnees)
    print('écrit', OUT, PUBLIC, 'et le fichier des déclarations', file=sys.stderr)


if __name__ == '__main__':
    main()
