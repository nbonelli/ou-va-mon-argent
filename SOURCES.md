# SOURCES — feuille de route du projet

Mis à jour le 3 décembre 2026 (Europe/Paris). Fichier unique à lire en premier par tout agent ou contributeur qui reprend le projet.

## Comment ce dépôt est organisé

- `index.html` : vue graphique simplifiée de « où va l'argent ». Aucune liste de sources : chaque chiffre porte seulement son année, le nom court de sa source et un badge de fiabilité.
- `SOURCES.md` (ce fichier) : ce qui a été examiné, ce qui reste à creuser, les prochaines étapes et le journal des modifications.
- `sources.json` : la même information pour un programme (un objet par source). Ne pas éditer à la main : modifier `tools/data_*.py` ou `tools/roadmap.py`, puis relancer `tools/embed.py`.
- `data/` : tableaux de chiffres (`aide-par-pays.json/.csv`, `afd-concours-2024.json`, `vue-ensemble.json`) et extractions brutes dans `data/raw/`.
- `docs/aides-internationales.md` : inventaire de tous les flux vers d'autres États et organisations.
- `docs/trous-et-pistes.md` : couverture par poste et façons de combler.

Règles : un chiffre sans source n'est pas écrit ; séparer brut et net, engagements et versements, prêts, dons et annulations ; tout lien est testé avec curl et le résultat noté ; « non vérifié » quand le montant n'a pas été relu dans le document.

## Rafraîchissement (8 décembre 2026)

Le dimanche, `.github/workflows/rafraichir.yml` relit les députés (Assemblée, dernier snapshot RNE, HATVP), Eurostat (intérêts et dette Maastricht), le Budget vert s'il a changé, les fichiers du simulateur s'ils ont changé, et les canaux d'aide OCDE. Elle ouvre une pull request `donnees/AAAA-MM-JJ`. Le site public change quand cette pull request est fusionnée.

DET2 (détenteurs de la dette) attend un export Webstat : aucune clé n'est utilisée, `dette.json` n'est pas retéléchargé.

Le Jaune européen, les barèmes d'impôt, les prix unitaires et les marchés (`offre-unique.json`) ne sont pas réécrits. L'action compare seulement l'empreinte du PDF du Jaune et note la date du dernier fichier DECP.

## Ce qui a été examiné

103 sources, 15 postes. Fiabilité : vérifié = lien testé et chiffre relu ; partiel = lien testé, chiffre ou périmètre à confirmer ; non vérifié = lien bloqué ou chiffre repris d'une recherche web.

| Source | Poste(s) | Accès | Test (2 déc. 2026) | Fiabilité |
|---|---|---|---|---|
| [OCDE, flux d'aide par pays receveur (DAC2A)](https://sdmx.oecd.org/public/rest/dataflow/OECD.DCD.FSD) | Aide publique au développement | API (CSV, JSON, XML) | 200. Extraction France vers tous les receveurs, 2020-2024, 7 mesures (net, brut, dons, prêts, remboursements, multilatéral imputé, humanitaire) dans data/raw/. Pas d'unité euro (404) : dollars seulement. | vérifié |
| [OCDE, projet par projet (CRS)](https://sdmx.oecd.org/public/rest/dataflow/OECD.DCD.FSD/DSD_CRS@DF_CRS/1.7) | Aide publique au développement | API (CSV (explorateur, fichiers en masse)) | Structure 200 ; six clés de données essayées : HTTP 500. Le flux est annoté « non production ». | non vérifié |
| [AFD, données ouvertes](https://opendata.afd.fr/api/explore/v2.1/catalog/datasets) | Aide publique au développement | API (CSV, JSON, XLSX) | 200. 23 jeux. Filtre Chine : 18 lignes (16 prêts d'environ 1 018 M et 2 fonds délégués de l'UE d'environ 13 M ; unité non précisée par l'API, probablement l'euro). | vérifié |
| [IATI (transparence de l'aide)](https://datastore.iatistandard.org/) | Aide publique au développement | API (XML IATI) | Datastore 200, d-portal 200 ; tableau de bord IATI : 403 robots ; les URL iatiregistry.org/publisher/afd : 404. | non vérifié |
| [LFI 2026 et PLF 2027, détail par mission et programme (Comptes Publics)](https://comptespublics.fr/donnees/budget/lfi-2026.csv) | Aide publique au développement, Défense et Ukraine, Charge de la dette, Investissements et France 2030, Organisations internationales, Vue d'ensemble | téléchargement (CSV) | 200, 17 Ko. Mission APD 3,57 Md€ CP (2026) / 3,17 Md€ (PLF 2027, proposé). Défense 66,48 / 73,15. Charge de la dette (P117) 58,62 / 72,37. France 2030 4,40 / 4,0. Remboursements et dégrèvements 145,6 / 144,51. | vérifié |
| [Sénat, rapport spécial Aide publique au développement, PLF 2026](https://www.senat.fr/fileadmin/Commissions/Finances/2025-2026/PLF_2026/NP/APD_-_PLF_2026_-_NP.pdf) | Aide publique au développement, Organisations internationales | téléchargement (PDF) | 200, PDF. | vérifié |
| [Assemblée nationale, avis affaires étrangères sur l'APD, PLF 2026](https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b1990-tiii_rapport-avis.pdf) | Aide publique au développement | téléchargement (PDF) | 200, PDF. | vérifié |
| [Sénat, question écrite sur l'AFD et la Chine](https://www.senat.fr/questions/base/2024/qSEQ241000408.html) | Aide publique au développement | téléchargement (HTML) | 200. | vérifié |
| [Légifrance, loi de finances (prélèvement sur recettes UE, LPM, quote-part FMI)](https://www.legifrance.gouv.fr/) | Budget de l'Union européenne, Défense et Ukraine, Organisations internationales | API (HTML, PDF) | 403 robots sur les liens profonds et sur l'accueil. PISTE : 200. Les montants ci-dessous viennent de la recherche web, à relire sur Légifrance. | non vérifié |
| [Commission européenne, Financial Transparency System](https://ec.europa.eu/budget/financial-transparency-system/) | Budget de l'Union européenne | téléchargement (Exports sur le site, non testés) | 200 sur la page d'accueil. | non vérifié |
| [Commission européenne, dépenses et recettes 2021-2027](https://commission.europa.eu/strategy-and-policy/eu-budget/long-term-eu-budget/2021-2027/spending-and-revenue_en) | Budget de l'Union européenne | téléchargement (Non vérifié) | 429 : limitation de débit, page non lue. | non vérifié |
| [Sénat, note Action extérieure de l'État, PLF 2026](https://www.senat.fr/fileadmin/cru-1762483659/Commissions/Finances/2025-2026/PLF_2026/NP/AEE_NP_PLF_2026.pdf) | Budget de l'Union européenne, Organisations internationales | téléchargement (PDF) | 200, PDF. | vérifié |
| [Chiffres publics (source secondaire)](https://chiffrespublics.fr/debats/aide-a-l-ukraine/) | Budget de l'Union européenne, Défense et Ukraine | téléchargement (HTML) | 200. | vérifié |
| [SIPRI, dépenses militaires](https://www.sipri.org/databases/milex) | Défense et Ukraine | téléchargement (XLSX, PDF) | Page 200. PDF 200 (731 Ko) : France 68,0 Md$ US en 2025, 2,0 % du PIB, +1,5 %. | vérifié |
| [OTAN, dépenses de défense](https://www.nato.int/content/dam/nato/webready/documents/finance/def-exp-2025-en.pdf) | Défense et Ukraine, Organisations internationales | téléchargement (PDF) | 200 (la taille du PDF n'a pas été lue par curl). | non vérifié |
| [Cour des comptes, Budget de l'État en 2025, mission Défense](https://program-evaluation.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Defense.pdf) | Défense et Ukraine | téléchargement (PDF) | Échec TLS depuis la boîte. L'accueil https://www.ccomptes.fr/ répond 200. | non vérifié |
| [Eurostat, dépenses des administrations publiques par fonction (COFOG)](https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table?lang=fr) | Défense et Ukraine, Santé, Sécu, hôpitaux, Vue d'ensemble | API (JSON, CSV) | 200. France, fonction défense : 51 179,8 M€ en 2023 et 54 199,0 M€ en 2024. La fonction santé (GF07) n'a pas été relue dans le même appel. | vérifié |
| [Kiel Institute, Ukraine Support Tracker](https://www.ifw-kiel.de/topics/war-against-ukraine/ukraine-support-tracker/) | Défense et Ukraine | téléchargement (XLSX (lien de téléchargement à prendre sur la page)) | 200 sur la page. | vérifié |
| [DREES, Les dépenses de santé en 2025](https://drees.solidarites-sante.gouv.fr/sites/default/files/2026-09/Les%20d%C3%A9penses%20de%20sant%C3%A9%20en%202025_0.pdf) | Santé, Sécu, hôpitaux | téléchargement (PDF) | 200, PDF. | vérifié |
| [data.drees, catalogue statistique de la santé](https://data.drees.solidarites-sante.gouv.fr/pages/accueil/) | Santé, Sécu, hôpitaux | API (CSV, JSON, XLSX) | 200. Catalogue accessible. | vérifié |
| [data.ameli, dépenses d'assurance maladie](https://data.ameli.fr/api/explore/v2.1/catalog/datasets/depenses/records?limit=1) | Santé, Sécu, hôpitaux | API (CSV, JSON) | 200 : 24 800 enregistrements. Exemple : 3,66 Md€ remboursés en 2021 pour une catégorie d'affections de longue durée. | vérifié |
| [Sécurité sociale, annexes des lois de financement](https://www.securite-sociale.fr/) | Santé, Sécu, hôpitaux | téléchargement (PDF, tableaux (non vérifiés en détail)) | 200 sur l'accueil. Une URL profonde devinée a renvoyé 404. | non vérifié |
| [Cour des comptes, application des lois de financement de la Sécu 2025](https://program-evaluation.ccomptes.fr/sites/default/files/2025-05/20250526-RALFSS-2025-Execution-Ondam.pdf) | Santé, Sécu, hôpitaux | téléchargement (PDF) | Échec TLS depuis la boîte. | non vérifié |
| [ATIH et ScanSanté](https://www.atih.sante.fr/) | Santé, Sécu, hôpitaux | téléchargement (Tableaux en ligne ; formats non vérifiés) | ATIH : 200. ScanSanté : 403 robots. La page open-data de l'ATIH a renvoyé 404. | non vérifié |
| [ANAP et Hospidiag](https://www.anap.fr/) | Santé, Sécu, hôpitaux | téléchargement (Non vérifié) | ANAP : 200. Hospidiag : 403 robots. | non vérifié |
| [Données essentielles de la commande publique (DECP)](https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides) | Achats publics | API (JSON, CSV, Parquet) | 200. Lecture des premiers octets d'un fichier mensuel : marché de 31 000 €, avec SIRET de l'acheteur et du titulaire. | vérifié |
| [decp.info, moteur de recherche sur les DECP](https://decp.info/) | Achats publics | téléchargement (HTML) | 200. | vérifié |
| [BOAMP, avis de marchés publics](https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records?limit=0) | Achats publics | API (CSV, JSON) | 200 : 1 732 425 avis. | vérifié |
| [TED, avis européens de marchés](https://docs.ted.europa.eu/api/latest/index.html) | Achats publics | API (JSON) | Documentation 200. POST avec buyer-country=FRA : 200, 952 156 avis. | vérifié |
| [Observatoire économique de la commande publique](https://www.economie.gouv.fr/daj/observatoire-economique-commande-publique) | Achats publics | téléchargement (PDF, XLSX (non vérifiés)) | 403 robots. | non vérifié |
| [Jaune « Effort financier de l'État en faveur des associations », PLF 2027](https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1129753/file/14-Jaune%202027%20-%20Effort%20financier%20de%20l%27Etat%20en%20faveur%20des%20associations.pdf) | Subventions aux associations | téléchargement (PDF) | 200, PDF (1,3 Mo). | vérifié |
| [Jaune associations, données ouvertes (PLF 2025)](https://data.economie.gouv.fr/explore/assets/plf25-donnees-de-l-annexe-jaune-effort-financier-de-l-etat-en-faveur-des-associations/) | Subventions aux associations | API (CSV, JSON) | 200. | vérifié |
| [Comptes Publics, article sur les 10,5 Md€ versés aux associations](https://comptespublics.fr/articles/associations-10-5-milliards-verses-par-l-etat) | Subventions aux associations | téléchargement (HTML) | 200. | vérifié |
| [Data.Subvention, subventions versées par association](https://datasubvention.beta.gouv.fr/) | Subventions aux associations | API (JSON) | Site 200, documentation 200. Appel de données impossible sans jeton. | non vérifié |
| [Répertoire national des associations](https://www.data.gouv.fr/datasets/repertoire-national-des-associations) | Subventions aux associations | API (CSV) | 200. | vérifié |
| [Sénat, commission d'enquête sur les aides publiques aux entreprises](https://www.senat.fr/rap/r24-808-1/r24-808-1.html) | Aides aux entreprises | téléchargement (HTML, PDF) | 200. | vérifié |
| [Vie publique, synthèse des aides publiques aux entreprises](https://www.vie-publique.fr/en-bref/299624-aides-publiques-aux-entreprises-combien-selevent-elles) | Aides aux entreprises | téléchargement (HTML) | 200. | vérifié |
| [Direction générale du Trésor, document sur les aides aux entreprises](https://www.tresor.economie.gouv.fr/Articles/54f1c35b-e6b0-4b6a-9929-1707e5c981ac/files/e0a8b1fa-faed-4809-9dc7-b06f0d1e2e0f) | Aides aux entreprises | téléchargement (PDF) | 200, PDF de 2,4 Mo. Le titre exact et les tableaux n'ont pas été extraits. | non vérifié |
| [Aides de minimis](https://data.economie.gouv.fr/explore/assets/aides_minimis/) | Aides aux entreprises | API (CSV, JSON) | 200 : 26 328 enregistrements. | vérifié |
| [Voies et moyens, tome II (dépenses fiscales)](https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf) | Niches fiscales | téléchargement (PDF) | 200, PDF (1,6 Mo). | vérifié |
| [FIPECO, fiche sur les dépenses fiscales](https://www.fipeco.fr/fiche/Les-d%C3%A9penses-fiscales) | Niches fiscales | téléchargement (HTML) | 200. | vérifié |
| [Liste des dépenses fiscales, open data PLF 2023](https://data.economie.gouv.fr/explore/assets/plf2023_voies_et_moyens_t2_liste_des_depenses_fiscales/) | Niches fiscales | API (CSV, JSON) | 200. | vérifié |
| [Agence France Trésor, chiffres de la dette](https://www.aft.gouv.fr/fr/principaux-chiffres-dette) | Charge de la dette | téléchargement (Non vérifié) | 403 robots. | non vérifié |
| [Banque de France, Webstat, jeu DET2 (détention des titres de l'État)](https://webstat.banque-france.fr/fr/catalogue/det2/) | Dette de l'État (détenteurs) | téléchargement (CSV) | 200, catalogue. Export CSV long 8,6 Mo, 306 séries, MAJ 23/09/2026. Au 2026-T2 : 2 659,8 Md€ de titres de l'État, 59,66 % non-résidents. | vérifié |
| [Cour des comptes, engagements financiers de l'État 2025](https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Engagements-financiers-Etat.pdf) | Charge de la dette | téléchargement (PDF) | 200, PDF. (Contrairement à d'autres liens de la Cour, celui-ci a été servi.) | vérifié |
| [OFGL, comptes des collectivités locales](https://data.ofgl.fr/pages/accueil/) | Collectivités et opérateurs | API (CSV, JSON, XLSX) | 200. Base départements : 88 417 lignes (exemple : FCTVA de l'Isère en 2012). Pages régions, communes et groupements : 200. Le site www.ofgl.fr a échoué (TLS ou timeout). | vérifié |
| [DGCL, finances locales](https://www.collectivites-locales.gouv.fr/finances-locales) | Collectivités et opérateurs | téléchargement (Non vérifié en détail) | 200. | non vérifié |
| [PLF 2027, opérateurs de l'État](https://data.economie.gouv.fr/explore/assets/plf-2027-liste-d-operateurs-par-programme-et-ministere/) | Collectivités et opérateurs | API (CSV, JSON) | 200. 31 jeux du catalogue contiennent « opérateurs ». | vérifié |
| [Insee, comptes des administrations publiques et dépenses par fonction](https://www.insee.fr/fr/statistiques/8735252) | Collectivités et opérateurs, Vue d'ensemble | API (XLSX, CSV) | 200 sur les pages citées. | vérifié |
| [info.gouv.fr, bilans financiers de France 2030 et du PIA](https://www.info.gouv.fr/organisation/secretariat-general-pour-l-investissement-sgpi/bilans-financiers-du-pia) | Investissements et France 2030 | téléchargement (Non vérifié) | 403 robots. | non vérifié |
| [info.gouv.fr, lauréats de France 2030](https://www.info.gouv.fr/grand-dossier/france-2030/laureats) | Investissements et France 2030 | téléchargement (Non vérifié) | 403 robots. | non vérifié |
| [budget.gouv.fr, documents budgétaires](https://www.budget.gouv.fr/documents-budgetaires) | Vue d'ensemble | téléchargement (PDF, parfois CSV) | 200, page courte. Les liens profonds vers les exercices 2026 et 2027 n'ont pas été relus en détail. | vérifié |
| [data.economie.gouv.fr, portail de la Direction du budget](https://data.economie.gouv.fr/api/explore/v2.1/console) | Vue d'ensemble | API (CSV, JSON) | 200. Jeux PLF 2025 par destination et opérateurs PLF 2027 présents. | vérifié |
| [data.gouv.fr, catalogue national](https://www.data.gouv.fr/api/1/swagger.json) | Vue d'ensemble, Achats publics | API (JSON (métadonnées) ; fichiers selon le jeu) | 200. | vérifié |
| [Conseil d'orientation des retraites](https://www.cor-retraites.fr/) | Vue d'ensemble, Santé, Sécu, hôpitaux | téléchargement (PDF, tableaux (non vérifiés)) | 200. | non vérifié |
| [Chaque Euro, visualisation existante](https://chaqueeuro.fr/argent-public) | Vue d'ensemble | téléchargement (HTML) | 200. | vérifié |
| [Données ouvertes de l'Assemblée nationale](https://data.assemblee-nationale.fr/) | Vue d'ensemble | téléchargement (Selon les jeux) | 200. | vérifié |
| [Données ouvertes du Sénat](https://data.senat.fr/) | Vue d'ensemble | téléchargement (Selon les jeux) | 200 sur l'accueil. | vérifié |
| [CADA et Madada, accès aux documents administratifs](https://www.cada.fr/) | Vue d'ensemble | téléchargement (HTML) | 200 sur cada.fr et madada.fr. | vérifié |
| [OCDE, APD de la France par canal et par type (DAC1)](https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC1@DF_DAC1,1.8/FRA......?startPeriod=2024&endPeriod=2024&format=csvfilewithlabels) | Aide publique au développement, Organisations internationales | API (CSV, JSON, XML) | 200, CSV de 316 Ko pour 2024. Extraction 2020-2024 dans data/raw/dac1_5y.csv. | vérifié |
| [OCDE, engagements d'APD par pays (DAC3A)](https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC3A,1.7/FRA.ALLR..USD.V?startPeriod=2024&endPeriod=2024&format=csvfilewithlabels) | Aide publique au développement | API (CSV, JSON, XML) | 200. Extractions mesures 305 et 304 dans data/raw/. | vérifié |
| [AFD, concours signés par pays et par produit (open data)](https://opendata.afd.fr/api/explore/v2.1/catalog/datasets/les-concours-de-l-afd/records?limit=1) | Aide publique au développement, Dette des pays partenaires (annulations, prêts d'État) | API (JSON, CSV) | 200. Agrégats 2024 enregistrés dans data/afd-concours-2024.json. | partiel |
| [Document de politique transversale 2026 « Politique française en faveur du développement »](https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1090070/file/1-DPT2026_Developpement.pdf) | Aide publique au développement | téléchargement (PDF) | 200, PDF de 2,4 Mo. | partiel |
| [PAP 2026, compte de concours financiers « Prêts à des États étrangers » (P851, P853)](https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1088092/file/PAP2026_CS_CCF_Prets_Etats_etrangers_ZE.pdf) | Dette des pays partenaires (annulations, prêts d'État), Aide publique au développement | téléchargement (PDF) | 200, PDF de 512 Ko. Montants P851 relus dans le texte. | vérifié |
| [PAP 2026, programme 384 (Fonds de solidarité pour le développement)](https://www.budget.gouv.fr/documentation/file-download/28175) | Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (PDF) | 200 mais page anti-robot de 212 octets (Incapsula) : PDF non récupéré par curl. | non vérifié |
| [Cour des comptes, note d'exécution budgétaire 2026 « Aide publique au développement »](https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Aide-publique-au-developpement.pdf) | Aide publique au développement | téléchargement (PDF) | Échec curl : connexion coupée (même blocage TLS que les autres pages ccomptes.fr). | non vérifié |
| [Assemblée nationale, rapport spécial APD du PLF 2026 (commission des finances)](https://www.assemblee-nationale.fr/dyn/17/rapports/cion_fin/l17b1996-tiii-a4_rapport-fond.pdf) | Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (PDF) | 200, PDF de 1 Mo. Tableau FUHS et aide alimentaire relus. | vérifié |
| [SuiviPublic, mission « Aide publique au développement » 2026](https://suivipublic.fr/budget/2026/missions/AD) | Aide publique au développement | téléchargement (HTML) | 200, page HTML de 109 Ko. | partiel |
| [Assemblée nationale, question écrite 4277 : annulations de dette (Club de Paris, PPTE, C2D)](https://questions.assemblee-nationale.fr/q17/17-4277QE.htm) | Dette des pays partenaires (annulations, prêts d'État) | téléchargement (HTML) | 200, page HTML de 96 Ko. | vérifié |
| [Club de Paris, rapports annuels](https://clubdeparis.org/sites/clubdeparis/accueil/donnees-publications/rapports-annuels.html) | Dette des pays partenaires (annulations, prêts d'État) | téléchargement (PDF) | 200 (page des rapports). Rapport 2025 hébergé par le Trésor : 200, PDF de 6,4 Mo. | partiel |
| [Assemblée nationale, question écrite 4014 : APD de la France à l'Algérie](https://questions.assemblee-nationale.fr/q17/17-4014QE.htm) | Aide publique au développement | téléchargement (HTML) | 200, page HTML de 78 Ko. | partiel |
| [Focus 2030, fiche 3 : l'APD ne finance ni l'Algérie ni la Chine](https://focus2030.org/fiche-3-decryptage-dune-fake-news-non-laide-publique-au-developpement-de-la-france-ne-finance-pas-lalgerie-ni-la-chine/) | Aide publique au développement | téléchargement (HTML) | 200. | partiel |
| [Ambassade de France en Algérie, page APD](https://dz.diplomatie.gouv.fr/fr/laide-publique-au-developpement-francaise-en-algerie) | Aide publique au développement | téléchargement (HTML) | 200, page de 31 Ko. | partiel |
| [Chiffres publics, estimations de l'aide à l'Ukraine (CSV)](https://chiffrespublics.fr/donnees/debat-aide-a-l-ukraine.csv) | Défense et Ukraine | API (CSV) | 200, CSV de 3,4 Ko relu. | vérifié |
| [Assemblée nationale, avis Action extérieure de l'État, PLF 2026 (programme 105)](https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b1990-ti_rapport-avis.pdf) | Organisations internationales | téléchargement (PDF) | 200, PDF de 1,6 Mo. Montants relus dans le texte. | vérifié |
| [PAP 2026, mission « Action extérieure de l'État »](https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087939/file/PAP2026_BG_Action_exterieure_Etat_AA.pdf) | Organisations internationales | téléchargement (PDF) | 200, PDF de 2,1 Mo. | partiel |
| [Gavi, profil donateur France](https://www.gavi.org/investing-gavi/funding/donor-profiles/france) | Organisations internationales, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (HTML) | 200, page de 194 Ko. | partiel |
| [Assemblée nationale, question écrite 15647 : Fonds mondial](https://questions.assemblee-nationale.fr/q17/17-15647QE.htm) | Organisations internationales, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (HTML) | 200. | partiel |
| [Partenariat mondial pour l'éducation, promesses de dons](https://www.globalpartnership.org/fr/funding/replenishment/financing-gpe-2030/pledges) | Organisations internationales | téléchargement (HTML) | 403 (blocage du site). | non vérifié |
| [Assemblée nationale, avis APD du PLF 2026 (tome III, open data HTML)](https://www.assemblee-nationale.fr/dyn/opendata/AVISANR5L17B1990-tIII.html) | Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (HTML) | 200, 983 Ko. | partiel |
| [Ministère de la Transition écologique, finance climat internationale 2024](https://www.ecologie.gouv.fr/presse/france-poursuit-son-engagement-financier-faveur-laction-climatique-mondiale-2024) | Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (HTML) | Échec curl (connexion sans réponse). | non vérifié |
| [Direction générale du Trésor, coopération monétaire de la zone franc](https://www.tresor.economie.gouv.fr/tresor-international/la-zone-franc/les-principes-et-modalites-de-fonctionnement-de-la-cooperation-monetaire) | Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (HTML) | 200, 32 Ko. | vérifié |
| [Cour des comptes, document 69581 (garanties zone franc)](https://www.ccomptes.fr/fr/documents/69581) | Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (PDF) | Échec curl (même blocage que ccomptes.fr). | non vérifié |
| [Banque de France, rapport annuel de la zone franc](https://www.banque-france.fr/fr/publications-et-statistiques/publications/la-zone-franc) | Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (PDF) | 200, 366 Ko. | partiel |
| [Assemblée nationale, question écrite 16-1120 : aide aux Comores](https://questions.assemblee-nationale.fr/q16/16-1120QE.htm) | Aide publique au développement | téléchargement (HTML) | 200. | partiel |
| [Parlement européen (EPRS), protocole d'accord UE-Tunisie](https://www.europarl.europa.eu/thinktank/fr/document/EPRS_ATA(2023)751467) | Budget de l'Union européenne, Autres flux internationaux (humanitaire, climat, zone franc) | téléchargement (PDF) | 403 (blocage du site). | non vérifié |
| [Conseil de l'UE, Facilité européenne pour la paix](https://www.consilium.europa.eu/fr/policies/european-peace-facility/) | Défense et Ukraine, Budget de l'Union européenne | téléchargement (HTML) | 403 (blocage du site). | non vérifié |
| [Organisation internationale de la Francophonie, ouverture de crédits 2026](https://www.francophonie.org/sites/default/files/2025-12/CMF46_resolution_ouverture_credits_2026.pdf) | Organisations internationales | téléchargement (PDF) | 200, PDF de 188 Ko, ligne France relue. | vérifié |
| [CNES, rapport annuel 2025 (contribution à l'ESA)](https://cnes.fr/sites/default/files/2026-10/rapport-annuel-cnes-2025.pdf) | Organisations internationales | téléchargement (PDF) | 200, PDF de 16 Mo. | partiel |
| [OFGL, comptes consolidés des communes](https://data.ofgl.fr/explore/dataset/ofgl-base-communes-consolidee/) | Collectivités et opérateurs | API (JSON) | 200. Totaux 2024 : fonctionnement 85,01 Md€ ; personnel 45,33 Md€. | vérifié |
| [DGFiP, comptes individuels des communes 2025](https://data.economie.gouv.fr/explore/dataset/comptes-individuels-des-communes-fichier-global-2025/) | Collectivités et opérateurs | API (CSV, JSON) | 200. Paris perso 2 844 M€ ; fperso 1 336 €/hab. | vérifié |
| [DECP fichiers consolidés (DINUM)](https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides) | Achats publics | téléchargement (JSON) | 200. Échantillon decp-2026-12.json : 28 253 marchés ; 20,5 % offre unique ; 7,8 % sans publicité. | vérifié |
| [HATVP, liste des déclarations](https://www.hatvp.fr/livraison/opendata/liste.csv) | Collectivités et opérateurs | téléchargement (CSV) | 200. 13 924 lignes au 3 déc. 2026. | vérifié |
| [Valeur du point d'indice de la fonction publique](https://www.data.gouv.fr/datasets/valeur-du-point-dindice-majore-de-la-fonction-publique) | Collectivités et opérateurs | téléchargement (CSV) | 200. Point mensuel 4,922783 € depuis 2023-07-01. | vérifié |
| [Ville de Paris, subventions aux associations](https://opendata.paris.fr/explore/dataset/subventions-associations-votees-/) | Subventions aux associations, Collectivités et opérateurs | API (CSV, JSON) | 200. 2024 : 6 903 dossiers, 297,1 M€ votés. | vérifié |
| [Publications art. 37 (10 plus hautes rémunérations)](https://www.collectivites-locales.gouv.fr/connaitre-les-acteurs-et-les-institutions/fonction-publique-territoriale/statistiques-et-bilans-sociaux/effectifs-et-remunerations) | Collectivités et opérateurs | téléchargement (HTML / PDF / CSV locaux) | 200 sur Rouen et MESR open data. DGCL liste des liens. | vérifié |
| [Barème des indemnités des élus locaux](https://politiques-sociales.caissedesdepots.fr/sites/default/files/Grille%20des%20Indemnit%C3%A9s%202024%20et%202025.pdf) | Collectivités et opérateurs | téléchargement (PDF) | 200. PDF relu : maire >100k hab. 5 960,25 €/mois max. | vérifié |
| [API Recherche d'entreprises (SIRENE)](https://recherche-entreprises.api.gouv.fr/docs/) | Achats publics | API (JSON) | 200 puis 429 sous charge. 8/12 titulaires DECP résolus à 1 req/s. | vérifié |

## À creuser

- CRS de l'OCDE (détail projet par projet, prêts et dons par secteur) : l'API renvoie 500 depuis la machine. Réessayer, ou passer par le fichier en masse (bulk download) du CRS.
- Proparco : prêts et participations par pays. Seul l'agrégat OCDE « instruments du secteur privé » (810,6 M€ en 2024) est disponible.
- AFD : séparer, par pays, les prêts comptés en APD (concessionnels) des prêts non concessionnels. Le jeu open data mêle les deux et inclut des fonds délégués par l'UE.
- Jaune « Contributions de la France aux organisations internationales » : lien officiel non retrouvé. Chercher sur budget.gouv.fr (documents budgétaires, annexes générales).
- Capital et contributions aux banques multilatérales (BEI, BERD, BAD/FAD, BAII, BIRD) : aucun montant français sourcé. Pistes : PAP du programme 110, lois de finances autorisant les souscriptions, rapports annuels des banques.
- FMI : quote-part portée de 20 155,1 à 30 232,7 millions de DTS (à relire sur Légifrance) ; prêts de DTS via le FRPC et le fonds pour la résilience : montants non trouvés.
- OTAN : financement commun militaire (budget militaire, programme d'investissement), porté par le ministère des Armées. Seuls 51 M€ de budget civil (MEAE) sont sourcés.
- DCSD (coopération de sécurité et de défense) : montant 2026 cité sans source exploitable, donc non écrit. Lire le PAP 2026 du programme 105.
- CNES et ESA : 3,7 Md€ souscrits pour 2026-2028, à relire dans le rapport du CNES. Ce n'est pas une aide : l'essentiel revient en contrats.
- Ukraine : chiffre officiel de l'aide civile et financière (prêts P853 de 2022, garanties) et part française de la Facilité pour l'Ukraine (274 M€ en 2025) à relire dans le document budgétaire d'origine.
- Zone franc : montant des appels en garantie (BEAC 72,3 M€ en 2022, à relire) et éventuels coûts pour la BCEAO et la BCC (Comores).
- Migration : aide liée (Tunisie, Libye) passe surtout par l'UE. Chercher les contributions françaises au fonds fiduciaire d'urgence de l'UE pour l'Afrique.
- Mayotte et Comores : montant du plan France-Comores après 2022.
- Cour des comptes (notes d'exécution APD et engagements financiers) : liens profonds bloqués à curl ; ouvrir au navigateur.
- Budget de l'UE : solde net de la France (contribution moins retours) depuis le rapport financier de la Commission ; page commission.europa.eu limitée (429).
- Aide humanitaire totale : additionner FUHS, aide alimentaire programmée, contributions volontaires aux agences et part humanitaire de l'APD (mesure 216 de l'OCDE).

## Page Députés (6 décembre 2026)

Script reproductible : `data/deputes/build_deputes.py` (écrit `app/src/data/deputes.json`, `app/public/deputes.json` et `app/public/deputes-declarations.json`). Chaque lancement relit les dumps avec un GET conditionnel. Les dumps bruts restent dans `data/raw/deputes/` (ignoré par git). Le barème de la fiche n° 7 reste recopié dans le script.

| Source | Accès | Test (6 déc. 2026) | Fiabilité |
|---|---|---|---|
| [Assemblée nationale, députés en exercice (AMO10)](https://data.assemblee-nationale.fr/acteurs/deputes-en-exercice) | ZIP JSON, Licence Ouverte, régénéré chaque nuit | 200. 574 titulaires, groupes, circonscriptions, places, fonctions. Dernière modification du fichier : 6 déc. 2026, 03 h 50. | vérifié |
| [Assemblée nationale, scrutins publics (XVIIe)](https://data.assemblee-nationale.fr/travaux-parlementaires/votes) | ZIP JSON, Licence Ouverte | 200. 10 362 scrutins du 8 oct. 2024 au 4 déc. 2026 (101 solennels ou motions de censure, 10 261 ordinaires), vote nominatif et délégation. | vérifié |
| [Assemblée nationale, agenda et présence en réunion](https://data.assemblee-nationale.fr/travaux-parlementaires/agendas) | ZIP JSON, Licence Ouverte | 200. Présence « présent / excusé / absent » aux réunions des 8 commissions permanentes. | vérifié |
| [Fiche de synthèse n° 7, situation matérielle du député (janvier 2026)](https://www.assemblee-nationale.fr/dyn/synthese/deputes-groupes-parlementaires/la-situation-materielle-du-depute) | HTML et PDF | 200. Indemnité 7 637,39 € brut / 5 953,34 € net ; DFP ; crédit collaborateurs 11 463 € ; indemnités de fonction. | vérifié |
| [Usage de la DFP](https://www.assemblee-nationale.fr/dyn/deontologie/fiches-pratiques/frais-de-mandat) | HTML | 200. Montants de la DFP selon le territoire (métropole 7 238,04 €). | vérifié |
| [Budget 2026 de l’Assemblée nationale](https://www.assemblee-nationale.fr/dyn/17/divers/budget/Presentation-Budget-AN-2026.html) | HTML | 200. Indemnités 53,81 M€, collaborateurs 83,80 M€, DFP 54,07 M€, déplacements 7,60 M€, budget total 644,01 M€. | vérifié |
| [Règlement de l’Assemblée (juillet 2025), art. 42 et 159](https://www.assemblee-nationale.fr/dyn/17/divers/texte_reference/02_reglement_assemblee_nationale.pdf) | PDF | 200. Retenues sur l’indemnité de fonction en cas de faible participation aux scrutins solennels ou d’absences en commission. | vérifié |
| [Datan, députés actifs (data.gouv.fr)](https://www.data.gouv.fr/datasets/deputes-actifs-de-lassemblee-nationale-informations-et-statistiques) | CSV, Licence Ouverte, 16 nov. 2026 | Recoupement seulement (écart médian 0,5 point sur tous les scrutins). Pas une source affichée. | vérifié |
| NosDéputés.fr (ODbL) | API JSON | Écarté : les données publiques portent encore sur la 16e législature (liste en mandat vide, synthèse arrêtée au 12 juillet 2024). | écarté |

| [Répertoire national des élus (data.gouv.fr)](https://www.data.gouv.fr/datasets/repertoire-national-des-elus-1) | CSV, Licence Ouverte 2.0, snapshot du 20 novembre 2026 | Maires, conseillers municipaux, départementaux, régionaux, EPCI. Jointure nom + prénom + date de naissance. | vérifié |
| [Code électoral, article LO141-1](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052081093) | HTML | Incompatibilités en vigueur au 1er janvier 2026. Clause transitoire pour les conseils départementaux. | vérifié |
| [DGCL, indemnité de fonction des élus locaux](https://www.collectivites-locales.gouv.fr/connaitre-les-acteurs-et-les-institutions/elus-locaux/conditions-dexercice-des-mandats-locaux/indemnite-de-fonction) | HTML | Plafond après cotisations : 8 897,93 € par mois « au 1er janvier 2025 ». La page n’est pas à jour pour 2026. | vérifié |
| [HATVP, open data](https://www.hatvp.fr/opendata/) | XML et CSV, Licence Ouverte, fichier du 2 décembre 2026 | Activités, participations, conjoint, collaborateurs. Patrimoine non repris. | vérifié |
| [Assemblée, questions (XVIIe)](https://data.assemblee-nationale.fr/travaux-parlementaires/questions) | ZIP JSON, Licence Ouverte | Questions écrites (53 003 054 octets, 6 déc. 2026), questions au gouvernement, questions orales sans débat. | vérifié |
| [Assemblée, historique des députés (AMO30)](https://data.assemblee-nationale.fr/acteurs/historique-des-deputes) | ZIP JSON, Licence Ouverte | Mandats depuis juin 1997. Sert à compter les législatures, pas à inventer une ancienneté avant 1997. | vérifié |

Limites retenues sur la page : pas de taux de présence officiel en séance ; un vote par procuration est compté au nom du député absent ; travail en circonscription ou en commission ; votes à main levée sans trace ; pas de classement. Le montant par scrutin est un calcul du site (indemnité mensuelle brute × mois ÷ scrutins avec un vote au nom), pas un chiffre de l’Assemblée. Pas de patrimoine HATVP, pas d’indemnité locale réelle, pas de « dépassement du plafond » par personne. L’hémicycle est un dessin simplifié (ordre usuel des groupes, pas le plan officiel des places). La pastille signale uniquement une incompatibilité lue dans LO141-1 et le répertoire du 20 novembre 2026. La typographie de la DFP pour les élus de l’étranger (« 7 7,68,85 ») a été lue 7 768,85 € (six circonscriptions « Europe », cinq « hors Europe »).

### Mise à jour du 8 décembre 2026 (page Députés)
- **Fichiers produits** par `data/deputes/build_deputes.py` (via `data/deputes/sorties.py`) :
  - `app/src/data/deputes.json` et `app/public/deputes.json` : données légères, sans les lignes HATVP, plus `vacants` (sièges sans titulaire) ;
  - `app/public/deputes-declarations.json` : lignes HATVP par identifiant de député (`{"PA…": [...]}`). La page le charge à l'ouverture de la première fiche.
- **Années HATVP** : chaque ligne porte `ys`, la liste `[année, montant, partielle]` de toutes les années publiées. `partielle` vaut 1 quand la déclaration indique un début après janvier ou une fin avant décembre de cette année (« année partielle possible »).
- **Sièges vacants** : `vacants` est lu dans AMO30 (mandats de la XVIIe législature) : circonscriptions sans mandat en cours au jour de génération, avec le dernier titulaire, la date et la cause de fin de mandat. Au 6 décembre 2026 : 3 sièges (Aube 2e, Gironde 11e, Charente-Maritime 5e), fin le 30 septembre 2026, « Élection au Sénat ».
- **Mise à jour partielle** : `python3 data/deputes/maj_declarations_vacants.py` ne recalcule que `ht` et `vacants`, à partir de `data/raw/deputes/declarations.xml` (HATVP) et `data/raw/deputes/amo30.zip`. Utile quand le cache complet manque (questions, répertoire des élus).
- **API locale** : `/deputes` et `/deputes/<id>` recollent les lignes HATVP (`ht`) et exposent `vacants`.
- **Hémicycle** : l'incompatibilité est signalée par une pastille de notification rouge « ! » sur le siège, agrandie pour rester visible à 360 px.

## Page Eurodéputés (8 décembre 2026)

Script : `data/eurodeputes/build_eurodeputes.py`. JSON : `app/src/data/eurodeputes.json` et `app/public/eurodeputes.json`. Fact-check : `docs/eurodeputes-factcheck.md`. Les XML bruts restent dans `data/raw/` (ignoré par git).

| Indicateur | Source relue | Valeur au 8 décembre 2026 |
|---|---|---|
| Sièges de la France | Décision (UE) 2023/2061, article 3, CELEX 32023D2061 | 81 |
| Élus en fonction | API `data.europarl.europa.eu` `show-current`, pays FR | 80, donc 1 siège sans titulaire |
| Salaire brut mensuel | Statut 2005/684 art. 10 (38,5 %), règlement 2016/300 (112,5 % du grade 16 échelon 3), JO C/2025/6564 (AD16/3 = 25 986,17 €) | 11 255,26 € |
| Frais généraux | Décision du Bureau, CELEX 32024D02814 | 4 950 € par mois |
| Indemnité journalière | Modification CELEX 32026D00685, depuis le 1er février 2026 | 359 € |
| Plafond assistants | Modification CELEX 32025D06778, depuis le 1er juillet 2025 | 32 072 € par mois |
| Voyages dans l'État d'élection | Même décision M5, article 23 | 24 allers-retours ; 26 000 km en voiture pour la France |
| Votes | XML `VOTE_ROLLCALL_PLENARY`, intentions exclues | 119 jours, du 17 juillet 2024 au 26 novembre 2026 |
| Présence en plénière | XML `LIST_ATTEND_PLENARY` | 130 jours |
| Présence en commission, questions, rapports, amendements | Non fournis par personne dans les flux lus | non estimés |
| HATVP | `liste.csv`, mandat contenant « Europe », nom unique | joint, sans patrimoine |

Le net après impôt européen n'est pas recalculé (barème du règlement 260/68 non appliqué). Aucune personne n'est nommée pour une sanction ou une condamnation : aucune décision de ce type n'a été versée au dossier de la page.

## Prochaines étapes

État au 3 déc. 2026 : voir `docs/feuille-de-route-restante.md` (état du projet en 10 lignes, priorités, actions pour Nathan).

1. **CADA ciblées** (modèle prêt dans `docs/cada-chorus-et-prix-unitaires.md`, rien envoyé) : un marché à offre unique de Marseille, un marché subséquent Resah/UniHA, le motif du choix à Saint-Carreuc. Seule voie pour des prix unitaires hors délibérations.
2. **Clé INSEE gratuite** (inscription sur portail-api.insee.fr, action de Nathan) : facultative, le Parquet SIRENE suffit.
3. **Resah : rapprocher les subséquents de leurs accords-cadres** (7 sur 128 retrouvés dans DECP) ; compléter la liste des centrales d'achat.
4. **Prix unitaires** : élargir par veille de délibérations d'avenants (2 acheteurs sur ~13 examinés donnent des prix unitaires) ; ne rien scraper sur les agrégateurs aux CGU fermées.
5. **OECP 2023** : PDF non archivé ; retenter Wayback plus tard ou passer par CADA.
6. **Relire les chiffres « partiel »** de index.html et retenter l'API CRS de l'OCDE (APD par secteur).
7. **Pas de push** tant que Nathan n'a pas validé (LISEZMOI-push.md).

### Eurostat, intérêts versés par les administrations publiques (D.41)

- **id :** `eurostat-gov-10a-main-d41`
- **URL :** https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr
- **Poste(s) :** Charge d'intérêts de la dette (toutes les administrations publiques)
- **Périmètre :** Intérêts à payer (opération D.41, `na_item=D41PAY`) par toutes les administrations publiques (S13 : État, collectivités locales, Sécurité sociale), France, annuel. Comptabilité nationale. Repères du même jeu : part du PIB (`PC_GDP`) et total des dépenses (`TE`). Administration centrale seule : `sector=S1311`.
- **API :** oui. JSON-stat, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_main?format=JSON&lang=fr&geo=FR&sector=S13&na_item=D41PAY&unit=MIO_EUR&sinceTimePeriod=2005"
```

- **Format :** JSON (archivé dans `data/dette/raw/eurostat-gov_10a_main-*.json`)
- **Licence :** Réutilisation libre avec mention de la source (Eurostat).
- **Historique :** 1995 à 2025 pour la France.
- **Mise à jour :** jeu mis à jour le 21 octobre 2026.
- **Test du 8 décembre 2026 :** 200. Intérêts 2025 : 65 720,9 M€ (2,2 % du PIB). Point bas 2020 : 29 724,1 M€. Administration centrale 2025 : 53 458,0 M€.
- **Fiabilité :** vérifié
- **Limites :** Comptabilité nationale, pas la comptabilité budgétaire : le programme 117 du budget de l'État (exécution 2025 : 50,9 Md€) et la mission « Engagements financiers de l'État » (53,2 Md€ dépensés en 2025, 60,3 Md€ votés pour 2026) sont d'autres contours. Le PLF 2027 est un montant proposé.
- **Alimente :** Bloc « Ce que coûte la dette chaque année » du ticket de la France ; `dette-interets.json` (script `data/dette/build_interets.py`) ; endpoint `/dette/interets`.

## Journal des modifications

Ajouter une ligne datée (heure de Paris) à chaque passage.

- **2026-12-08** — Page `/eurodeputes/` : 80 élus en fonction sur 81 sièges (décision 2023/2061). Salaire brut 11 255,26 € calculé depuis le statut (38,5 %), le règlement 2016/300 (112,5 %) et le barème AD16 échelon 3 (25 986,17 €). Frais généraux 4 950 €, indemnité journalière 359 €, assistants 32 072 €. Votes nominaux : 119 jours du 17 juillet 2024 au 26 novembre 2026. Présence en plénière : 130 jours. Présence en commission, questions, rapports et amendements non publiés par personne : non estimés. Script `data/eurodeputes/build_eurodeputes.py`. Endpoints `/eurodeputes` et `/eurodeputes/<id>`.
- **2026-12-08** — Bloc « Ce que coûte la dette chaque année » : intérêts D.41 versés par toutes les administrations publiques (Eurostat gov_10a_main), 65,7 Md€ en 2025 (2,2 % du PIB), série 2005-2025 ; comparaison avec le budget de l'État (programme 117 et mission « Engagements financiers », 2025 exécuté, 2026 voté, 2027 proposé). Script `data/dette/build_interets.py`. Endpoint `/dette/interets`.
- **2026-12-07** — Bloc « À qui on doit la dette » (branche `dette-detenteurs`, non fusionnée) : jeu DET2 de la Banque de France (Webstat), script `data/dette/build_dette.py`, encours des titres de l'État 2 659,8 Md€ au 2e trimestre 2026 (valeur de marché), dont 59,66 % détenus par des investisseurs étrangers (non-résidents). Libellés en langage courant ; exemples de catégories d'investisseurs cités d'après le rapport d'activité 2025 de l'Agence France Trésor (PDF sur Vie publique, le site aft.gouv.fr bloque les robots). Endpoint `/dette/detenteurs`.
- **2026-12-06 soir** — Page `/deputes/` (branche `deputes-v2`) : pastille d’incompatibilité (LO141-1 et répertoire des élus du 20 novembre 2026), plafond DGCL affiché à part, HATVP sans patrimoine, ancienneté depuis 1997, questions, déports, missions, montant par scrutin calculé par le site. Script `data/deputes/build_deputes.py`.
- **2026-12-06** — Page `/deputes/` (branche `deputes`, non publiée) : rémunération et avantages 2026 (fiche n° 7, budget de l’Assemblée), 574 députés (AMO10), participation aux scrutins publics et présence en commission (open data, Licence Ouverte). Script `data/deputes/build_deputes.py`. Aucun classement. Voir la section « Page Députés » plus bas.
- **2026-12-03** — Grain local : communes OFGL/CIC, DECP échantillon, salaires, connecteurs 8 OK/2 KO, onglets UI, challenge voix haute.
- **2026-12-02 matin** — Page de cadrage et inventaire des postes de dépense rédigés (hors dépôt, sur la page Canvas).
- **2026-12-02 10:31** — Premier site statique : catalogue de 58 sources, cas de l'aide à la Chine, couverture et trous. Création du dépôt GitHub refusée par le jeton (LISEZMOI-push.md).
- **2026-12-02 11:00** — Recensement de toutes les aides et transferts vers l'étranger : 30 sources ajoutées (OCDE DAC1, DAC3A, AFD, dette, Ukraine, organisations internationales, climat, zone franc). Tableau par pays dans data/aide-par-pays.json. index.html devient une vue graphique ; docs/sources.md fusionné dans SOURCES.md.
- **2026-12-03 (boucle 3-5)** — API : limiteur par hôte, exports ODS, SIRENE Parquet, TED, BOAMP ; offre unique robuste (Marseille 70→19,9 %, Resah 72→32,7 % hors subséquents) ; pilote de prix unitaires (Vélizy, Saint-Carreuc) et bloc app « Prix unitaires ».

## Fiches détaillées

Une fiche par source (ex-`docs/sources.md`, fusionné ici). Facilité de récupération : 1 = PDF ou accès bloqué, 5 = API ouverte sans clé.

### OCDE, flux d'aide par pays receveur (DAC2A)

- **id :** `ocde-dac2a`
- **URL :** https://sdmx.oecd.org/public/rest/dataflow/OECD.DCD.FSD
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Tous les donateurs et receveurs : APD nette, brute, dons, prêts, remboursements, coopération technique, humanitaire, part multilatérale imputée.
- **API :** oui. SDMX REST, sans clé. Jeu DSD_DAC2@DF_DAC2A, version 1.7. Dimensions : DONOR, RECIPIENT, MEASURE, UNIT_MEASURE, PRICE_BASE.
- **Exemple d'appel :**

```bash
curl -sS "https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC2A,1.7/FRA.CHN..USD.V?startPeriod=2015&endPeriod=2025&format=csvfilewithlabels"
```

- **Format :** CSV, JSON, XML
- **Licence :** Conditions d'utilisation de l'OCDE, à lire avant réutilisation
- **Historique :** Testé de 2015 à 2025
- **Mise à jour :** Données préliminaires en avril, détaillées en fin d'année (détail 2025 attendu en décembre 2026)
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200. Extraction France vers tous les receveurs, 2020-2024, 7 mesures (net, brut, dons, prêts, remboursements, multilatéral imputé, humanitaire) dans data/raw/. Pas d'unité euro (404) : dollars seulement.
- **Fiabilité :** vérifié
- **Dernier montant :** 15 074 M$ (2024) ; nature : dons et prêts ; mesure : versements nets et bruts ; détail par pays : oui
- **Chiffres relevés :** APD nette 2024 : 15 074 M$ (brute 18 082 M$, dons 13 277 M$, prêts bruts 4 714 M$). Afrique 3 339 M$ nets. Premier pays : Côte d'Ivoire 444 M$.
- **Alimente :** data/aide-par-pays.json et tableau par pays de index.html.

### OCDE, projet par projet (CRS)

- **id :** `ocde-crs`
- **URL :** https://sdmx.oecd.org/public/rest/dataflow/OECD.DCD.FSD/DSD_CRS@DF_CRS/1.7
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Chaque activité d'aide : secteur, type d'aide (dont bourses et coûts d'étudiants), canal, receveur.
- **API :** oui. Dataflow listé (DSD_CRS@DF_CRS 1.7). L'appel de données a échoué (HTTP 500). Explorateur : https://data-explorer.oecd.org/ (200).
- **Exemple d'appel :**

```bash
curl -sS "https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_CRS@DF_CRS,1.7/FRA.CHN.1000.100._T._T.D.V?startPeriod=2018&endPeriod=2024&format=csvfilewithlabels"
```

- **Format :** CSV (explorateur, fichiers en masse)
- **Licence :** Conditions d'utilisation de l'OCDE, à lire
- **Historique :** Non testé (données inaccessibles par l'API le 2 décembre 2026)
- **Mise à jour :** Comme le CAD, annuel
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** Structure 200 ; six clés de données essayées : HTTP 500. Le flux est annoté « non production ».
- **Fiabilité :** non vérifié
- **Limites :** API de données en échec (HTTP 500) ; le détail par projet n'a pas pu être lu.
- **Alimente :** Détail de la nature de l'aide (écolage, prêts, dons) une fois l'accès rétabli.

### AFD, données ouvertes

- **id :** `afd-opendata`
- **URL :** https://opendata.afd.fr/api/explore/v2.1/catalog/datasets
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Projets et financements de l'Agence française de développement, par pays, y compris les lignes de prêts aux conditions du marché.
- **API :** oui. Opendatasoft Explore v2.1, sans clé. 23 jeux, dont les-projets-de-l-afd (2 374 enregistrements).
- **Exemple d'appel :**

```bash
curl -sS "https://opendata.afd.fr/api/explore/v2.1/catalog/datasets?limit=0"
```

- **Format :** CSV, JSON, XLSX
- **Licence :** À lire sur chaque jeu
- **Historique :** Le jeu les-projets-de-l-afd a été modifié le 2 décembre 2026
- **Mise à jour :** Les projets : mise à jour observée le jour du test
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. 23 jeux. Filtre Chine : 18 lignes (16 prêts d'environ 1 018 M et 2 fonds délégués de l'UE d'environ 13 M ; unité non précisée par l'API, probablement l'euro).
- **Fiabilité :** vérifié
- **Chiffres relevés :** 18 lignes Chine dans les-projets-de-l-afd au 2 décembre 2026.
- **Alimente :** Fiche Chine (prêts de marché, hors APD), liste des projets par pays.

### IATI (transparence de l'aide)

- **id :** `iati`
- **URL :** https://datastore.iatistandard.org/
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Activités déclarées par l'AFD et d'autres acteurs français (tableau de bord IATI, via recherche web : 4 631 activités, 154 pays). Jeu data.gouv.fr : 97 fichiers XML.
- **API :** oui. Datastore IATI, sans clé. La requête de test n'a rien renvoyé : syntaxe à revoir. d-portal.org : 200.
- **Exemple d'appel :**

```bash
curl -sS "https://datastore.iatistandard.org/search/activity?q=reporting_org_ref:FR-3&rows=0"
```

- **Format :** XML IATI
- **Licence :** Libre selon le déclarant, à vérifier
- **Historique :** Fichiers data.gouv.fr mis à jour le 24 novembre 2026
- **Mise à jour :** Mensuelle d'après la fiche data.gouv.fr
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** Datastore 200, d-portal 200 ; tableau de bord IATI : 403 robots ; les URL iatiregistry.org/publisher/afd : 404.
- **Fiabilité :** non vérifié
- **Limites :** Tableau de bord IATI bloqué aux robots (403) ; la requête Datastore n'a rien renvoyé.
- **Alimente :** Complément projet par projet de l'APD, hors agrégats OCDE.

### LFI 2026 et PLF 2027, détail par mission et programme (Comptes Publics)

- **id :** `lfi-csv`
- **URL :** https://comptespublics.fr/donnees/budget/lfi-2026.csv
- **Poste(s) :** Aide publique au développement, Défense et Ukraine, Charge de la dette, Investissements et France 2030, Organisations internationales, Vue d'ensemble
- **Périmètre :** Crédits de paiement (CP) et autorisations d'engagement (AE) votés (LFI 2026) ou proposés (PLF 2027) par mission et programme. Source dérivée de la loi, pas le fichier officiel de la Direction du budget.
- **API :** non. Fichier CSV statique. PLF 2027 : https://comptespublics.fr/donnees/budget/plf-2027.csv. Page : https://comptespublics.fr/lois-de-finances/2026
- **Exemple d'appel :**

```bash
curl -sS -O "https://comptespublics.fr/donnees/budget/lfi-2026.csv"
```

- **Format :** CSV
- **Licence :** Non indiquée sur le fichier, à demander à l'éditeur
- **Historique :** Seulement 2026 et 2027 : les URL lfi-2024.csv et lfi-2025.csv renvoient 404
- **Mise à jour :** À chaque loi ou projet de loi de finances
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200, 17 Ko. Mission APD 3,57 Md€ CP (2026) / 3,17 Md€ (PLF 2027, proposé). Défense 66,48 / 73,15. Charge de la dette (P117) 58,62 / 72,37. France 2030 4,40 / 4,0. Remboursements et dégrèvements 145,6 / 144,51.
- **Fiabilité :** vérifié
- **Chiffres relevés :** LFI 2026 : mission APD 3,57 Md€ CP ; Défense 66,48 Md€ CP ; programme 117 (dette) 58,62 Md€ CP.
- **Alimente :** Totaux par mission pour l'État : APD (P110, P209), Défense, dette, France 2030, contributions.

### Sénat, rapport spécial Aide publique au développement, PLF 2026

- **id :** `senat-apd-plf2026`
- **URL :** https://www.senat.fr/fileadmin/Commissions/Finances/2025-2026/PLF_2026/NP/APD_-_PLF_2026_-_NP.pdf
- **Poste(s) :** Aide publique au développement, Organisations internationales
- **Périmètre :** Analyse de la mission APD et des contributions multilatérales, dont la Banque mondiale (AID).
- **API :** non. Aucun. Document parlementaire en PDF.
- **Format :** PDF
- **Licence :** Réutilisation des documents du Sénat, à vérifier
- **Historique :** Un rapport par projet de loi de finances
- **Mise à jour :** Annuelle, à l'automne
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 144,3 M€ à verser à l'AID en 2026 ; engagement AID-21 de 1,2 Md€ sur 2025-2027 (chiffres lus dans le rapport, à relire avant publication).
- **Alimente :** Contributions à la Banque mondiale, commentaire de la mission APD.

### Assemblée nationale, avis affaires étrangères sur l'APD, PLF 2026

- **id :** `an-avis-apd`
- **URL :** https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b1990-tiii_rapport-avis.pdf
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Avis de la commission des affaires étrangères sur l'aide publique au développement.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des documents de l'Assemblée, à vérifier
- **Historique :** Un avis par projet de loi de finances
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF.
- **Fiabilité :** vérifié
- **Alimente :** Contexte et débat parlementaire sur l'APD.

### Sénat, question écrite sur l'AFD et la Chine

- **id :** `senat-qe-chine`
- **URL :** https://www.senat.fr/questions/base/2024/qSEQ241000408.html
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Réponse officielle du gouvernement sur le partenariat de l'AFD avec la Chine : Proparco, prêts, comptage en APD.
- **API :** non. Pas d'API testée sur cette page. Les données ouvertes du Sénat sont sur https://data.senat.fr/ (200).
- **Format :** HTML
- **Licence :** Réutilisation des documents du Sénat, à vérifier
- **Historique :** Les questions écrites existent depuis les années 1980 (durée non vérifiée ici)
- **Mise à jour :** Au fil des questions et réponses
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Proparco : 140 M€ au secteur privé chinois de 2018 à 2023 ; la Chine n'est plus comptée en APD depuis 2021 (réponse 2024).
- **Alimente :** Fiche Chine (Proparco, sortie du champ de l'APD depuis 2021).

### Légifrance, loi de finances (prélèvement sur recettes UE, LPM, quote-part FMI)

- **id :** `legifrance-psr-ue`
- **URL :** https://www.legifrance.gouv.fr/
- **Poste(s) :** Budget de l'Union européenne, Défense et Ukraine, Organisations internationales
- **Périmètre :** Textes votés : article 143 de la loi n° 2026-103 (PSR-UE), loi de programmation militaire, article 159 de la loi n° 2025-127 (quote-part FMI).
- **API :** oui. API Légifrance via PISTE (https://piste.gouv.fr/, 200), OAuth, compte requis.
- **Exemple d'appel :**

```bash
curl -sS -o /dev/null -w "%{http_code}" "https://www.legifrance.gouv.fr/"
```

- **Format :** HTML, PDF
- **Licence :** Licence Ouverte (non vérifiée sur la page, 403 robots)
- **Historique :** Lois depuis 1945 (non vérifié)
- **Mise à jour :** À chaque publication au Journal officiel
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 403 robots sur les liens profonds et sur l'accueil. PISTE : 200. Les montants ci-dessous viennent de la recherche web, à relire sur Légifrance.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** PSR-UE 2026 voté : 28 439 880 549 €. Quote-part FMI portée de 20 155,1 à 30 232,7 millions de DTS (à vérifier). LPM : relèvement annoncé par la loi n° 2026-791, à vérifier.
- **Limites :** Légifrance refuse les outils automatiques (403). Chiffres relevés par la recherche web, non rouverts.
- **Alimente :** Montants votés du PSR-UE, enveloppes de la LPM, quote-part FMI.

### Commission européenne, Financial Transparency System

- **id :** `eu-fts`
- **URL :** https://ec.europa.eu/budget/financial-transparency-system/
- **Poste(s) :** Budget de l'Union européenne
- **Périmètre :** Bénéficiaires directs des fonds gérés par la Commission, par pays et par programme.
- **API :** non. Exports sur le site, non testés. Une URL de téléchargement devinée a renvoyé 404.
- **Format :** Exports sur le site, non testés
- **Licence :** Licence européenne, à lire
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 sur la page d'accueil.
- **Fiabilité :** non vérifié
- **Limites :** Aucun fichier d'export n'a été téléchargé ; l'URL de téléchargement devinée renvoie 404.
- **Alimente :** Retours de l'UE par bénéficiaire, pour le solde net France.

### Commission européenne, dépenses et recettes 2021-2027

- **id :** `eu-spending-revenue`
- **URL :** https://commission.europa.eu/strategy-and-policy/eu-budget/long-term-eu-budget/2021-2027/spending-and-revenue_en
- **Poste(s) :** Budget de l'Union européenne
- **Périmètre :** Contributions et retours par État membre, cadre financier 2021-2027.
- **API :** non. Aucun test d'API.
- **Format :** Non vérifié
- **Licence :** À lire sur le site de la Commission
- **Historique :** Cadre 2021-2027
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 429 : limitation de débit, page non lue.
- **Fiabilité :** non vérifié
- **Limites :** La page a renvoyé 429, elle n'a pas été lue.
- **Alimente :** Solde net de la France vis-à-vis du budget de l'UE.

### Sénat, note Action extérieure de l'État, PLF 2026

- **id :** `senat-aee-plf2026`
- **URL :** https://www.senat.fr/fileadmin/cru-1762483659/Commissions/Finances/2025-2026/PLF_2026/NP/AEE_NP_PLF_2026.pdf
- **Poste(s) :** Budget de l'Union européenne, Organisations internationales
- **Périmètre :** Programme 105 : contributions de la France aux organisations internationales, dont l'ONU et les opérations de maintien de la paix.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des documents du Sénat, à vérifier
- **Historique :** Un rapport par projet de loi de finances
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Action 4 du programme 105 en 2026 : 602,9 M€, dont 205,4 M€ d'opérations de paix et 397,5 M€ de contributions (277 M€ ONU et agences). À relire dans le PDF avant publication.
- **Alimente :** Fiche organisations internationales, contributions obligatoires.

### Chiffres publics (source secondaire)

- **id :** `chiffrespublics`
- **URL :** https://chiffrespublics.fr/debats/aide-a-l-ukraine/
- **Poste(s) :** Budget de l'Union européenne, Défense et Ukraine
- **Périmètre :** Synthèses journalistiques citant des sources officielles : aide à l'Ukraine, retours de l'UE. Ne jamais utiliser seule.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** Source secondaire, à citer comme telle
- **Historique :** Non vérifié
- **Mise à jour :** Au fil des dossiers
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Retours UE environ 16,5 Md€ dont PAC environ 9,5 Md€, solde net 2026 environ −7,9 Md€ (à recouper). Ukraine : fourchette 6,2 à 27,2 Md€ selon le périmètre.
- **Alimente :** Repères et fourchettes, toujours recoupés avec une source primaire.

### SIPRI, dépenses militaires

- **id :** `sipri`
- **URL :** https://www.sipri.org/databases/milex
- **Poste(s) :** Défense et Ukraine
- **Périmètre :** Dépenses militaires par pays, comparables entre eux.
- **API :** non. Fichier XLSX annoncé ; le téléchargement direct a échoué en TLS depuis la boîte. Fiche PDF d'avril 2026 : https://www.sipri.org/sites/default/files/2026-04/2604_milex_2025.pdf
- **Exemple d'appel :**

```bash
curl -sS -O "https://www.sipri.org/sites/default/files/2026-04/2604_milex_2025.pdf"
```

- **Format :** XLSX, PDF
- **Licence :** Citer le SIPRI ; conditions à lire
- **Historique :** Séries longues (durée non vérifiée)
- **Mise à jour :** Annuelle, fiche en avril
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** Page 200. PDF 200 (731 Ko) : France 68,0 Md$ US en 2025, 2,0 % du PIB, +1,5 %.
- **Fiabilité :** vérifié
- **Chiffres relevés :** France 2025 : 68,0 Md$ US, 2,0 % du PIB (SIPRI, avril 2026).
- **Alimente :** Comparaison internationale des dépenses de défense.

### OTAN, dépenses de défense

- **id :** `otan-depenses`
- **URL :** https://www.nato.int/content/dam/nato/webready/documents/finance/def-exp-2025-en.pdf
- **Poste(s) :** Défense et Ukraine, Organisations internationales
- **Périmètre :** Dépenses selon la définition OTAN, par Allié. Page d'accompagnement : https://www.nato.int/cps/en/natohq/topics_67655.htm (200).
- **API :** non. Aucun.
- **Format :** PDF
- **Licence :** À lire sur le site de l'OTAN
- **Historique :** Un rapport par an
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 (la taille du PDF n'a pas été lue par curl).
- **Fiabilité :** non vérifié
- **Chiffres relevés :** France 2025e : 61 780 M€, 2,05 % du PIB (à relire dans le PDF).
- **Limites :** Le PDF a répondu 200 mais sa taille n'a pas été lue ; le chiffre 2025 vient de la recherche web.
- **Alimente :** Comparaison OTAN, objectif de 2 % du PIB.

### Cour des comptes, Budget de l'État en 2025, mission Défense

- **id :** `ccomptes-defense`
- **URL :** https://program-evaluation.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Defense.pdf
- **Poste(s) :** Défense et Ukraine
- **Périmètre :** Exécution 2025 de la mission Défense : crédits hors pensions, surcoûts des opérations extérieures et missions intérieures, soutien à l'Ukraine, flanc OTAN.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des publications de la Cour, à vérifier
- **Historique :** Un rapport par exercice, en avril
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Échec TLS depuis la boîte. L'accueil https://www.ccomptes.fr/ répond 200.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** 50,5 Md€ de CP hors pensions en 2025 ; OPEX-MISSINT 954,1 M€ (1 212,3 M€ en 2024) ; Ukraine 593 M€ ; flanc OTAN 342 M€ (à relire).
- **Limites :** Connexion sécurisée impossible depuis la boîte. Chiffres relevés par la recherche web, PDF non ouvert.
- **Alimente :** Exécution réelle de la défense, OPEX, Ukraine au sens budgétaire.

### Eurostat, dépenses des administrations publiques par fonction (COFOG)

- **id :** `eurostat-cofog`
- **URL :** https://ec.europa.eu/eurostat/databrowser/view/gov_10a_exp/default/table?lang=fr
- **Poste(s) :** Défense et Ukraine, Santé, Sécu, hôpitaux, Vue d'ensemble
- **Périmètre :** Dépenses des APU par fonction (COFOG), comparables en Europe. Défense = GF02, santé = GF07.
- **API :** oui. JSON-stat, sans clé. Jeu gov_10a_exp.
- **Exemple d'appel :**

```bash
curl -sS "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10a_exp?format=JSON&lang=EN&geo=FR&unit=MIO_EUR&sector=S13&na_item=TE&cofog99=GF02&time=2023&time=2024"
```

- **Format :** JSON, CSV
- **Licence :** Réutilisation libre avec mention de la source
- **Historique :** Séries longues, à préciser par téléchargement
- **Mise à jour :** Jeu mis à jour le 21 octobre 2026
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200. France, fonction défense : 51 179,8 M€ en 2023 et 54 199,0 M€ en 2024. La fonction santé (GF07) n'a pas été relue dans le même appel.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Défense (COFOG GF02) France 2024 : 54 199,0 M€.
- **Alimente :** Vue d'ensemble APU, comparaison européenne, total défense au sens des comptes nationaux.

### Kiel Institute, Ukraine Support Tracker

- **id :** `kiel-ukraine`
- **URL :** https://www.ifw-kiel.de/topics/war-against-ukraine/ukraine-support-tracker/
- **Poste(s) :** Défense et Ukraine
- **Périmètre :** Aides à l'Ukraine par donateur : militaire, financière, humanitaire, selon une méthode unique.
- **API :** non. Fichier XLSX à télécharger. Une URL de fichier devinée a renvoyé 404.
- **Format :** XLSX (lien de téléchargement à prendre sur la page)
- **Licence :** À lire sur le site de l'IfW Kiel
- **Historique :** Depuis février 2022
- **Mise à jour :** Plusieurs fois par an
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200 sur la page.
- **Fiabilité :** vérifié
- **Chiffres relevés :** France, fin août 2026 (31e édition) : 6,23 Md€ militaire, 7,91 Md€ bilatéral ; 27,16 Md€ en ajoutant 19,3 Md€ de part de l'aide UE attribuée à la France par l'institut. Chiffres relus dans le CSV de Chiffres publics.
- **Alimente :** Fiche Ukraine, comparaison internationale.

### DREES, Les dépenses de santé en 2025

- **id :** `drees-pdf`
- **URL :** https://drees.solidarites-sante.gouv.fr/sites/default/files/2026-09/Les%20d%C3%A9penses%20de%20sant%C3%A9%20en%202025_0.pdf
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** Comptes de la santé : qui paie quoi (Sécurité sociale, complémentaires, ménages).
- **API :** non. PDF. Les séries sont aussi sur data.drees.
- **Format :** PDF
- **Licence :** À lire sur le site de la DREES
- **Historique :** Séries annuelles depuis 1950 (non vérifié)
- **Mise à jour :** Publication annuelle, ici en septembre
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Dépense courante de santé au sens international 2025 : 353,2 Md€ (11,8 % du PIB), dont 256,5 Md€ de consommation de soins et biens médicaux.
- **Alimente :** Total de la dépense de santé, part des financeurs.

### data.drees, catalogue statistique de la santé

- **id :** `data-drees`
- **URL :** https://data.drees.solidarites-sante.gouv.fr/pages/accueil/
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** 265 jeux : établissements, personnels, dépenses de santé.
- **API :** oui. Opendatasoft Explore v2.1, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://data.drees.solidarites-sante.gouv.fr/api/explore/v2.1/catalog/datasets?limit=0"
```

- **Format :** CSV, JSON, XLSX
- **Licence :** Licence par jeu, souvent Licence Ouverte
- **Historique :** Variable selon le jeu
- **Mise à jour :** Variable selon le jeu
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Catalogue accessible.
- **Fiabilité :** vérifié
- **Alimente :** Séries détaillées de la santé, complément du PDF DREES.

### data.ameli, dépenses d'assurance maladie

- **id :** `data-ameli`
- **URL :** https://data.ameli.fr/api/explore/v2.1/catalog/datasets/depenses/records?limit=1
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** Dépenses remboursées par pathologie et par poste. 51 jeux au catalogue. La page d'accueil a renvoyé 404 ; l'API fonctionne.
- **API :** oui. Opendatasoft Explore v2.1, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://data.ameli.fr/api/explore/v2.1/catalog/datasets/depenses/records?limit=1"
```

- **Format :** CSV, JSON
- **Licence :** ODbL
- **Historique :** À partir de 2021 dans l'exemple lu
- **Mise à jour :** Non vérifiée précisément
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200 : 24 800 enregistrements. Exemple : 3,66 Md€ remboursés en 2021 pour une catégorie d'affections de longue durée.
- **Fiabilité :** vérifié
- **Alimente :** Détail des dépenses d'assurance maladie par pathologie.

### Sécurité sociale, annexes des lois de financement

- **id :** `secu-site`
- **URL :** https://www.securite-sociale.fr/
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** ONDAM, comptes des régimes, rapports à la commission des comptes.
- **API :** non. Non testé.
- **Format :** PDF, tableaux (non vérifiés en détail)
- **Licence :** À lire
- **Historique :** Annuel
- **Mise à jour :** Annuelle, et au fil des LFSS
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 sur l'accueil. Une URL profonde devinée a renvoyé 404.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** ONDAM 2026 : 274,4 Md€ (loi n° 2025-1403) ; PLFSS 2027 le rectifie à 273,3 Md€ (chiffres de recherche web, à relire dans la loi).
- **Limites :** Les annexes chiffrées n'ont pas été téléchargées ; seule la page d'accueil a été ouverte.
- **Alimente :** ONDAM voté et exécuté, comptes des régimes.

### Cour des comptes, application des lois de financement de la Sécu 2025

- **id :** `ccomptes-ralfss`
- **URL :** https://program-evaluation.ccomptes.fr/sites/default/files/2025-05/20250526-RALFSS-2025-Execution-Ondam.pdf
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** Exécution de l'ONDAM et investissement hospitalier du Ségur.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des publications de la Cour, à vérifier
- **Historique :** Annuel, en mai
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Échec TLS depuis la boîte.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** Ségur : 6,5 Md€ d'aide, 3,3 Md€ décaissés de 2021 à 2024 (à relire).
- **Limites :** PDF non ouvert (TLS). Chiffres du Ségur relevés par la recherche web.
- **Alimente :** Investissements hospitaliers, exécution de l'ONDAM.

### ATIH et ScanSanté

- **id :** `atih-scansante`
- **URL :** https://www.atih.sante.fr/
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** Activité et financement des hôpitaux, par établissement.
- **API :** non. Non testé.
- **Format :** Tableaux en ligne ; formats non vérifiés
- **Licence :** Non vérifiée
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** ATIH : 200. ScanSanté : 403 robots. La page open-data de l'ATIH a renvoyé 404.
- **Fiabilité :** non vérifié
- **Limites :** ScanSanté bloqué aux robots ; pas de jeu open data trouvé à l'URL essayée.
- **Alimente :** Détail hospitalier par établissement, une fois les fichiers récupérés à la main.

### ANAP et Hospidiag

- **id :** `anap-hospidiag`
- **URL :** https://www.anap.fr/
- **Poste(s) :** Santé, Sécu, hôpitaux
- **Périmètre :** Indicateurs de gestion des établissements de santé.
- **API :** non. Non testé.
- **Format :** Non vérifié
- **Licence :** Non vérifiée
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** ANAP : 200. Hospidiag : 403 robots.
- **Fiabilité :** non vérifié
- **Limites :** Hospidiag bloqué aux robots ; aucun fichier n'a été téléchargé.
- **Alimente :** Indicateurs de gestion hospitalière, en complément de l'ATIH.

### Données essentielles de la commande publique (DECP)

- **id :** `decp`
- **URL :** https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides
- **Poste(s) :** Achats publics
- **Périmètre :** Marchés publics et concessions : acheteur, titulaire (SIRET), objet, code CPV, montant, durée, lieu.
- **API :** oui. API data.gouv.fr, sans clé. Fichier consolidé decp-global.json, 1,06 Go. Mise à jour quotidienne.
- **Exemple d'appel :**

```bash
curl -sS "https://www.data.gouv.fr/api/1/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides/"
```

- **Format :** JSON, CSV, Parquet
- **Licence :** À lire sur la fiche (souvent Licence Ouverte)
- **Historique :** Depuis 2019 environ (non vérifié)
- **Mise à jour :** Quotidienne
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200. Lecture des premiers octets d'un fichier mensuel : marché de 31 000 €, avec SIRET de l'acheteur et du titulaire.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Fichier consolidé de 1,06 Go au moment du test.
- **Alimente :** Qui vend quoi à l'État et aux collectivités, par fournisseur.

### decp.info, moteur de recherche sur les DECP

- **id :** `decp-info`
- **URL :** https://decp.info/
- **Poste(s) :** Achats publics
- **Périmètre :** Interface de recherche sur les données essentielles de la commande publique.
- **API :** non. Non vérifié.
- **Format :** HTML
- **Licence :** Réutilisation des DECP, à confirmer
- **Historique :** Suit les DECP
- **Mise à jour :** Suit les DECP
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Exploration manuelle des marchés, complément du fichier brut.

### BOAMP, avis de marchés publics

- **id :** `boamp`
- **URL :** https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records?limit=0
- **Poste(s) :** Achats publics
- **Périmètre :** Avis d'appels d'offres et d'attribution publiés en France, depuis 2015. La page données-ouvertes du BOAMP a renvoyé 404 ; l'API Opendatasoft fonctionne.
- **API :** oui. Opendatasoft Explore v2.1, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/records?limit=0"
```

- **Format :** CSV, JSON
- **Licence :** À lire sur le jeu
- **Historique :** Depuis 2015
- **Mise à jour :** Quotidienne
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200 : 1 732 425 avis.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 1 732 425 avis depuis 2015.
- **Alimente :** Avis de marchés, à croiser avec les DECP (attributions).

### TED, avis européens de marchés

- **id :** `ted`
- **URL :** https://docs.ted.europa.eu/api/latest/index.html
- **Poste(s) :** Achats publics
- **Périmètre :** Avis européens, tous pays, filtrable sur l'acheteur français. Portail : https://ted.europa.eu/en/ (200).
- **API :** oui. POST https://api.ted.europa.eu/v3/notices/search, sans clé pour la recherche.
- **Exemple d'appel :**

```bash
curl -sS -X POST https://api.ted.europa.eu/v3/notices/search -H 'Content-Type: application/json' -d '{"query":"buyer-country=FRA","fields":["notice-title"],"limit":1}'
```

- **Format :** JSON
- **Licence :** Réutilisation libre (non vérifiée en détail)
- **Historique :** Depuis 2015 environ (non vérifié)
- **Mise à jour :** Continue
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** Documentation 200. POST avec buyer-country=FRA : 200, 952 156 avis.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 952 156 avis d'acheteurs français.
- **Alimente :** Marchés européens des acheteurs français, complément du BOAMP.

### Observatoire économique de la commande publique

- **id :** `oecp`
- **URL :** https://www.economie.gouv.fr/daj/observatoire-economique-commande-publique
- **Poste(s) :** Achats publics
- **Périmètre :** Statistiques et rapport annuel sur le poids des marchés publics.
- **API :** non. Aucun.
- **Format :** PDF, XLSX (non vérifiés)
- **Licence :** Non vérifiée
- **Historique :** Annuel
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 403 robots.
- **Fiabilité :** non vérifié
- **Limites :** Page bloquée aux robots (403) ; aucun rapport n'a été téléchargé.
- **Alimente :** Chiffres agrégés du poids de la commande publique.

### Jaune « Effort financier de l'État en faveur des associations », PLF 2027

- **id :** `jaune-asso-pdf`
- **URL :** https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1129753/file/14-Jaune%202027%20-%20Effort%20financier%20de%20l%27Etat%20en%20faveur%20des%20associations.pdf
- **Poste(s) :** Subventions aux associations
- **Périmètre :** Flux de l'État vers les associations, par programme. Un « jaune » est une annexe du projet de loi de finances.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des documents de l'Assemblée, à vérifier
- **Historique :** Annuel, avec le projet de loi de finances
- **Mise à jour :** Annuelle, à l'automne
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF (1,3 Mo).
- **Fiabilité :** vérifié
- **Chiffres relevés :** 8,947 Md€ de subventions en 2025 (94 808 versements) ; 10,504 Md€ tous flux confondus.
- **Alimente :** Total des subventions aux associations, détail par programme.

### Jaune associations, données ouvertes (PLF 2025)

- **id :** `jaune-asso-data`
- **URL :** https://data.economie.gouv.fr/explore/assets/plf25-donnees-de-l-annexe-jaune-effort-financier-de-l-etat-en-faveur-des-associations/
- **Poste(s) :** Subventions aux associations
- **Périmètre :** Lignes du jaune PLF 2025 en tableau. L'édition 2027 n'a pas été retrouvée en open data.
- **API :** oui. Opendatasoft, sans clé, sur data.economie.gouv.fr.
- **Exemple d'appel :**

```bash
curl -sS "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets?limit=5&where=search(title,%22associations%22)"
```

- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Historique :** Édition PLF 2025
- **Mise à jour :** Annuelle, quand le jeu est publié
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Tableau réutilisable des subventions, en attendant l'édition 2027.

### Comptes Publics, article sur les 10,5 Md€ versés aux associations

- **id :** `cp-asso`
- **URL :** https://comptespublics.fr/articles/associations-10-5-milliards-verses-par-l-etat
- **Poste(s) :** Subventions aux associations
- **Périmètre :** Lecture journalistique du jaune associations. Source secondaire.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** Source secondaire
- **Historique :** PLF 2027
- **Mise à jour :** Ponctuel
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Repère de lecture, à recouper avec le PDF du jaune.

### Data.Subvention, subventions versées par association

- **id :** `data-subvention`
- **URL :** https://datasubvention.beta.gouv.fr/
- **Poste(s) :** Subventions aux associations
- **Périmètre :** Demandes depuis 2018 et paiements Chorus, par SIRET, SIREN ou RNA. Documentation API Entreprise disponible (200).
- **API :** oui. API Entreprise, accès réservé aux administrations, jeton obligatoire.
- **Format :** JSON
- **Licence :** Accès restreint
- **Historique :** Depuis 2018
- **Mise à jour :** Suit Chorus
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Site 200, documentation 200. Appel de données impossible sans jeton.
- **Fiabilité :** non vérifié
- **Limites :** API réservée aux administrations ; aucun enregistrement n'a pu être lu.
- **Alimente :** Détail par association, inaccessible au site grand public sans ouverture des données.

### Répertoire national des associations

- **id :** `rna`
- **URL :** https://www.data.gouv.fr/datasets/repertoire-national-des-associations
- **Poste(s) :** Subventions aux associations
- **Périmètre :** Identité des associations, pour croiser avec les subventions.
- **API :** oui. API data.gouv.fr, sans clé en lecture.
- **Format :** CSV
- **Licence :** À lire sur la fiche
- **Historique :** Répertoire vivant
- **Mise à jour :** Régulière
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Référentiel des associations, jointure avec les subventions.

### Sénat, commission d'enquête sur les aides publiques aux entreprises

- **id :** `senat-aides-entreprises`
- **URL :** https://www.senat.fr/rap/r24-808-1/r24-808-1.html
- **Poste(s) :** Aides aux entreprises
- **Périmètre :** Recensement et évaluation des aides. Le rapport constate un « défaut de données officielles ».
- **API :** non. Aucun. HTML et PDF.
- **Format :** HTML, PDF
- **Licence :** Réutilisation des documents du Sénat, à vérifier
- **Historique :** Rapport de 2025
- **Mise à jour :** Ponctuel
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 211 Md€ au sens large en 2023, dont 108 Md€ au sens strict.
- **Alimente :** Fourchette des aides aux entreprises, définition des périmètres.

### Vie publique, synthèse des aides publiques aux entreprises

- **id :** `vie-publique-aides`
- **URL :** https://www.vie-publique.fr/en-bref/299624-aides-publiques-aux-entreprises-combien-selevent-elles
- **Poste(s) :** Aides aux entreprises
- **Périmètre :** Synthèse des chiffres officiels et parlementaires.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** À lire sur vie-publique.fr
- **Historique :** Actualisé par la rédaction
- **Mise à jour :** Ponctuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Repère de lecture, à recouper avec le rapport du Sénat et Bercy.

### Direction générale du Trésor, document sur les aides aux entreprises

- **id :** `tresor-aides-pdf`
- **URL :** https://www.tresor.economie.gouv.fr/Articles/54f1c35b-e6b0-4b6a-9929-1707e5c981ac/files/e0a8b1fa-faed-4809-9dc7-b06f0d1e2e0f
- **Poste(s) :** Aides aux entreprises
- **Périmètre :** Recensement de l'État, source pressentie des chiffres de Bercy pour 2024 (à confirmer en ouvrant le PDF).
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** À lire
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF de 2,4 Mo. Le titre exact et les tableaux n'ont pas été extraits.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** Bercy 2024, d'après la recherche web : 59,8 Md€ (socle) et 166,1 Md€ (sens large), à relire dans le PDF.
- **Limites :** Le PDF a été téléchargé (200) mais son contenu n'a pas été relu ici.
- **Alimente :** Chiffres « socle » et « sens large » de Bercy, une fois le document relu.

### Aides de minimis

- **id :** `aides-minimis`
- **URL :** https://data.economie.gouv.fr/explore/assets/aides_minimis/
- **Poste(s) :** Aides aux entreprises
- **Périmètre :** Petites aides individuelles aux entreprises, sous le seuil « de minimis » du droit européen.
- **API :** oui. Opendatasoft, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/aides_minimis/records?limit=0"
```

- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Historique :** Non vérifié en détail
- **Mise à jour :** Non vérifiée précisément
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200 : 26 328 enregistrements.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 26 328 enregistrements au 2 décembre 2026.
- **Alimente :** Détail d'une partie seulement des aides aux entreprises, loin du total.

### Voies et moyens, tome II (dépenses fiscales)

- **id :** `voies-moyens-t2`
- **URL :** https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1087933/file/Voies_et_moyens_Tome_2_2026.pdf
- **Poste(s) :** Niches fiscales
- **Périmètre :** Chaque niche fiscale : objectif, coût, bénéficiaires. Une niche, ou dépense fiscale, est un impôt que l'État choisit de ne pas percevoir.
- **API :** non. Aucun. PDF. Édition PLF 2026 ici.
- **Format :** PDF
- **Licence :** Réutilisation des documents de l'Assemblée, à vérifier
- **Historique :** Annuel
- **Mise à jour :** Annuelle, à l'automne
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF (1,6 Mo).
- **Fiabilité :** vérifié
- **Alimente :** Liste et coût des niches fiscales.

### FIPECO, fiche sur les dépenses fiscales

- **id :** `fipeco-niches`
- **URL :** https://www.fipeco.fr/fiche/Les-d%C3%A9penses-fiscales
- **Poste(s) :** Niches fiscales
- **Périmètre :** Décompte, méthodes et évolutions des niches, à partir du tome II des voies et moyens. Source secondaire spécialisée.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** Source secondaire, citer FIPECO et le PLF
- **Historique :** Mise à jour avec chaque PLF
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Chiffres relevés :** PLF 2027 : 459 niches, dont 403 chiffrées. Coût 105,6 Md€ en 2025 (ancienne méthode) et 91,7 Md€ avec la nouvelle méthode de calcul de la TVA.
- **Alimente :** Lecture des totaux et du changement de méthode TVA.

### Liste des dépenses fiscales, open data PLF 2023

- **id :** `niches-plf2023-data`
- **URL :** https://data.economie.gouv.fr/explore/assets/plf2023_voies_et_moyens_t2_liste_des_depenses_fiscales/
- **Poste(s) :** Niches fiscales
- **Périmètre :** Liste des niches en tableau. Les éditions suivantes n'ont pas été retrouvées en open data, seulement en PDF.
- **API :** oui. Opendatasoft, sans clé.
- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Historique :** Dernière modification le 10 mars 2023, donc périmé pour le chiffrage actuel
- **Mise à jour :** Plus mis à jour depuis 2023
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Structure de la liste, pas les montants 2025-2027.

### Agence France Trésor, chiffres de la dette

- **id :** `aft`
- **URL :** https://www.aft.gouv.fr/fr/principaux-chiffres-dette
- **Poste(s) :** Charge de la dette
- **Périmètre :** Encours de la dette négociable, maturité, répartition des détenteurs, courbe des taux.
- **API :** non. Données ouvertes annoncées, non testées (page en 403).
- **Format :** Non vérifié
- **Licence :** Non vérifiée
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée (souvent hebdomadaire ou mensuelle d'après la recherche web)
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 403 robots.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** Encours au 30 septembre 2026 : 2 921,147 Md€ (recherche web, à relire sur le site de l'AFT).
- **Limites :** AFT refuse les outils automatiques (403).
- **Alimente :** Encours et détenteurs de la dette de l'État.


### Banque de France, Webstat DET2 (détention des titres de l'État)

- **id :** `bdf-webstat-det2`
- **URL :** https://webstat.banque-france.fr/fr/catalogue/det2/
- **Poste(s) :** Dette de l'État (détenteurs)
- **Périmètre :** Détention des titres négociables de l'État (secteur S13111, instruments F3 : OAT, bons du Trésor, etc.) par les résidents et les non-résidents, en valeur de marché, trimestriel depuis 2008.
- **API :** oui, mais une clé gratuite est demandée. Non utilisée. Export CSV manuel (format long).
- **Format :** CSV (séparateur « ; », décimale virgule)
- **Licence :** Données de la Banque de France, accès libre et gratuit sur Webstat ; réutilisation avec mention de la source (mentions légales : https://webstat.banque-france.fr/fr/mentions-legales/).
- **Historique :** Trimestriel, 2008-T1 à 2026-T2 dans l'export du 7 décembre 2026.
- **Mise à jour :** 23 septembre 2026 (horodatage des séries du fichier).
- **Facilité :** 3/5 (export manuel ; l'API demande une inscription gratuite)
- **Test du 7 décembre 2026 :** catalogue 200. Export CSV long déjà téléchargé (8,6 Mo, 22 571 lignes, 306 séries). Script `data/dette/build_dette.py` : au 2e trimestre 2026, encours 2 659,764 Md€, dont 59,66 % non-résidents (1 586,764 Md€) et 40,34 % résidents. Les groupes exclusifs somment au total ; les pourcentages officiels (UNIT=PC) collent aux encours. L'Agence France Trésor reste en 403 pour les robots, donc pas de recoupement sur l'encours facial.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Voir ci-dessus (2e trimestre 2026, valeur de marché).
- **Limites :** Valeur de marché, pas valeur faciale (dette de Maastricht). État seul, titres négociables seulement — pas la Sécurité sociale ni les collectivités. Le fichier ne détaille pas les non-résidents par type de prêteur ni par pays (la ventilation par secteur porte sur la détention résidente : [Titres de dette financière](https://www.banque-france.fr/fr/titres-de-dette-financiere)).
- **Source qualitative complémentaire :** Agence France Trésor, [Rapport d'activité 2025](https://www.vie-publique.fr/files/rapport/pdf/304185.pdf) (copie Vie publique ; page officielle : https://www.aft.gouv.fr/fr/rapports-activite, 403 pour les robots). Les détenteurs, en France comme à l'étranger, sont notamment des banques centrales, des fonds souverains, des gestionnaires d'actifs, des banques, des compagnies d'assurance et des fonds de pension. L'AFT décrit l'ensemble de la base au 31 décembre 2025, pas un chiffrage par type de la seule part non-résidente au 2026-T2.
- **Alimente :** Bloc « À qui on doit la dette » du ticket de la France ; `dette.json` ; endpoint `/dette/detenteurs`.

### Cour des comptes, engagements financiers de l'État 2025

- **id :** `ccomptes-dette`
- **URL :** https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Engagements-financiers-Etat.pdf
- **Poste(s) :** Charge de la dette
- **Périmètre :** Exécution de la charge de la dette et analyse des engagements financiers.
- **API :** non. Aucun. PDF.
- **Format :** PDF
- **Licence :** Réutilisation des publications de la Cour, à vérifier
- **Historique :** Annuel, en avril
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200, PDF. (Contrairement à d'autres liens de la Cour, celui-ci a été servi.)
- **Fiabilité :** vérifié
- **Alimente :** Exécution de la charge de la dette, écart au voté.

### OFGL, comptes des collectivités locales

- **id :** `ofgl`
- **URL :** https://data.ofgl.fr/pages/accueil/
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Départements, régions, communes, intercommunalités, syndicats : recettes et dépenses par agrégat et par habitant. Pages testées : bases départements, régions, communes et groupements à fiscalité propre.
- **API :** oui. Opendatasoft Explore v2.1, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://data.ofgl.fr/api/explore/v2.1/catalog/datasets/ofgl-base-departements-consolidee/records?limit=1"
```

- **Format :** CSV, JSON, XLSX
- **Licence :** Licence Ouverte v2.0
- **Historique :** Depuis 2012 pour les départements
- **Mise à jour :** Annuelle
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Base départements : 88 417 lignes (exemple : FCTVA de l'Isère en 2012). Pages régions, communes et groupements : 200. Le site www.ofgl.fr a échoué (TLS ou timeout).
- **Fiabilité :** vérifié
- **Chiffres relevés :** 88 417 lignes dans la seule base des départements.
- **Alimente :** Dépenses des collectivités, par collectivité et par habitant.

### DGCL, finances locales

- **id :** `dgcl`
- **URL :** https://www.collectivites-locales.gouv.fr/finances-locales
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Dotations de l'État aux collectivités, fiscalité locale.
- **API :** non. Non testé.
- **Format :** Non vérifié en détail
- **Licence :** Non vérifiée
- **Historique :** Annuel
- **Mise à jour :** Annuelle
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** non vérifié
- **Limites :** La page d'accueil répond 200, aucun fichier n'a été téléchargé ni relu.
- **Alimente :** Dotations et fiscalité locale, complément de l'OFGL.

### PLF 2027, opérateurs de l'État

- **id :** `operateurs-plf2027`
- **URL :** https://data.economie.gouv.fr/explore/assets/plf-2027-liste-d-operateurs-par-programme-et-ministere/
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Liste des opérateurs par programme ; d'autres jeux PLF 2027 donnent les comptes de résultat, bilans, emplois et rémunérations.
- **API :** oui. Opendatasoft, sans clé, sur data.economie.gouv.fr.
- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Historique :** Jeux modifiés les 9 et 24 novembre 2026
- **Mise à jour :** Annuelle, avec le PLF
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. 31 jeux du catalogue contiennent « opérateurs ».
- **Fiabilité :** vérifié
- **Alimente :** Budgets des universités, agences et autres opérateurs.

### Insee, comptes des administrations publiques et dépenses par fonction

- **id :** `insee-apu`
- **URL :** https://www.insee.fr/fr/statistiques/8735252
- **Poste(s) :** Collectivités et opérateurs, Vue d'ensemble
- **Périmètre :** État, collectivités, opérateurs, Sécurité sociale, et ventilation par fonction (COFOG). Tableaux et catalogue Insee également testés (200).
- **API :** oui. Portail API Insee https://portail-api.insee.fr/ (200), clé gratuite. Non testé avec une clé.
- **Format :** XLSX, CSV
- **Licence :** Licence Ouverte (à confirmer sur chaque tableau)
- **Historique :** Comptes nationaux, séries longues
- **Mise à jour :** Annuelle
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200 sur les pages citées.
- **Fiabilité :** vérifié
- **Chiffres relevés :** APU 2024 : 1 672 Md€, soit 57,0 % du PIB (Insee Première n° 2093). Collectivités 322 Md€, opérateurs 122 Md€ (2024).
- **Alimente :** Vue « tout l'argent public », totaux par administration et par fonction.

### info.gouv.fr, bilans financiers de France 2030 et du PIA

- **id :** `france2030-bilan`
- **URL :** https://www.info.gouv.fr/organisation/secretariat-general-pour-l-investissement-sgpi/bilans-financiers-du-pia
- **Poste(s) :** Investissements et France 2030
- **Périmètre :** Montants engagés et décaissés du plan France 2030, par action.
- **API :** non. Non testé.
- **Format :** Non vérifié
- **Licence :** Non vérifiée
- **Historique :** Trimestriel d'après la recherche web
- **Mise à jour :** Trimestrielle (non vérifiée)
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 403 robots.
- **Fiabilité :** non vérifié
- **Chiffres relevés :** T1 2026, d'après la recherche web : enveloppe 54 Md€, 42 Md€ engagés, 18,1 Md€ décaissés, 9 410 projets, 11 580 bénéficiaires.
- **Limites :** Page bloquée aux robots (403).
- **Alimente :** Suivi d'exécution de France 2030.

### info.gouv.fr, lauréats de France 2030

- **id :** `france2030-laureats`
- **URL :** https://www.info.gouv.fr/grand-dossier/france-2030/laureats
- **Poste(s) :** Investissements et France 2030
- **Périmètre :** Liste des projets et bénéficiaires.
- **API :** non. Non testé.
- **Format :** Non vérifié
- **Licence :** Non vérifiée
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 403 robots.
- **Fiabilité :** non vérifié
- **Limites :** Page bloquée aux robots (403).
- **Alimente :** Liste des bénéficiaires de France 2030, une fois récupérée à la main.

### budget.gouv.fr, documents budgétaires

- **id :** `budget-gouv`
- **URL :** https://www.budget.gouv.fr/documents-budgetaires
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** PLF, LFI, loi de règlement, projets et rapports annuels de performances, jaunes, documents de politique transversale.
- **API :** non. Aucun.
- **Format :** PDF, parfois CSV
- **Licence :** Licence Ouverte (non vérifiée)
- **Historique :** Annuel
- **Mise à jour :** Annuelle, et au fil des textes
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, page courte. Les liens profonds vers les exercices 2026 et 2027 n'ont pas été relus en détail.
- **Fiabilité :** vérifié
- **Alimente :** Point d'entrée vers les jaunes et les documents de politique transversale.

### data.economie.gouv.fr, portail de la Direction du budget

- **id :** `data-economie`
- **URL :** https://data.economie.gouv.fr/api/explore/v2.1/console
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** Catalogue des jeux budgétaires : PLF par destination, situations mensuelles, PLRG, jaunes, opérateurs. Dernier jeu par destination trouvé : PLF 2025 (11 octobre 2024). Pas de LFI 2026 officielle trouvée sur ce portail.
- **API :** oui. Opendatasoft Explore v2.1, sans clé.
- **Exemple d'appel :**

```bash
curl -sS "https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets?limit=10&where=search(title,%22destination%22)"
```

- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Historique :** Jeux récents à partir du PLF 2025 ; beaucoup de jeux anciens (2012-2014) encore en ligne
- **Mise à jour :** À chaque PLF, et mensuelle pour l'exécution
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Jeux PLF 2025 par destination et opérateurs PLF 2027 présents.
- **Fiabilité :** vérifié
- **Alimente :** Source officielle privilégiée pour le budget de l'État, quand le jeu de l'année est publié.

### data.gouv.fr, catalogue national

- **id :** `data-gouv-api`
- **URL :** https://www.data.gouv.fr/api/1/swagger.json
- **Poste(s) :** Vue d'ensemble, Achats publics
- **Périmètre :** Tous les jeux publiés par l'administration française, dont les DECP et le RNA.
- **API :** oui. API REST, sans clé en lecture.
- **Exemple d'appel :**

```bash
curl -sS "https://www.data.gouv.fr/api/1/datasets/?q=budget&page_size=5"
```

- **Format :** JSON (métadonnées) ; fichiers selon le jeu
- **Licence :** Selon le jeu, souvent Licence Ouverte
- **Historique :** Catalogue vivant
- **Mise à jour :** Continue
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Découverte de nouveaux jeux, téléchargement des DECP et du RNA.

### Conseil d'orientation des retraites

- **id :** `cor`
- **URL :** https://www.cor-retraites.fr/
- **Poste(s) :** Vue d'ensemble, Santé, Sécu, hôpitaux
- **Périmètre :** Dépenses de retraites et projections. Les retraites sont le premier poste des APU, surtout hors budget de l'État.
- **API :** non. Non testé.
- **Format :** PDF, tableaux (non vérifiés)
- **Licence :** Non vérifiée
- **Historique :** Rapports annuels
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** non vérifié
- **Limites :** Page d'accueil seulement ; aucun rapport n'a été téléchargé.
- **Alimente :** Explications et projections du poste retraites.

### Chaque Euro, visualisation existante

- **id :** `chaqueeuro`
- **URL :** https://chaqueeuro.fr/argent-public
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** Site existant qui montre déjà une partie de l'argent public. Utile comme repère, pas comme source primaire.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** À lire sur le site
- **Historique :** Non vérifié
- **Mise à jour :** Non vérifiée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Inspiration d'interface, pas une source de chiffres à reprendre tels quels.

### Données ouvertes de l'Assemblée nationale

- **id :** `data-an`
- **URL :** https://data.assemblee-nationale.fr/
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** Travaux parlementaires, dont les questions écrites, utiles pour combler les trous de données.
- **API :** non. Portail de données, API non testée.
- **Format :** Selon les jeux
- **Licence :** À lire sur le portail
- **Historique :** Travaux de l'Assemblée
- **Mise à jour :** Continue
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** vérifié
- **Alimente :** Piste pour combler les trous : questions écrites, rapports.

### Données ouvertes du Sénat

- **id :** `data-senat`
- **URL :** https://data.senat.fr/
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** Travaux du Sénat, dont les questions écrites.
- **API :** non. Portail de données. Certaines pages profondes ont renvoyé 403.
- **Format :** Selon les jeux
- **Licence :** À lire sur le portail
- **Historique :** Travaux du Sénat
- **Mise à jour :** Continue
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200 sur l'accueil.
- **Fiabilité :** vérifié
- **Alimente :** Piste pour combler les trous : questions écrites, rapports.

### CADA et Madada, accès aux documents administratifs

- **id :** `cada`
- **URL :** https://www.cada.fr/
- **Poste(s) :** Vue d'ensemble
- **Périmètre :** Procédure pour demander un document administratif non publié (délai d'un mois, puis saisine de la CADA). Madada (https://madada.fr/, 200) aide à déposer et suivre une demande.
- **API :** non. Aucun.
- **Format :** HTML
- **Licence :** Sans objet
- **Historique :** Institution permanente
- **Mise à jour :** Sans objet
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 sur cada.fr et madada.fr.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Les délais et conditions sont à relire sur cada.fr avant d'écrire.
- **Alimente :** Piste pour ouvrir les trous : Chorus par fournisseur, tableur des niches, détail des subventions.

### OCDE, APD de la France par canal et par type (DAC1)

- **id :** `ocde-dac1`
- **URL :** https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC1@DF_DAC1,1.8/FRA......?startPeriod=2024&endPeriod=2024&format=csvfilewithlabels
- **Poste(s) :** Aide publique au développement, Organisations internationales
- **Périmètre :** Totaux France : bilatéral, multilatéral par famille (UE, IDA, ONU, banques régionales), réfugiés en France, étudiants (écolage), dette, aide budgétaire, frais administratifs, instruments du secteur privé. Seul jeu OCDE disponible en euros.
- **API :** oui. SDMX REST sans clé. Clé à 7 dimensions, FRA en premier. Unité « National currency » = euros.
- **Exemple d'appel :**

```bash
curl -sS "https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC1@DF_DAC1,1.8/FRA......?startPeriod=2020&endPeriod=2024&format=csvfilewithlabels"
```

- **Format :** CSV, JSON, XML
- **Licence :** Conditions d'utilisation de l'OCDE, à lire avant réutilisation
- **Historique :** Testé de 2020 à 2024
- **Mise à jour :** Préliminaire en avril, définitif en fin d'année
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200, CSV de 316 Ko pour 2024. Extraction 2020-2024 dans data/raw/dac1_5y.csv.
- **Fiabilité :** vérifié
- **Dernier montant :** 13 937 M€ (2024) ; nature : dons, prêts, annulations, coûts imputés ; mesure : versements nets ; détail par pays : non
- **Chiffres relevés :** APD nette 2024 : 13 937 M€ (15 074 M$), dont bilatéral 7 755 M€ et multilatéral 6 183 M€ ; institutions UE 3 533 M€ ; réfugiés en France 1 135 M€ ; étudiants 1 020 M€ dont écolage 827 M€ ; dette 94 M€.
- **Alimente :** Graphique « aide par canal » et data/aide-par-pays.json (rubrique canaux).

### OCDE, engagements d'APD par pays (DAC3A)

- **id :** `ocde-dac3a`
- **URL :** https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC3A,1.7/FRA.ALLR..USD.V?startPeriod=2024&endPeriod=2024&format=csvfilewithlabels
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Engagements (promesses de l'année) par pays receveur : APD engagée, dons, prêts, coopération technique, souscriptions au capital.
- **API :** oui. SDMX REST sans clé. Mesures 305 (APD), 301 (dons), 304 (prêts), 306 (coopération technique), 310 (capital). Dollars seulement.
- **Exemple d'appel :**

```bash
curl -sS "https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC3A,1.7/FRA..305.USD.V?startPeriod=2020&endPeriod=2024&format=csvfilewithlabels"
```

- **Format :** CSV, JSON, XML
- **Licence :** Conditions d'utilisation de l'OCDE, à lire avant réutilisation
- **Historique :** Testé de 2020 à 2024
- **Mise à jour :** Fin d'année
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Extractions mesures 305 et 304 dans data/raw/.
- **Fiabilité :** vérifié
- **Dernier montant :** 18 506 M$ (2024) ; nature : dons et prêts ; mesure : engagements ; détail par pays : oui
- **Chiffres relevés :** Engagements d'APD 2024, tous receveurs : 18 506 M$, dont dons 13 384 M$ et prêts 5 031 M$.
- **Alimente :** Colonnes « engagements » de data/aide-par-pays.json.

### AFD, concours signés par pays et par produit (open data)

- **id :** `afd-concours`
- **URL :** https://opendata.afd.fr/api/explore/v2.1/catalog/datasets/les-concours-de-l-afd/records?limit=1
- **Poste(s) :** Aide publique au développement, Dette des pays partenaires (annulations, prêts d'État)
- **Périmètre :** Chaque financement signé par l'AFD : pays, prêt ou subvention, montant, année de signature, fonds délégués (UE ou autres bailleurs).
- **API :** oui. Opendatasoft v2.1 sans clé. Agrégation possible : select=sum(...), group_by, where=year(annee_signature)=2024.
- **Exemple d'appel :**

```bash
curl -sSG "https://opendata.afd.fr/api/explore/v2.1/catalog/datasets/les-concours-de-l-afd/records" --data-urlencode "select=groupe_de_produit,sum(sum_transaction_value_text) as total" --data-urlencode "where=year(annee_signature)=2024" --data-urlencode "group_by=groupe_de_produit"
```

- **Format :** JSON, CSV
- **Licence :** Licence Ouverte
- **Historique :** Signatures 2016 à 2026 (années complètes à partir de 2019)
- **Mise à jour :** Régulière
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Agrégats 2024 enregistrés dans data/afd-concours-2024.json.
- **Fiabilité :** partiel
- **Dernier montant :** 7 485 M (devise non précisée) (2024) ; nature : prêts et subventions ; mesure : engagements signés ; détail par pays : oui
- **Chiffres relevés :** Signatures 2024 : 7 485 M (prêts 6 113, subventions 1 372, dont 345 de fonds délégués). Devise non précisée par le jeu, vraisemblablement euros.
- **Limites :** Inclut des prêts non concessionnels (Brésil, Mexique, Afrique du Sud), hors APD, et de l'argent délégué par l'UE. Ne pas additionner à l'APD.
- **Alimente :** data/afd-concours-2024.json ; prêts contre subventions de l'AFD par pays.

### Document de politique transversale 2026 « Politique française en faveur du développement »

- **id :** `dpt-developpement-2026`
- **URL :** https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1090070/file/1-DPT2026_Developpement.pdf
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Le « jaune » de l'APD : tous les programmes qui y contribuent (P110, P209, P365, P384, P851, P853, écolage, réfugiés), prévisions d'APD, ventilation géographique.
- **API :** non.
- **Format :** PDF
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Un document par loi de finances
- **Mise à jour :** Annuelle, en octobre
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 2,4 Mo.
- **Fiabilité :** partiel
- **Chiffres relevés :** Non relu en détail : à extraire (tableaux par programme).
- **Alimente :** Docs aides-internationales.md ; contrôle des chiffres budgétaires.

### PAP 2026, compte de concours financiers « Prêts à des États étrangers » (P851, P853)

- **id :** `pap-2026-prets-etats`
- **URL :** https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1088092/file/PAP2026_CS_CCF_Prets_Etats_etrangers_ZE.pdf
- **Poste(s) :** Dette des pays partenaires (annulations, prêts d'État), Aide publique au développement
- **Périmètre :** Prêts du Trésor à des États étrangers (P851, liés aux exportations françaises), prêts à l'AFD (P853), prêts exceptionnels (Ukraine, Moldavie en 2022).
- **API :** non.
- **Format :** PDF
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Un PAP par an
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 512 Ko. Montants P851 relus dans le texte.
- **Fiabilité :** vérifié
- **Dernier montant :** 828,6 M€ (P851, CP) (2026) ; nature : prêts ; mesure : crédits votés ; détail par pays : non
- **Chiffres relevés :** P851, LFI 2026 : 600 M€ d'autorisations d'engagement, 828,6 M€ de crédits de paiement. P853 : 100 M€ de crédits de paiement (source Sénat, non relu dans ce PDF).
- **Alimente :** Graphique budget de l'État (hors budget général) ; docs aides-internationales.md.

### PAP 2026, programme 384 (Fonds de solidarité pour le développement)

- **id :** `pap-2026-p384-fsd`
- **URL :** https://www.budget.gouv.fr/documentation/file-download/28175
- **Poste(s) :** Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Le FSD, alimenté historiquement par la taxe sur les billets d'avion et la taxe sur les transactions financières, budgétisé dans le programme 384 depuis 2025 : Fonds vert, Fonds mondial, Gavi, Unitaid, IFFIm.
- **API :** non.
- **Format :** PDF
- **Licence :** Licence Ouverte
- **Historique :** Depuis 2025
- **Mise à jour :** Annuelle
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 200 mais page anti-robot de 212 octets (Incapsula) : PDF non récupéré par curl.
- **Fiabilité :** non vérifié
- **Dernier montant :** 738 M€ (2026) ; nature : contributions (dons) ; mesure : crédits votés ; détail par pays : non
- **Chiffres relevés :** 738 M€ en 2026 (MEAE 487 M€, Trésor 251 M€ dont Fonds vert 141,8 M€).
- **Limites :** Lien bloqué par l'anti-robot ; chiffres repris d'une recherche web et du rapport du Sénat.
- **Alimente :** Docs aides-internationales.md.

### Cour des comptes, note d'exécution budgétaire 2026 « Aide publique au développement »

- **id :** `ccomptes-neb-apd-2026`
- **URL :** https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Aide-publique-au-developpement.pdf
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Exécution réelle des programmes 110, 209 et 365 (et FSD) : écarts entre crédits votés et dépensés.
- **API :** non.
- **Format :** PDF
- **Licence :** Licence Ouverte
- **Historique :** Une note par exercice
- **Mise à jour :** Avril
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Échec curl : connexion coupée (même blocage TLS que les autres pages ccomptes.fr).
- **Fiabilité :** non vérifié
- **Limites :** Site injoignable par curl depuis la machine ; à ouvrir au navigateur.
- **Alimente :** Docs aides-internationales.md (exécution).

### Assemblée nationale, rapport spécial APD du PLF 2026 (commission des finances)

- **id :** `an-rapport-apd-plf2026`
- **URL :** https://www.assemblee-nationale.fr/dyn/17/rapports/cion_fin/l17b1996-tiii-a4_rapport-fond.pdf
- **Poste(s) :** Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Crédits des programmes 110, 209 et 365 ; Fonds d'urgence humanitaire et de stabilisation (FUHS) ; aide alimentaire programmée ; prêts AFD.
- **API :** non.
- **Format :** PDF
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Un rapport par PLF
- **Mise à jour :** Octobre-novembre
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 1 Mo. Tableau FUHS et aide alimentaire relus.
- **Fiabilité :** vérifié
- **Dernier montant :** 194 M€ (FUHS) (2026) ; nature : dons ; mesure : crédits votés ; détail par pays : non
- **Chiffres relevés :** FUHS : 194 M€ prévus en 2026 (tableau d'évolution) ; aide alimentaire programmée : 50 M€.
- **Alimente :** Bloc « humanitaire » de la vue internationale.

### SuiviPublic, mission « Aide publique au développement » 2026

- **id :** `suivipublic-apd-2026`
- **URL :** https://suivipublic.fr/budget/2026/missions/AD
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Lecture des crédits de la mission par programme, source secondaire.
- **API :** non.
- **Format :** HTML
- **Licence :** Non précisée
- **Historique :** 2026
- **Mise à jour :** Non précisée
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, page HTML de 109 Ko.
- **Fiabilité :** partiel
- **Limites :** Source secondaire non officielle : vérifier dans le PAP.
- **Alimente :** Contrôle croisé seulement.

### Assemblée nationale, question écrite 4277 : annulations de dette (Club de Paris, PPTE, C2D)

- **id :** `an-qe-4277-dette`
- **URL :** https://questions.assemblee-nationale.fr/q17/17-4277QE.htm
- **Poste(s) :** Dette des pays partenaires (annulations, prêts d'État)
- **Périmètre :** Bilan officiel des annulations de dette accordées par la France depuis 1989 et des contrats de désendettement et de développement (C2D).
- **API :** non.
- **Format :** HTML
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Réponse publiée le 17 juin 2025
- **Mise à jour :** Ponctuelle
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, page HTML de 96 Ko.
- **Fiabilité :** vérifié
- **Dernier montant :** 17,6 Md€ + 5,7 Md€ (cumul 1989-2024) ; nature : annulations ; mesure : cumul annulé ; détail par pays : partiel
- **Chiffres relevés :** Annulations multilatérales (Club de Paris, PPTE) depuis 1989 : 17,6 Md€, dont 589 M€ de 2017 à 2024. C2D et annulations bilatérales additionnelles : 5,7 Md€ (Côte d'Ivoire 2,8 Md€, Cameroun 945 M€, Congo 818 M€). Pas de nouveau C2D en 2025.
- **Alimente :** Bloc « dette » ; docs aides-internationales.md.

### Club de Paris, rapports annuels

- **id :** `club-de-paris`
- **URL :** https://clubdeparis.org/sites/clubdeparis/accueil/donnees-publications/rapports-annuels.html
- **Poste(s) :** Dette des pays partenaires (annulations, prêts d'État)
- **Périmètre :** Traitements de dette souveraine décidés par les créanciers publics, encours par pays débiteur (tous créanciers confondus).
- **API :** non.
- **Format :** PDF
- **Licence :** Non précisée
- **Historique :** Rapports annuels depuis les années 2000
- **Mise à jour :** Annuelle
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 (page des rapports). Rapport 2025 hébergé par le Trésor : 200, PDF de 6,4 Mo.
- **Fiabilité :** partiel
- **Limites :** Part française des créances non relue dans le rapport.
- **Alimente :** Docs aides-internationales.md.

### Assemblée nationale, question écrite 4014 : APD de la France à l'Algérie

- **id :** `an-qe-4014-algerie`
- **URL :** https://questions.assemblee-nationale.fr/q17/17-4014QE.htm
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Montant et composition de l'APD comptée pour l'Algérie : bourses et coûts imputés des étudiants algériens en France, projets.
- **API :** non.
- **Format :** HTML
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Réponse 2025
- **Mise à jour :** Ponctuelle
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, page HTML de 78 Ko.
- **Fiabilité :** partiel
- **Dernier montant :** 140 M€ (2024) ; nature : coûts imputés (dépensés en France) et dons ; mesure : versements ; détail par pays : oui
- **Chiffres relevés :** 2023 : 136 M€ d'APD, dont 128 M€ pour les étudiants algériens en France (16,1 M€ de bourses, 111,8 M€ de coûts imputés). 2024 : 140 M€, dont 132,5 M€ d'écolage ; projets en Algérie 5,3 M€.
- **Limites :** Chiffres 2024 repris de la synthèse de recherche, à relire dans la page.
- **Alimente :** Fiche Algérie de la vue internationale.

### Focus 2030, fiche 3 : l'APD ne finance ni l'Algérie ni la Chine

- **id :** `focus2030-algerie-chine`
- **URL :** https://focus2030.org/fiche-3-decryptage-dune-fake-news-non-laide-publique-au-developpement-de-la-france-ne-finance-pas-lalgerie-ni-la-chine/
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Décryptage associatif des chiffres Algérie et Chine, renvoie aux données OCDE.
- **API :** non.
- **Format :** HTML
- **Licence :** Non précisée
- **Historique :** Fiche récente
- **Mise à jour :** Ponctuelle
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** partiel
- **Limites :** Source associative secondaire.
- **Alimente :** Fiches Algérie et Chine.

### Ambassade de France en Algérie, page APD

- **id :** `ambassade-algerie-apd`
- **URL :** https://dz.diplomatie.gouv.fr/fr/laide-publique-au-developpement-francaise-en-algerie
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Présentation officielle de l'APD française en Algérie.
- **API :** non.
- **Format :** HTML
- **Licence :** Licence Ouverte
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, page de 31 Ko.
- **Fiabilité :** partiel
- **Limites :** Montants non relus dans la page.
- **Alimente :** Fiche Algérie.

### Chiffres publics, estimations de l'aide à l'Ukraine (CSV)

- **id :** `chiffrespublics-ukraine`
- **URL :** https://chiffrespublics.fr/donnees/debat-aide-a-l-ukraine.csv
- **Poste(s) :** Défense et Ukraine
- **Périmètre :** Tableau des estimations publiques de l'aide française à l'Ukraine, avec ce qui est compté ou non et le lien vers la source primaire (ministère des Armées, Institut de Kiel).
- **API :** oui. Fichier CSV direct, séparateur point-virgule.
- **Exemple d'appel :**

```bash
curl -sS "https://chiffrespublics.fr/donnees/debat-aide-a-l-ukraine.csv"
```

- **Format :** CSV
- **Licence :** Non précisée
- **Historique :** Depuis 2022
- **Mise à jour :** Ponctuelle
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200, CSV de 3,4 Ko relu.
- **Fiabilité :** vérifié
- **Dernier montant :** 6,5 Md€ (militaire) ; 7,91 Md€ (bilatéral Kiel) (cumul 2022-2025 / 2022-août 2026) ; nature : cessions, dons, prêts, garanties ; mesure : engagements et livraisons (méthodes différentes) ; détail par pays : oui
- **Chiffres relevés :** Militaire, ministère des Armées : 6,5 Md€ cumulés à fin 2025, dont jusqu'à 2,1 Md€ via la FEP. Kiel, fin août 2026 : 7,91 Md€ bilatéraux (militaire 6,2, humanitaire 0,9, financier 0,8) ; 27,16 Md€ en ajoutant 19,3 Md€ de part de l'aide UE attribuée à la France par l'institut.
- **Alimente :** Bloc Ukraine de la vue internationale.

### Assemblée nationale, avis Action extérieure de l'État, PLF 2026 (programme 105)

- **id :** `an-avis-action-exterieure`
- **URL :** https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b1990-ti_rapport-avis.pdf
- **Poste(s) :** Organisations internationales
- **Périmètre :** Contributions internationales obligatoires et volontaires : opérations de maintien de la paix de l'ONU, ONU et agences, OTAN (budget civil), OCDE, Facilité européenne pour la paix.
- **API :** non.
- **Format :** PDF
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Historique :** Un avis par PLF
- **Mise à jour :** Octobre
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 1,6 Mo. Montants relus dans le texte.
- **Fiabilité :** vérifié
- **Dernier montant :** 603 M€ (+104 M€ FEP) (2026) ; nature : contributions obligatoires ; mesure : crédits votés ; détail par pays : non
- **Chiffres relevés :** 2026, action 4 du programme 105 : 205,4 M€ pour les opérations de maintien de la paix (quote-part 4,6 %, 6e contributeur) et 398 M€ de contributions (ONU et agences 277 M€, OTAN 51 M€, OCDE 24 M€). Facilité européenne pour la paix : 104 M€.
- **Alimente :** Bloc « organisations internationales ».

### PAP 2026, mission « Action extérieure de l'État »

- **id :** `pap-2026-action-exterieure`
- **URL :** https://www.assemblee-nationale.fr/dyn/dyn/contenu/visualisation/1087939/file/PAP2026_BG_Action_exterieure_Etat_AA.pdf
- **Poste(s) :** Organisations internationales
- **Périmètre :** Détail des contributions internationales par organisation (justification au premier euro du programme 105).
- **API :** non.
- **Format :** PDF
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 2,1 Mo.
- **Fiabilité :** partiel
- **Chiffres relevés :** Non relu en détail.
- **Alimente :** À extraire : tableau des contributions par organisation.

### Gavi, profil donateur France

- **id :** `gavi-france`
- **URL :** https://www.gavi.org/investing-gavi/funding/donor-profiles/france
- **Poste(s) :** Organisations internationales, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Engagements de la France envers l'Alliance du vaccin.
- **API :** non.
- **Format :** HTML
- **Licence :** Non précisée
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, page de 194 Ko.
- **Fiabilité :** partiel
- **Dernier montant :** 500 M€ (2026-2030) ; nature : contribution (don) ; mesure : engagement pluriannuel ; détail par pays : non
- **Chiffres relevés :** Engagement de 500 M€ pour 2026-2030 (repris de la recherche).
- **Limites :** Montant non relu dans la page.
- **Alimente :** Bloc santé mondiale.

### Assemblée nationale, question écrite 15647 : Fonds mondial

- **id :** `an-qe-15647-fonds-mondial`
- **URL :** https://questions.assemblee-nationale.fr/q17/17-15647QE.htm
- **Poste(s) :** Organisations internationales, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Contribution française au Fonds mondial de lutte contre le sida, la tuberculose et le paludisme.
- **API :** non.
- **Format :** HTML
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** partiel
- **Dernier montant :** 660 M€ (2026-2028) ; nature : contribution (don) ; mesure : engagement pluriannuel ; détail par pays : non
- **Chiffres relevés :** 660 M€ pour 2026-2028 (repris de la recherche).
- **Limites :** Montant non relu dans la page.
- **Alimente :** Bloc santé mondiale.

### Partenariat mondial pour l'éducation, promesses de dons

- **id :** `gpe-pledges`
- **URL :** https://www.globalpartnership.org/fr/funding/replenishment/financing-gpe-2030/pledges
- **Poste(s) :** Organisations internationales
- **Périmètre :** Promesses des donateurs au GPE pour 2026-2030.
- **API :** non.
- **Format :** HTML
- **Licence :** Non précisée
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 403 (blocage du site).
- **Fiabilité :** non vérifié
- **Dernier montant :** 126,6 M€ (2026-2030) ; nature : contribution (don) ; mesure : engagement pluriannuel ; détail par pays : non
- **Chiffres relevés :** France : 126,6 M€ pour 2026-2030.
- **Limites :** Page refusée à curl ; montant repris d'une recherche web.
- **Alimente :** Bloc organisations internationales.

### Assemblée nationale, avis APD du PLF 2026 (tome III, open data HTML)

- **id :** `an-avis-apd-tome3`
- **URL :** https://www.assemblee-nationale.fr/dyn/opendata/AVISANR5L17B1990-tIII.html
- **Poste(s) :** Aide publique au développement, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Avis de la commission des affaires étrangères : FSD, Fonds vert pour le climat, contributions multilatérales.
- **API :** non.
- **Format :** HTML
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, 983 Ko.
- **Fiabilité :** partiel
- **Dernier montant :** 135,1 M€ (2026) ; nature : contribution (don) ; mesure : crédits votés ; détail par pays : non
- **Chiffres relevés :** Fonds vert pour le climat : 135,1 M€ en 2026 (repris de la recherche).
- **Limites :** Montant non relu dans la page.
- **Alimente :** Bloc climat.

### Ministère de la Transition écologique, finance climat internationale 2024

- **id :** `ecologie-finance-climat-2024`
- **URL :** https://www.ecologie.gouv.fr/presse/france-poursuit-son-engagement-financier-faveur-laction-climatique-mondiale-2024
- **Poste(s) :** Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Financements climat de la France vers les pays en développement (prêts et dons, AFD, Proparco, multilatéral).
- **API :** non.
- **Format :** HTML
- **Licence :** Licence Ouverte
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Échec curl (connexion sans réponse).
- **Fiabilité :** non vérifié
- **Dernier montant :** 7,2 Md€ (2024) ; nature : prêts et dons (majoritairement prêts AFD) ; mesure : engagements (méthode française) ; détail par pays : non
- **Chiffres relevés :** 7,2 Md€ en 2024, dont 3 Md€ pour l'adaptation ; objectif 6 Md€ par an (2021-2025).
- **Limites :** Site injoignable par curl ; chiffre repris d'une recherche web.
- **Alimente :** Bloc climat.

### Direction générale du Trésor, coopération monétaire de la zone franc

- **id :** `tresor-zone-franc`
- **URL :** https://www.tresor.economie.gouv.fr/tresor-international/la-zone-franc/les-principes-et-modalites-de-fonctionnement-de-la-cooperation-monetaire
- **Poste(s) :** Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Garantie de convertibilité de l'État aux banques centrales BCEAO (Afrique de l'Ouest), BEAC (Afrique centrale) et BCC (Comores) ; comptes d'opérations.
- **API :** non.
- **Format :** HTML
- **Licence :** Licence Ouverte
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, 32 Ko.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Garantie illimitée de convertibilité ; plus de compte d'opérations pour la BCEAO depuis janvier 2020. Aucun appel en garantie chiffré trouvé.
- **Alimente :** Bloc zone franc.

### Cour des comptes, document 69581 (garanties zone franc)

- **id :** `ccomptes-zone-franc`
- **URL :** https://www.ccomptes.fr/fr/documents/69581
- **Poste(s) :** Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Coût budgétaire de la garantie de change accordée à la BEAC.
- **API :** non.
- **Format :** PDF
- **Licence :** Licence Ouverte
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** Échec curl (même blocage que ccomptes.fr).
- **Fiabilité :** non vérifié
- **Dernier montant :** 72,3 M€ (2022) ; nature : garantie appelée (indemnisation de change) ; mesure : dépense constatée ; détail par pays : non
- **Chiffres relevés :** Garantie de change BEAC : 72,3 M€ en 2022.
- **Limites :** Site injoignable par curl ; chiffre repris d'une recherche web.
- **Alimente :** Bloc zone franc.

### Banque de France, rapport annuel de la zone franc

- **id :** `bdf-zone-franc`
- **URL :** https://www.banque-france.fr/fr/publications-et-statistiques/publications/la-zone-franc
- **Poste(s) :** Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Situation monétaire des zones UEMOA, CEMAC et Comores, réserves et comptes.
- **API :** non.
- **Format :** PDF
- **Licence :** Licence Ouverte
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200, 366 Ko.
- **Fiabilité :** partiel
- **Limites :** Pas de montant de transfert extrait.
- **Alimente :** Bloc zone franc.

### Assemblée nationale, question écrite 16-1120 : aide aux Comores

- **id :** `an-qe-comores`
- **URL :** https://questions.assemblee-nationale.fr/q16/16-1120QE.htm
- **Poste(s) :** Aide publique au développement
- **Périmètre :** Plan de développement France-Comores, lien avec Mayotte et la migration.
- **API :** non.
- **Format :** HTML
- **Licence :** Documents parlementaires publics (réutilisation libre avec mention de la source)
- **Facilité :** 3/5
- **Test du 2 décembre 2026 :** 200.
- **Fiabilité :** partiel
- **Dernier montant :** 150 M€ (2019-2022) ; nature : dons ; mesure : engagement pluriannuel ; détail par pays : oui
- **Chiffres relevés :** Plan de développement France-Comores : 150 M€ sur 2019-2022 (repris de la recherche).
- **Limites :** Montant non relu dans la page.
- **Alimente :** Fiche Comores.

### Parlement européen (EPRS), protocole d'accord UE-Tunisie

- **id :** `eprs-ue-tunisie`
- **URL :** https://www.europarl.europa.eu/thinktank/fr/document/EPRS_ATA(2023)751467
- **Poste(s) :** Budget de l'Union européenne, Autres flux internationaux (humanitaire, climat, zone franc)
- **Périmètre :** Accord migratoire UE-Tunisie de 2023 : argent européen, pas français (la France y contribue via le budget de l'UE).
- **API :** non.
- **Format :** PDF
- **Licence :** Réutilisation autorisée avec mention
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 403 (blocage du site).
- **Fiabilité :** non vérifié
- **Dernier montant :** 105 M€ (2023) ; nature : dons UE ; mesure : engagement ; détail par pays : oui
- **Chiffres relevés :** 105 M€ pour la migration (argent de l'UE).
- **Limites :** Page refusée à curl ; chiffre repris d'une recherche web.
- **Alimente :** Bloc UE.

### Conseil de l'UE, Facilité européenne pour la paix

- **id :** `consilium-fep`
- **URL :** https://www.consilium.europa.eu/fr/policies/european-peace-facility/
- **Poste(s) :** Défense et Ukraine, Budget de l'Union européenne
- **Périmètre :** Fonds hors budget de l'UE, financé par les États selon leur RNB, qui rembourse notamment des armes livrées à l'Ukraine.
- **API :** non.
- **Format :** HTML
- **Licence :** Réutilisation autorisée avec mention
- **Facilité :** 1/5
- **Test du 2 décembre 2026 :** 403 (blocage du site).
- **Fiabilité :** non vérifié
- **Limites :** Page refusée à curl.
- **Alimente :** Blocs Ukraine et UE.

### Organisation internationale de la Francophonie, ouverture de crédits 2026

- **id :** `oif-budget-2026`
- **URL :** https://www.francophonie.org/sites/default/files/2025-12/CMF46_resolution_ouverture_credits_2026.pdf
- **Poste(s) :** Organisations internationales
- **Périmètre :** Contributions statutaires des États membres à l'OIF.
- **API :** non.
- **Format :** PDF
- **Licence :** Non précisée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 188 Ko, ligne France relue.
- **Fiabilité :** vérifié
- **Dernier montant :** 15,6 M€ (2026) ; nature : contribution obligatoire ; mesure : contribution appelée ; détail par pays : non
- **Chiffres relevés :** Contribution statutaire de la France : 15 594 287 € (montant 2026).
- **Alimente :** Bloc organisations internationales.

### CNES, rapport annuel 2025 (contribution à l'ESA)

- **id :** `cnes-rapport-2025`
- **URL :** https://cnes.fr/sites/default/files/2026-10/rapport-annuel-cnes-2025.pdf
- **Poste(s) :** Organisations internationales
- **Périmètre :** Souscriptions françaises à l'Agence spatiale européenne (organisation internationale, retours industriels en France).
- **API :** non.
- **Format :** PDF
- **Licence :** Non précisée
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200, PDF de 16 Mo.
- **Fiabilité :** partiel
- **Dernier montant :** 3,7 Md€ (2026-2028) ; nature : contribution (avec retour industriel) ; mesure : engagement pluriannuel ; détail par pays : non
- **Chiffres relevés :** Souscription de 3,7 Md€ à l'ESA pour 2026-2028 (repris de la recherche).
- **Limites :** Montant non relu dans le PDF. L'ESA n'est pas de l'aide : la plupart de l'argent revient en contrats en France.
- **Alimente :** Bloc organisations internationales.

### OFGL, comptes consolidés des communes

- **id :** `ofgl-communes`
- **URL :** https://data.ofgl.fr/explore/dataset/ofgl-base-communes-consolidee/
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Agrégats financiers 2018-2025 pour ~35 000 communes (personnel, fonctionnement, achats, dette…).
- **API :** oui. Opendatasoft v2.1 sans clé.
- **Exemple d'appel :**

```bash
curl -sSG "https://data.ofgl.fr/api/explore/v2.1/catalog/datasets/ofgl-base-communes-consolidee/records" --data-urlencode "where=year(exer)=2024 and agregat='Frais de personnel'" --data-urlencode "select=sum(montant) as tot"
```

- **Format :** JSON
- **Licence :** Licence Ouverte 2.0
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Totaux 2024 : fonctionnement 85,01 Md€ ; personnel 45,33 Md€.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Personnel communes 2024 : 45,33 Md€. Paris 1 340 €/hab.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### DGFiP, comptes individuels des communes 2025

- **id :** `cic-2025`
- **URL :** https://data.economie.gouv.fr/explore/dataset/comptes-individuels-des-communes-fichier-global-2025/
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** 34 860 communes ; champs perso/achat/charge (K€) et €/hab.
- **API :** oui. Opendatasoft data.economie.gouv.fr
- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Paris perso 2 844 M€ ; fperso 1 336 €/hab.
- **Fiabilité :** vérifié
- **Chiffres relevés :** CIC 2025 Paris personnel ≈ 2,84 Md€.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### DECP fichiers consolidés (DINUM)

- **id :** `decp-consolide`
- **URL :** https://www.data.gouv.fr/datasets/donnees-essentielles-de-la-commande-publique-fichiers-consolides
- **Poste(s) :** Achats publics
- **Périmètre :** Marchés et concessions : acheteur, titulaires SIRET, montant, procédure, offres reçues, CPV. Pas de prix unitaire.
- **API :** non. Téléchargement JSON mensuel/annuel ; stats Colmo en complément.
- **Format :** JSON
- **Licence :** Licence Ouverte
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200. Échantillon decp-2026-12.json : 28 253 marchés ; 20,5 % offre unique ; 7,8 % sans publicité.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 1,90 M marchés dans la base Colmo (1er déc. 2026).
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### HATVP, liste des déclarations

- **id :** `hatvp-liste`
- **URL :** https://www.hatvp.fr/livraison/opendata/liste.csv
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Déclarations d'intérêts et de patrimoine des responsables publics (liste, pas les salaires).
- **API :** non. CSV plat ; XML consolidé disponible à part.
- **Format :** CSV
- **Licence :** Licence Ouverte
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. 13 924 lignes au 3 déc. 2026.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 13 924 déclarations listées.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### Valeur du point d'indice de la fonction publique

- **id :** `point-indice`
- **URL :** https://www.data.gouv.fr/datasets/valeur-du-point-dindice-majore-de-la-fonction-publique
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Historique de la valeur de 100 points d'indice majoré.
- **API :** non.
- **Format :** CSV
- **Licence :** Licence Ouverte
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. Point mensuel 4,922783 € depuis 2023-07-01.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 4,922783 € / point depuis le 1er juillet 2023.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### Ville de Paris, subventions aux associations

- **id :** `paris-subventions`
- **URL :** https://opendata.paris.fr/explore/dataset/subventions-associations-votees-/
- **Poste(s) :** Subventions aux associations, Collectivités et opérateurs
- **Périmètre :** Dossiers de subventions votées : bénéficiaire, SIRET, montant, objet.
- **API :** oui. Opendatasoft Paris
- **Format :** CSV, JSON
- **Licence :** Licence Ouverte
- **Facilité :** 5/5
- **Test du 2 décembre 2026 :** 200. 2024 : 6 903 dossiers, 297,1 M€ votés.
- **Fiabilité :** vérifié
- **Chiffres relevés :** 297,1 M€ votés en 2024.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### Publications art. 37 (10 plus hautes rémunérations)

- **id :** `art37-remunerations`
- **URL :** https://www.collectivites-locales.gouv.fr/connaitre-les-acteurs-et-les-institutions/fonction-publique-territoriale/statistiques-et-bilans-sociaux/effectifs-et-remunerations
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Obligation de publication sur le site de chaque collectivité > 80 000 hab. ; pas de fichier national unique.
- **API :** non.
- **Format :** HTML / PDF / CSV locaux
- **Licence :** variable
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200 sur Rouen et MESR open data. DGCL liste des liens.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Rouen 2025 : somme des 10 = 869 597 € ; MESR 2025 : 1,97 M€.
- **Limites :** Couverture nationale incomplète : publication dispersée.
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### Barème des indemnités des élus locaux

- **id :** `indemnites-elus`
- **URL :** https://politiques-sociales.caissedesdepots.fr/sites/default/files/Grille%20des%20Indemnit%C3%A9s%202024%20et%202025.pdf
- **Poste(s) :** Collectivités et opérateurs
- **Périmètre :** Plafonds maximaux maires/adjoints par strate de population (CGCT).
- **API :** non.
- **Format :** PDF
- **Licence :** document public
- **Facilité :** 2/5
- **Test du 2 décembre 2026 :** 200. PDF relu : maire >100k hab. 5 960,25 €/mois max.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Maire > 100 000 hab. : plafond 5 960 €/mois (2024).
- **Alimente :** index.html onglets Communes/Marchés/Salaires

### API Recherche d'entreprises (SIRENE)

- **id :** `recherche-entreprises`
- **URL :** https://recherche-entreprises.api.gouv.fr/docs/
- **Poste(s) :** Achats publics
- **Périmètre :** Raison sociale, tranche d'effectifs, nature juridique à partir d'un SIREN/SIRET.
- **API :** oui. Rate limit (429 si trop rapide).
- **Format :** JSON
- **Licence :** Licence Ouverte
- **Facilité :** 4/5
- **Test du 2 décembre 2026 :** 200 puis 429 sous charge. 8/12 titulaires DECP résolus à 1 req/s.
- **Fiabilité :** vérifié
- **Chiffres relevés :** Enrichit les SIRET DECP ; RBE non inclus.
- **Alimente :** index.html onglets Communes/Marchés/Salaires


## Journal — Pass 4 (3 décembre 2026, America/Bogota / Europe/Paris)

### Deep-dive Loire-Atlantique (44)
- **OFGL 2024** : 207 communes — personnel 0,969 Md€, fonctionnement 1,694 Md€, achats 0,435 Md€ ; p50 personnel 431 €/hab, p90 801 €/hab. Top : Nantes 234,8 M€ (716 €/hab), Saint-Nazaire 68 M€ (921), Saint-Herblain 51,8 M€ (1031).
- Fichiers : `data/departements/44/ofgl_2024.json|.csv`, `cic_2025.json`, `summary.json`.
- **DECP mensuel** filtré 44 : seulement **75** marchés → trop mince. Single-bid ~15 %.
- **Nantes Métropole open data** : 1690 marchés 2022-2025 ; procédures (MAPA 731, AO ouvert 406…) ; formes de prix (forfaitaire 578, unitaire 191…). BP art. **21841** mobilier scolaire = **898 000 €** (agrégat, pas €/unité).
- Connector `loire_atlantique` : live check OK (207).

### Prix unitaires / mandats
- Sondes data.gouv + portails Nantes/Bordeaux/Strasbourg/Rennes/Paris/Toulouse : **aucun** journal des mandats ni factures ligne à ligne en open data.
- Doctrine CADA documentée dans `docs/cada-chorus-et-prix-unitaires.md` : 201803461 (Chorus dump KO), 20221455 / 20231923 / 202400320 / 20237174 (unitaires occultés), 20226583 (mandats communaux communicables pièce à pièce).
- Templates de demande CRPA / L2121-26 inclus.

### Connectors
| id | statut 3 déc. 2026 |
|---|---|
| ofgl, cic, decp, hatvp, sirene, point_indice, paris_subventions, ccomptes, loire_atlantique | OK |
| ugap | **KO** TLS EOF ; 0 jeu UGAP sur data.gouv |
| oecp | **KO** HTTP 403 ; 0 jeu OECP sur data.gouv |

### UI
- Nouvel onglet **Loire-Atlantique** dans `index.html` (données embarquées depuis `vue-ensemble.json`).

### Challenge
- Digues append-only dans `docs/challenge-voix-haute.md` (Pass 4).



### Sources ajoutées Pass 4

Total sources.json : **102** (+5). Ids : ofgl-communes-44, nantes-marches-2022-2025, cada-201803461-chorus, cada-20221455-prix-unitaires, cada-20226583-mandats.

### Complément Pass 4 (suite)
- Concentration Nantes : top5 hors géants ≥50 M€ = **17,2 %** ; HHI 0,013 ; géants = DSP/accords (CLEA 200 M€, etc.).
- Connector **megalis** OK ; DECP 2024 Mégalis 8726 marchés, **single-bid 17 %** ; 31 lignes dept 44 seulement.
- sources.json : **104** entrées.
- Screenshots : `screenshots/dept44.png` etc.


## Journal — Pass 5 (3 décembre 2026)

### Art. 37
- Inventaire data.gouv : 11 jeux (9 OK, 2×403 HDF/Anglet). Normalisé : `data/salaires/art37_latest.json` (**25 employeurs**).
- Top : MEF ~2,52 M€ (somme 10), Paris 1,83 M€, Hérault 1,16 M€, Pays de la Loire 1,12 M€, Rouen 0,87 M€.

### Creuse (23)
- OFGL 2024 : **255 communes**, personnel **0,057 Md€**, p50 **365 €/hab** (vs 44 : 0,969 Md€ / 431 €/hab).
- 0 marché open data local.

### CRC
- 4 rapports PDF analysés (Roanne, CHU Rouen, Saint-Denis Réunion, Saint-Martin-d'Uriage) → `data/crc/rapports_achats.json`.
- CHU Rouen : UGAP **41,9 M€** (2018-2022). Saint-Denis : **11,7 %** d'échantillon hors référencement. Roanne : tenue unique **41 593 €** ; conflit d'intérêts AC Environnement documenté.

### UGAP/OECP mirrors
- Wayback UGAP HTML OK ; OECP KO ; toujours pas de catalogue prix open data.

### UI
- Onglets **Creuse**, **CRC / Achats** ; table art.37 dans Salaires.


## Journal — Pass 6 (3 décembre 2026, fin fenêtre ~2h)

### Santé / Sécurité sociale
- DREES comptes protection sociale 2024 : prestations **933 Md€** ; Santé 339 ; Vieillesse 427 ; RGSS 583.
- ONDAM 2026 rectifié **273,3 Md€** (sous-objectifs ville 117,4 / hôpital 112,6).
- Connectors : `protection_sociale`, meta Open Damir.

### Dépenses fiscales
- **PLF 2026 Budget vert** : **88,2 Md€** (remplace le trou arrêté à PLF 2023).
- Connector `depenses_fiscales`.

### Opérateurs
- Liste jaune PLF 2026 : **431** ; PAP 2027 subventions CSV ; top Universités / ASP / CNRS / France Travail.
- Connector `operateurs`.

### Simulateur
- Stub inline index.html (IR barème simplifié + CSG 9,7% + TVA proxy 10% net → répartition postes).

### Art.37
- + Grenoble-Alpes Métropole → **26** employeurs.



## Ajout clôture 2h (3 déc. 2026)

- **ATIH GHS** : archives `2025 - ghs_web_20250301_1.zip` / `2026 - ghs_web_20260101.zip` téléchargées depuis les pages campagne ATIH (pas logiciels.atih 403). Extract local `data/sante/ghs/`. Médiane GHS-PRI public 2026 ≈ **3 110 €** (n=3708).
- **Storytelling** : Nantes vs Noth (Creuse) OFGL 2024 — onglet HTML `Nantes vs Noth`.
- Feuille de route restante : `docs/feuille-de-route-restante.md`.
- Connecteurs KO inchangés : ugap (TLS), oecp (403).


## App React aides (3 déc. 2026)

- Stack : **Vite + React + TypeScript + Recharts** sous `app/`.
- Données : `data/aide-app.json` / `app/public/aide-app.json` — **142** pays receveurs DAC2A + packs Maghreb/Afrique + notes Ukraine hors APD + Israel/Palestine.
- **Israël** : absent de DAC2A France (SDMX `FRA.ISR` → 404 NoRecordsFound). **Territoires palestiniens (PSE)** : présents ; humanitaire en hausse 2023–2024.
- Lancer : `cd app && npm install && npm run dev` (http://localhost:5173). Build : `npm run build`.
- Modes UI : **Simple** (graphiques + drill-down) | **Détaillé** (tables + fiabilité + pointeurs connecteurs).

## Boucle 3 (3 déc. 2026, 09:23–11:15 Bogotá) — sources ajoutées

Connecteurs : `python3 -m connectors check` (tests en direct), `--since AAAA|AAAA-MM-JJ|auto` partout, cache + retries dans `connectors/base.py`.

| Source | Connecteur | Fiabilité | Chiffre clé |
|---|---|---|---|
| [Commune de Saint-Carreuc — délibération DCM2026/063 (devis école, chaises maternelles)](https://data.megalis.bretagne.bzh/OpenData/212202816/Deliberation/2026/1195740/0a4867cf7dfb7f72e10ee4ce2f0c5caaf44cecf72f18854c21453374cf00fa7c.pdf) | data/prix_unitaires/comparatif_mobilier.json | vérifié (recopié du PDF) | Chaise maternelle 57,45–60,83 € HT (2026). |
| [Commune de Luitré-Dompierre — délibération 2026/071 (12 tables + 30 chaises, 4 devis)](https://data.megalis.bretagne.bzh/OpenData/200084002/Deliberation/2026/1162879/03e9eb5a31017a58e89352af6c4b68de3314c18717f759fb78a853a4faadc8a8.pdf) | data/prix_unitaires/comparatif_mobilier.json | vérifié (recopié du PDF) | Panier 12 tables + 30 chaises : 5 251,80 € HT (retenu) à 8 274,30 € HT. |
| [Ville de Vélizy-Villacoublay — délibérations avec BPU révisé (mobilier, marché 2020-38)](https://www.velizy-villacoublay.fr/uploads/media/default/0001/17/f271b6b2ef105306c70b7f4f61c34fafd61ecff4.pdf) | data/prix_unitaires/bpu_mobilier_velizy.json | vérifié (lu dans le PDF) | Chaise 24,50 → 30,16 → 31,52 € HT (+28,7 %) ; chaise de restauration 41,53 → 47,73 €. |
| [BOAMP — avis de résultat MAPA et FNS (API ODS, /exports)](https://boamp-datadila.opendatasoft.com/explore/dataset/boamp/) | data/marches/boamp_offres_2025.json | vérifié | Avis de résultat sous les seuils européens (2025 : 9 391). Nombre d'offres : MAPA (champ structuré) et FNS (texte libre, 33 % des avis). Connecteur `boamp_offres`. |
| [TED — API de recherche v3 (avis d'attribution eForms)](https://api.ted.europa.eu/v3/notices/search) | data/marches/ted_offres_fra_2025.json | vérifié | GIP Resah : 32,6 % d'offre unique (46 avis TED) contre 72,4 % dans DECP. |
| [SIRENE — StockUniteLegale (Parquet, data.gouv.fr)](https://www.data.gouv.fr/datasets/base-sirene-des-entreprises-et-de-leurs-etablissements-siren-siret/) | data/marches/noms_siren_bulk.json | vérifié | Fichier stock mensuel (722 Mo) lu en local avec DuckDB : noms des acheteurs sans appel API. Connecteur `sirene_bulk`. |
| [OECP — Chiffres du recensement 2022 (PDF, via Internet Archive)](https://web.archive.org/web/2024/https://www.economie.gouv.fr/files/files/directions_services/daj/marches_publics/oecp/recensement/Chiffres-recensement2022.pdf) | data/marches/oecp_recensement_2019_2022.json | vérifié (copie d'archive) | 160,3 Md€ de contrats initiaux, 235 629 contrats, PME 60,8 % en nombre / 29,5 % en valeur. La page d'origine est derrière un défi anti-bot (non contourné) ; le PDF 2023 n'est pas archivé. |
| [DECP — indicateur robuste d'offre unique (calcul local)](https://data.economie.gouv.fr/explore/dataset/decp-2022-marches-valides/) | data/marches/decp_offre_unique_robuste_2025.json | vérifié | Marchés ≥ 40 000 €, hors sans-concurrence, hors « subséquent » (166 571 marchés 2025). Connecteur `decp_offre_unique_robuste`. |
| [DECP consolidées (schéma 2022) via data.economie.gouv.fr — agrégations serveur](https://data.economie.gouv.fr/explore/dataset/decp-2022-marches-valides/) | data/marches/decp_*_2025.* | vérifié | Offre unique 2025 : Réseau des acheteurs hospitaliers 72,4 % (2 266 marchés), Marseille 70,3 % (2 163), Paris 26,9 % (2 353). 46,4 % des marchés à prix « Unitaire » (prix non publiés). |
| [DECP v3 (arrêté 2019) — marchés valides, data.economie.gouv.fr](https://data.economie.gouv.fr/explore/dataset/decp-v3-marches-valides/) | data/marches/ugap_* | vérifié | UGAP, DECP 2024 : 476 marchés, 24,45 Md€ déclarés (plafonds d'accords-cadres). |
| [Marchés publics conclus recensés sur la plateforme des achats de l'État (PLACE)](https://data.economie.gouv.fr/explore/dataset/marches-publics-conclus-recenses-sur-la-plateforme-des-achats-de-letat-/) | data/marches/place_etat_* | vérifié | Part PME 26,8 % (2013), 26,9 % (2014) ; champ vide ensuite. |
| [OECP / DAJ — observatoire économique de la commande publique (page)](https://www.economie.gouv.fr/daj/observatoire-economique-commande-publique) | — | non vérifié | Rapports PDF de recensement. HTTP 403 depuis la box. |
| [UGAP — site et catalogue](https://www.ugap.fr/) | — | non vérifié | Catalogue, prix : non ouverts (CADA : secret des affaires). TLS EOF depuis la box. |
| [OFGL — frais de personnel de toutes les communes (export complet)](https://data.ofgl.fr/explore/dataset/ofgl-base-communes-consolidee/) | data/communes/frais_personnel_* | vérifié | Masse salariale communale 2024 : 45,33 Md€ ; Nantes 715,6 €/hab ; Creuse médiane 365 €/hab. |
| [OCDE DAC2A — APD France par receveur, 2015–2024, toutes mesures](https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC2A,1.7/FRA..206.USD.V) | data/international/apd_* | vérifié | Commission européenne 1 279 → 3 535 M USD (2015→2024) ; UNRWA 36 M USD (2024) ; FED 287 M USD (2024). |
| [Base de données publique des médicaments — prix des présentations remboursables](https://base-donnees-publique.medicaments.gouv.fr/telechargement) | data/sante/medicaments_prix* | vérifié | Prix le plus élevé : Amvuttra 25 mg, 66 596,25 €. |
| [Sénat — note de présentation PLF 2026, mission Action extérieure de l'État](https://www.senat.fr/fileadmin/cru-1762483659/Commissions/Finances/2025-2026/PLF_2026/NP/AEE_NP_PLF_2026.pdf) | data/international/fep_ukraine.json | vérifié | FEP (MEAE, non létal) 104,1 M€ en 2026 ; volet létal porté par le ministère des Armées (non chiffré). |
| [Assemblée nationale — avis affaires étrangères PLF 2026 (l17b1990)](https://www.assemblee-nationale.fr/dyn/17/rapports/cion_afetr/l17b1990-ti_rapport-avis.pdf) | data/international/fep_ukraine.json | vérifié | FEP MEAE : −40 M€ entre LFI 2024 et 2025. |
| [Flux France↔UE 2024 (La Note, citant jaune PLF 2026 et fichier Commission)](https://lanote.net/articles/france-budget-ue) | data/international/ue_flux_france.json | partiel | France 2024 : PSR-UE 22,3 Md€ ; solde net comptable −7,9 Md€. |
| [Jaune budgétaire « Relations financières avec l'Union européenne » — PLF 2027](https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1129751/file/13-Jaune%202027%20-%20Relations%20financi%C3%A8res%20avec%20l%27Union%20europ%C3%A9enne.pdf) | data/international/ue_flux_france.json | vérifié | PSR-UE : 22,28 Md€ (2024), 22,96 (2025), 28,44 (LFI 2026), 30,91 (PLF 2027) ; solde net 2025 −9,5 Md€ (comptable), −6,4 (Commission). |
| [Sénat — rapport n° 736 (2025-2026) sur l'approbation des comptes 2025](https://www.senat.fr/rap/l25-736-233/l25-736-2331.pdf) | data/international/ukraine_via_ue.json | vérifié | Facilité Ukraine : 2,9 Md€ pour la France sur 2024-2027 (1,1 Md€ déjà constatés fin 2025) ; AMF+ intérêts 93,1 M€ (2025). |
| [Sénat — rapport d'information n° 12 (2025-2026), engagements extrabudgétaires de l'UE](https://www.senat.fr/rap/r25-012/r25-0121.pdf) | data/international/ukraine_via_ue.json | vérifié | Exposition maximale France aux prêts UE 8,7 Md€ (clé 17 %) ; garantie AMF exceptionnelle 638,7 M€ effectifs (plafond légal 1 006 M€). |
| [Cour des comptes — NEB 2025 : prélèvement sur recettes au profit de l'UE](https://www.ccomptes.fr/sites/default/files/2026-04/NEB-2026-Prelevement-sur-recettes-en-faveur-Union-europeenne.pdf) | — | partiel | PSR-UE 2025 : 22,96 Md€ (recoupé : 22 962 M€ dans le Jaune). |
| [Cour des comptes européenne — rapport spécial 28/2023, marchés publics dans l'UE](https://www.eca.europa.eu/ECAPublications/SR-2023-28/SR-2023-28_FR.pdf) | docs/offre-unique-pourquoi.md | partiel | UE : 41,8 % de procédures à soumissionnaire unique en 2021. |
| [DECP 2025 — offre unique par procédure, CPV et plateforme (calcul local)](https://data.economie.gouv.fr/explore/dataset/decp-2022-marches-valides/) | data/marches/decp_pourquoi_unique_2025.json | vérifié | Seuls 5 des 40 acheteurs à fort taux sont expliqués par la procédure sans concurrence. |
| [APD France 2015–2024 — séries Maghreb et Afrique (calcul local sur DAC2A)](https://sdmx.oecd.org/public/rest/data/OECD.DCD.FSD,DSD_DAC2@DF_DAC2A,1.7/FRA..206.USD.V) | data/international/apd_series_maghreb_afrique.json | vérifié | Maghreb (5 pays) cumul net 2015–2024 : 4,6 Md USD ; Afrique (agrégat OCDE) : 31,6 Md USD, pic 2020 (4,27 Md). |

Replis sans contournement : `ugap` (site TLS EOF) → DECP UGAP-acheteur ; `oecp` (403) → PLACE État. Voir `docs/challenge-voix-haute.md`.
