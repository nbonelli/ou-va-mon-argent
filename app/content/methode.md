# Méthode : d’où viennent les chiffres

> Chaque chiffre du site vient d’un fichier public, avec sa source, sa date et sa fiabilité. Aucun chiffre n’est saisi à la main. Cette page explique comment chaque rubrique est calculée, et ce qu’elle ne dit pas.

Le code et les scripts sont publics : [dépôt GitHub](https://github.com/BonelliNathan/ou-va-mon-argent). Les fichiers sont téléchargeables sur la page [Données](/donnees/).

L’écran montre le dernier instantané fusionné dans le dépôt, pas un chiffre calculé dans le navigateur au moment de la visite.

## Aide à l’étranger (aide publique au développement)

Le ticket suit une question : **qu’est-ce que les Français paient, directement ou indirectement ?** Un montant qui vient d’autres pays n’est pas compté. Il a quatre blocs, qui ne se mélangent pas.

- **Source** : OCDE, base du Comité d’aide au développement, interrogée sans clé par l’API SDMX : DAC1 (flux par canal : bilatéral, organisations, Union européenne, dépenses en France), DAC2A (versements par pays receveur : dons, prêts, remboursements) et DAC3A (engagements).
- **Mesure principale** : les **versements nets** d’aide publique au développement (APD) de la France en 2024 : versements bruts moins remboursements de prêts. Un net peut donc être négatif pour un pays qui rembourse plus qu'il ne reçoit : ce n'est pas une aide négative. Par pays, le site affiche le **versé** (dons et prêts décaissés, jamais négatif), classe et additionne les pays sur ce versé, et montre à part les **remboursements de prêts reçus** (versé brut − net, DAC2A) et le solde net. Exemple, Philippines 2024 : 6,6 M$ de dons, 33,5 M$ remboursés, solde −26,9 M$. Total : 15 074 M$.
- **Unité** : millions de dollars US courants, car l’OCDE ne publie pas ces tables en euros.
- **Par habitant** : montant 2024 converti en euros au taux annuel moyen de la Banque centrale européenne, puis divisé par la population INSEE au 1er janvier 2026.
- **1. En direct : l’aide bilatérale** (8 387 M$). Versée par la France à des pays en développement, avec les opérateurs de l’État. Elle est financée par le budget de l’État, mais pas seulement par la mission « Aide publique au développement » : les bourses d’étudiants étrangers et l’accueil des réfugiés, que l’OCDE compte (2 342 M$ en 2024), sont portés par d’autres lignes du budget. Les frais d’administration (846 M$) sont comptés à part par l’OCDE.
- **2. Indirectement : les organisations internationales** (6 687 M$). Contributions de la France à des organisations (Union européenne, Banque mondiale, ONU, banques de développement). Elles sont payées sur le budget de l’État, donc par nos impôts. L’OCDE impute à la France 3 822 M$ de l’aide de l’**Union européenne** (budget et Fonds européen de développement) : c’est la part de notre contribution au budget européen qui finance l’aide extérieure (voir la page [Europe](/europe/)). C’est un calcul de l’OCDE d’après la part de la France dans le budget de l’UE, **pas une ligne du budget français** : le site ne sait pas la rattacher à un euro précis du prélèvement sur recettes.
- **3. Dons et prêts, dans l’aide bilatérale.** Dons 6 617 M$ + prêts versés 4 714 M$ − prêts remboursés 2 926 M$ − dons récupérés 17 M$ = 8 387 M$. Les dons comptent des dépenses faites en France (bourses, réfugiés). **Ce qu’on ne peut pas isoler** : le coût réel d’un prêt pour les impôts. Un prêt est remboursé ; l’État ne paie que l’écart de taux et les pertes éventuelles, et ces données ne les donnent pas. Les prêts de l’AFD (concours signés, y compris des prêts hors APD et des fonds délégués par l’UE) sont d’une autre nature : ce sont des engagements, présentés dans le mode détaillé.
- **4. Où va l’aide, selon l’OCDE** (Afrique, Ukraine…). C’est une **répartition**, pas un virement : l’OCDE attribue à chaque zone les versements bilatéraux, puis impute à part une part des contributions aux organisations. Ces montants ne s’additionnent ni entre eux, ni avec les blocs 1 et 2, et le ticket les sépare par un titre.
- **Ce que l’APD ne contient pas** : l’aide militaire à l’Ukraine, présentée à part (hors APD) dans le mode détaillé, avec ses propres sources et limites.

## Marchés publics (offre unique)

- **Source** : données essentielles de la commande publique (DECP), jeu « decp-2022-marches-valides » publié sur data.economie.gouv.fr, année 2025.
- **Indicateur** : part des marchés attribués avec **une seule offre**, calculée seulement sur les marchés dont le nombre d’offres est connu.
- **Classement** : acheteurs ayant au moins 50 marchés à nombre d’offres connu. Un taux « robuste » exclut les petits marchés (moins de 40 000 €), les procédures sans mise en concurrence, les marchés subséquents et les centrales d’achat.
- **Limites** : une offre unique n’est **pas une preuve d’irrégularité** ; le motif n’est pas dans les données. Les montants déclarés sont souvent des plafonds d’accords-cadres : ils ne s’additionnent pas comme des dépenses.

## Prix unitaires

- **Source** : pièces de marchés publiées par les acheteurs (bordereaux de prix unitaires, devis), recopiées ou extraites de PDF publics. Chaque ligne renvoie à sa pièce.
- **Échantillon** : très petit (deux acheteurs avec prix unitaires, un panier sans prix unitaire). **Non statistique.**
- **Pourquoi ce n’est pas comparable** : années différentes sans indexation, bordereau d’accord-cadre contre devis ponctuel, gammes différentes, livraison et éco-contribution non homogènes.

## Mon argent : le questionnaire

La page **Où va mon argent ?** additionne ce que tu paies à la puissance publique, directement ou dans les prix, puis répartit ton impôt sur le revenu entre les missions du budget de l'État.
**Tout est calculé dans le navigateur.** Rien n'est envoyé, aucun suivi. Seuls ton montant d'impôt (le temps de la visite, puis effacé à la fermeture de l'onglet) et ton choix de thème clair ou sombre restent dans ton navigateur.

- **Simple (6 questions)** : foyer, salaire par mois, courses, logement, voiture, tabac. **Détaillé (11 questions)** : en plus le statut (salarié du privé, fonctionnaire, micro-entrepreneur), la taille de l'entreprise, la résidence secondaire, les placements et les loyers, les assurances, et ton impôt si tu le connais.
- **« Je ne sais pas »** sur chaque question : le calcul prend alors une **valeur moyenne sourcée** et la ligne du ticket porte « ≈ ». Défauts : salaire net médian du privé (2 190 € par mois, Insee 2024), propriétaire (57,3 % des ménages, Insee 2026) avec la taxe foncière moyenne (1 117 €, DGFiP 2025), courses et carburant moyens par ménage (Insee 2025), tabac : 0 (on n'attribue pas une dépense non déclarée), seul sans enfant.
- **Ce qui est compté**, en quatre blocs : sur le **travail** (cotisations salariales, CSG et CRDS, impôt sur le revenu, versement libératoire des micro-entrepreneurs), dans les **achats** (TVA sur toute la consommation, taxes sur le carburant, l'électricité et le gaz, le tabac, les assurances), sur le **patrimoine** (taxe foncière, taxe d'habitation d'une résidence secondaire, prélèvements sur les placements, impôt et prélèvements sur les loyers) et, **à part**, ce que ton employeur verse pour toi (cotisations patronales après la réduction générale 2026 ; pour un fonctionnaire, la contribution de l'État aux pensions). La part employeur n'est jamais additionnée à « Ce que tu paies ».
- **Assurance-vie** (question placements, mode détaillé) : tu indiques la part de **gains** retirée dans l'année. Prélèvements sociaux de **17,2 %** : la hausse 2026 à 18,6 % (article 12 de la LFSS 2026) **ne concerne pas l'assurance-vie** (source : service-public F2329 et BOSS). Impôt forfaitaire, version simplifiée : contrat de **moins de 8 ans** 12,8 % des gains ; de **8 ans ou plus** abattement de 4 600 € (9 200 € en couple) puis 7,5 %, ou 12,8 % si tes primes dépassent 150 000 € (la loi coupe alors les gains en deux fractions : on applique 12,8 % à toute la base, une surestimation). Primes versées depuis septembre 2017, option barème et partage de l'abattement avec d'autres contrats ignorés. « Je ne sais pas » compte 0.
- **TVA et taxes sur les achats** : on estime ta consommation (revenu disponible × (1 − taux d'épargne du niveau de vie, Insee 2022)), on la répartit par poste comme la consommation des ménages 2025 (Insee), avec ton montant de courses et de carburant quand tu l'as donné, puis on applique le taux de TVA effectif de chaque poste. Les loyers, la santé remboursée et les assurances n'en paient pas.
- **Taxes sur les assurances (mode détaillé)** : une assurance ne paie pas de TVA mais une taxe incluse dans la cotisation, qui vaut cotisation × taux / (1 + taux). Auto : milieu entre 18 % (autres garanties) et 33 % (responsabilité civile obligatoire), CGI art. 1001 ; habitation : milieu entre 9 % et 30 % (part incendie), même article ; ces milieux sont une estimation, car la répartition réelle de la prime est inconnue. Complémentaire santé : pas de TSCA mais la taxe de solidarité additionnelle de 13,27 % pour un contrat responsable et solidaire (96 % des cotisations en 2022, DREES), 20,27 % sinon ; nous appliquons 13,27 % (art. L. 862-4 du Code de la sécurité sociale). Nous ne séparons pas ce qui revient à l'État, à la Sécurité sociale ou aux collectivités : la ventilation n'est pas sourcée avec certitude.
- **Plafonnement** : la consommation estimée ne dépasse jamais ton revenu disponible (pas d'épargne négative), même si la moyenne des ménages modestes consomme plus que son revenu.
- **Ligne « dont pour l'Union européenne »** (convention) : ton impôt sur le revenu × 28,44 Md€ (prélèvement sur recettes de la France au profit de l'UE, loi de finances 2026) / (budget général net + 28,44 Md€). C'est la part de ton impôt qui finance la contribution de la France, pas une somme en plus (voir la page Europe).
- **Aides reçues** (prime d'activité, APL, allocations) : champ optionnel sous le résultat ; le solde « payé moins reçu » est affiché à part et ne modifie pas le total.
- **Lien du résultat** : l'adresse contient tes réponses (`?rev=2400&cou=400…`), rien d'autre. L'ancien lien `?impot=787` fonctionne toujours. **« Imprimer ou enregistrer en PDF »** : le ticket, le détail et les sources, sans menu.

Code : `app/src/lib/fiscalite.ts` (moteur) et `app/src/lib/questionnaire.ts` (réponses, moyennes, adresse). Paramètres et sources : `data/fiscalite/` (`baremes-2026.json`, `SOURCES.md`). Les cinq cas de référence de `data/fiscalite/cas-tests.md` sont dans les tests (`npm test`), à 1 € près.

## Mon argent : le calcul de l'impôt

Code : `app/src/lib/impot.ts` ; tests : `app/src/lib/impot.test.ts`.

1. **Salaire brut → salaire imposable** : on retire les cotisations salariales du privé (retraite de base et
   complémentaire) et la CSG déductible. Mutuelle et prévoyance ne sont pas comptées.
2. **Déduction de 10 %** pour frais professionnels, entre 509 € et 14 555 € par personne.
3. **Revenu net imposable du foyer**, divisé par le **nombre de parts**.
4. **Barème 2026**, par part : 0 % jusqu'à 11 600 €, 11 % jusqu'à 29 579 €, 30 % jusqu'à 84 577 €, 41 % jusqu'à
   181 917 €, 45 % au-delà.
5. **Plafonnement** de l'avantage des demi-parts : 1 807 € par demi-part (4 262 € pour les deux premières d'un parent isolé).
6. Arrondi à l'euro, **décote** pour les petits impôts, puis **seuil de 61 €** sous lequel rien n'est prélevé.

Les tests reprennent les tableaux d'impôt de la brochure officielle IR 2026.

## Mon argent : la répartition

> « Chaque euro d'impôt est réparti comme les dépenses du budget général voté pour 2026. »

Ta part pour une mission = ton impôt × (crédits de la mission ÷ crédits de toutes les missions retenues).

- **Source** : loi n° 2026-103 du 19 février 2026 de finances pour 2026, état B, 593 890 071 649 € au total.
- **Mission exclue** : « Remboursements et dégrèvements » (145 600 362 742 €), des impôts rendus, pas une dépense.
  Il reste 31 missions, 448 289 708 907 €.
- Plus gros postes : Enseignement scolaire 19,99 %, Défense 14,83 %, charge de la dette 13,46 %, Recherche et
  enseignement supérieur 7,06 %, Solidarité 6,98 %.
- **« Ta part » sur les pages** (ticket de la France, députés, aide) : même calcul, appliqué à l'impôt de l'adresse
  (`?impot=…`) ou de la visite en cours, arrondi à l'euro. L'impôt n'est ni envoyé ni enregistré : il reste dans le
  navigateur le temps de la visite. Pour les députés, la mission est « Pouvoirs publics » (Présidence, Assemblée, Sénat,
  Conseil constitutionnel), pas le coût d'un député.
- **« Plus qu'environ X % des foyers »** (ticket de la France) : on compare ton impôt sur le revenu à l'impôt net
  moyen de chaque dixième de foyers fiscaux (DGFiP Statistiques n° 41, novembre 2025, onglet « Tableau 4 », revenus
  2024), et on compte les dixièmes dont la moyenne est inférieure à la tienne. Les foyers y sont classés par revenu
  fiscal de référence **par part** (revenu du foyer divisé par son nombre de parts), pas par montant d'impôt : à
  impôt égal, un foyer avec plus de parts peut tomber dans un autre dixième. Le résultat est donc une approximation à
  10 points près, arrondie à la dizaine.

## Voté ou dépensé ? (mode Détaillé)

Le budget voté est une prévision. Pour la dernière année close, 2025, le mode Détaillé compare par mission les crédits
votés (loi de finances initiale) et les dépenses constatées (projet de loi relatif aux résultats de la gestion 2025,
annexe 1). Hors remboursements d'impôts : 434,1 milliards votés, 436,7 milliards dépensés (+0,6 %).

## Sur 100 € de dépense publique

L'État n'est qu'une partie de la dépense publique. En 2025, l'ensemble des administrations a dépensé 1 714 milliards
d'euros (Insee, comptes nationaux, tableau 3.307, dépenses consolidées) :

- **qui dépense** : Sécurité sociale 46 €, État et ses opérateurs 35 €, collectivités locales 19 € ;
- **pour quoi** : retraites, chômage, famille et aides sociales 42 €, santé 15 €, fonctionnement et intérêts de la
  dette 11 €, économie et transports 10 €, école 9 €, le reste 13 €.

Comptabilité nationale : le total de l'État (479 milliards) ne se compare pas terme à terme au budget voté du ticket.

## Ce qui n'est pas compté

- **Impôts des entreprises répercutés dans les prix** (impôt sur les sociétés, CFE…) : aucune clé officielle simple pour les attribuer à un foyer.
- Impôt sur la fortune immobilière, droits de mutation et de succession, cotisations des indépendants hors micro-entreprise, mutuelle et prévoyance, versement mobilité des employeurs.
- **Réductions et crédits d'impôt** (dons, emploi à domicile…) et **aides reçues** (comptées à part, si tu les indiques).
- **Estimations fragiles** : le taux d'AT/MP est la moyenne nationale ; les moyennes par ménage reposent sur un nombre de ménages 2025 d'une source secondaire (écart possible d'environ 2 %) ; la taxe sur les assurances n'est comptée que si tu donnes tes cotisations (« Je ne sais pas » ou case vide = 0 €, aucune moyenne de prime n'étant sourcée) ; le prix du carburant est la moyenne 2025. Les résultats n'ont pas été comparés aux simulateurs officiels de l'Urssaf et d'impots.gouv.fr.
- La **CSG et la CRDS** sont calculées et affichées à part ; elles vont à la Sécurité sociale et à la Cades.

## Limites

- **Convention** : aucun impôt n'est affecté à une dépense précise (principe d'universalité budgétaire). Le ticket montre
  « si ton impôt était réparti comme l'ensemble du budget ».
- **Périmètre** : le budget de l'État ne couvre ni la Sécurité sociale ni les collectivités locales.
- **« Ta part » sur les autres onglets** : *Aide* = mission « Aide publique au développement » (plus étroite que l'aide
  comptée par l'OCDE : elle ne couvre ni la part financée via l'Union européenne, ni les bourses et l'accueil des réfugiés) ; *Marchés* = non calculée (les montants sont des plafonds) ; *Prix* = mission « Enseignement
  scolaire » (les chaises relevées sont achetées par des communes).

## Par habitant (onglet Aide)

Aide 2024 en dollars convertie au taux annuel moyen BCE de 2024, divisée par la population Insee au 1er janvier 2026 :
15 073,83 millions de dollars ÷ 1,0824 = 13 926 millions d'euros, soit environ **202 € par habitant**.

## Ce que coûte un député

La page [Députés](/deputes/) reprend les montants officiels de 2026 et les données ouvertes de la XVIIe législature. Le script `data/deputes/build_deputes.py` télécharge les fichiers de l’Assemblée, calcule les participations et écrit `app/src/data/deputes.json` (copie téléchargeable : [deputes.json](/deputes.json)).

- **Rémunération et avantages.** Indemnité parlementaire (base, résidence, fonction), retenues, dotation de fonctionnement parlementaire (DFP, qui remplace l’avance de frais de mandat depuis le 1er janvier 2026), crédit collaborateurs, logement, transports, retraite et allocation de retour à l’emploi : [fiche de synthèse n° 7](https://www.assemblee-nationale.fr/dyn/synthese/deputes-groupes-parlementaires/la-situation-materielle-du-depute) (janvier 2026), [fiche sur la DFP](https://www.assemblee-nationale.fr/dyn/deontologie/fiches-pratiques/frais-de-mandat) et [budget 2026 de l’Assemblée](https://www.assemblee-nationale.fr/dyn/17/divers/budget/Presentation-Budget-AN-2026.html). Ces montants sont des *droits* identiques pour tous, sauf l’indemnité de fonction attachée à une responsabilité (président, questeur, vice-président, président de commission, secrétaire) et le montant de la DFP, qui varie selon le territoire. Les dépenses réellement engagées par chaque député ne sont pas publiées.
- **Qui siège.** Fichier AMO10 de l’Assemblée (députés en exercice, groupes, circonscriptions, numéro de siège, fonctions), [Licence Ouverte](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), régénéré chaque nuit. Au 6 décembre 2026, 574 titulaires pour 577 sièges : les trois sièges sans titulaire dans le fichier apparaissent en creux.
- **Participation.** Il n’existe pas de taux de présence officiel en séance. La page affiche deux mesures publiques, sans note ni classement : la part des [scrutins publics](https://data.assemblee-nationale.fr/travaux-parlementaires/votes) auxquels le député a pris part (pour, contre ou abstention, en personne ou par délégation), depuis sa prise de fonction, hors scrutins où il figure comme non-votant pour cause de fonction (membre du gouvernement, président de l’Assemblée ou de séance) ; et la présence « présent / excusé / absent » aux réunions de sa commission permanente ([agenda open data](https://data.assemblee-nationale.fr/travaux-parlementaires/agendas)). Les scrutins solennels (SPS et motions de censure) sont séparés des autres, car c’est le périmètre de la retenue prévue à l’article 159 du [Règlement](https://www.assemblee-nationale.fr/dyn/17/divers/texte_reference/02_reglement_assemblee_nationale.pdf) (juillet 2025). L’article 42 prévoit une retenue en cas d’absences répétées en commission le mercredi matin.
- **Autres faits publics.** Mandats locaux du répertoire national des élus (20 novembre 2026), joints par nom, prénom et date de naissance. Une pastille signale seulement une fonction que l’article LO141-1 du code électoral déclare incompatible (maire, adjoint, président ou vice-président d’EPCI ou de conseil régional). Les vice-présidences de conseil départemental sont affichées à part : la rédaction 2025 de l’article dit qu’elles s’appliquent au prochain renouvellement général. Ancienneté lue dans l’historique des mandats depuis 1997. Questions écrites, au gouvernement et orales sans débat : nombre de questions publiées. Déports de la législature en cours : texte publié, pas un score. Déclarations HATVP : activités, participations, conjoint, collaborateurs. Le patrimoine et les cases « données non publiées » ne sont pas affichés.
- **Montant par scrutin.** L’indemnité mensuelle brute (base, résidence, fonction, plus l’indemnité spéciale de la fiche n° 7 s’il y en a une) est multipliée par le nombre de mois depuis la prise de fonction, puis divisée par le nombre de scrutins où un vote est enregistré au nom du député. Une procuration compte : le député n’était pas en séance, et le vote est quand même au nom. Le chiffre ne dit pas s’il était présent. Il ne compte ni la commission ni la circonscription. Ce n’est pas un chiffre de l’Assemblée, et la page n’en fait pas un classement.
- **Limites.** Un vote par délégation est compté au nom du député absent. Un député qui ne vote pas peut travailler en commission, en circonscription, ou sur un texte qui n’est pas voté ce jour-là. Les votes à main levée ne laissent aucune trace. Ces pourcentages ne mesurent ni le « travail réel » ni la valeur d’un élu. Les fichiers de scrutins commencent au 8 octobre 2024. Les scores ont été recoupés avec ceux de [Datan](https://www.data.gouv.fr/datasets/deputes-actifs-de-lassemblee-nationale-informations-et-statistiques) (Licence Ouverte, 16 novembre 2026) : écart médian inférieur à un point sur l’ensemble des scrutins. NosDéputés.fr n’est pas utilisé : ses données publiques portent encore sur la législature précédente. Les indemnités locales réellement versées ne sont pas publiées : la page ne calcule pas un dépassement du plafond.

L’hémicycle est un dessin simplifié : les groupes sont rangés de la gauche vers la droite dans l’ordre usuel, ce n’est pas le plan officiel des places (le numéro de siège officiel figure sur chaque fiche).

## Eurodéputés élus en France

La page [Eurodéputés](/eurodeputes/) est produite par `data/eurodeputes/build_eurodeputes.py`. Il relit les actes de l’Office des publications et l’API du Parlement européen (CC BY 4.0), puis écrit `app/src/data/eurodeputes.json` (copie : [eurodeputes.json](/eurodeputes.json)).

Au 8 décembre 2026, la décision 2023/2061 fixe 81 sièges pour la France. L’API en compte 80 en fonction. Le siège sans titulaire est dessiné en creux. Quatre mandats de cette législature sont déjà clos : le nombre de personnes passées par un siège peut donc dépasser 81.

Le salaire brut, 11 255,26 € par mois, est le produit relu dans les textes : 38,5 % du traitement de base d’un juge de la Cour de justice, et ce traitement vaut 112,5 % du grade AD16, échelon 3 du barème des fonctionnaires (25 986,17 €). Le net après impôt européen n’est pas recalculé. Les frais généraux sont de 4 950 € par mois, l’indemnité journalière de 359 €, le plafond d’assistance de 32 072 € par mois depuis le 1er juillet 2025. Ces trois montants ne sont pas un revenu.

Les votes sont les appels nominaux en plénière du 17 juillet 2024 au 26 novembre 2026 (119 jours). Les intentions et les corrections ne sont pas comptées. Le registre de présence couvre 130 jours. La présence en commission n’est pas publiée par le Parlement : elle n’est pas estimée. Les questions écrites, les rapports et les amendements ne sont pas agrégés par personne dans les flux lus. Le coût par vote est un calcul du site (salaire brut × mois de mandat ÷ votes nominaux auxquels l’élu a participé). Il ne compte ni la commission ni le travail hors séance, et la page n’en fait pas un classement.

Les groupes affichés sont ceux de l’API, y compris quand la personne préside le groupe (ce rôle n’est pas un membership « membre »). L’ordre de l’hémicycle est une convention de lecture, pas le plan de salle.

## À qui on doit la dette

Les chiffres du bloc « À qui on doit la dette », sur le [ticket de la France](/ticket-de-la-france/#detenteurs), viennent du jeu DET2 de la Banque de France (portail Webstat) : détention des titres de l’État (secteur S13111) par les résidents et les non-résidents, en valeur de marché. Le fichier brut est `data/dette/raw/Webstat_Export_fr_DET2.csv` ; le script `data/dette/build_dette.py` en tire `dette.json`. Aucun montant n’est saisi à la main. Sur la page, les non-résidents sont appelés « investisseurs étrangers » et les résidents « investisseurs en France » ; les termes statistiques restent dans les définitions et les infos-bulles.

L’Agence France Trésor, dans son [rapport d’activité 2025](https://www.vie-publique.fr/files/rapport/pdf/304185.pdf), indique que les détenteurs de la dette de l’État, en France comme à l’étranger, sont notamment des banques centrales, des fonds souverains, des gestionnaires d’actifs, des banques, des assureurs et des fonds de pension. Ce n’est pas un détail chiffré de la part détenue hors de France : le jeu DET2 de la Banque de France ne ventile pas cette part par pays ni par type d’investisseur ([présentation officielle](https://www.banque-france.fr/fr/titres-de-dette-financiere)).

Ce n’est pas la dette publique d’Eurostat (dette de Maastricht de toutes les administrations publiques). Ici, seuls les titres négociables de l’État sont comptés. Les parts des secteurs résidents, disponibles seulement en court terme et en long terme, sont additionnées. Les agrégats (sociétés financières, IFM, assurances et fonds de pension, ménages au sens large) ne sont pas additionnés à leurs sous-secteurs, pour éviter un double compte. Le script vérifie que les groupes exclusifs somment au total, et que les pourcentages officiels collent aux encours.

Pour retélécharger le fichier : exporter le jeu DET2 en CSV long depuis [le catalogue Webstat](https://webstat.banque-france.fr/fr/catalogue/det2/), puis relancer le script.

Le bloc « Ce que coûte la dette chaque année », juste en dessous ([ticket de la France](/ticket-de-la-france/#interets)), compte les intérêts (opération D.41) versés par toutes les administrations publiques (État, collectivités, Sécurité sociale), d’après [Eurostat, gov_10a_main](https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr) : 65,7 Md€ en 2025. Les chiffres du budget de l’État affichés en comparaison (programme 117, mission « Engagements financiers de l’État ») viennent du PLRG 2025, de la loi de finances 2026 et du projet de loi de finances 2027 (2027 : montant proposé). Script : `data/dette/build_interets.py`.


## Sources

Voir `data/simulateur/SOURCES.md` (répartition de l'impôt) et `data/fiscalite/SOURCES.md` (cotisations, TVA, taxes ; fichiers téléchargés en décembre 2026, avec URL).

| Donnée | Source |
|---|---|
| Budget général 2026, état B | Assemblée nationale, https://www.assemblee-nationale.fr/dyn/17/textes/l17t0227_texte-adopte-seance |
| Barème, décote, plafonnement | Brochure pratique IR 2026, https://www.impots.gouv.fr/www2/fichiers/documentation/brochure/ir_2026/pdf_som/21-calcul_impot_369a382.pdf ; CGI art. 197, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053542636/2026-12-01 |
| Déduction de 10 % | https://www.service-public.gouv.fr/particuliers/vosdroits/F1989 |
| Cotisations salariales, CSG/CRDS | https://www.service-public.gouv.fr/particuliers/vosdroits/F2302 |
| Exécution 2025 | PLRG 2025, annexe 1, https://data.economie.gouv.fr/explore/dataset/projet-de-loi-relatif-aux-resultats-de-la-gestion-et-portant-approbation-des-comptes-de-lannee-plrg-2025/ |
| Dépense publique par fonction | Insee, tableau 3.307, https://www.insee.fr/fr/statistiques/8988847?sommaire=8988934 |
| Smic | service-public.fr, https://www.service-public.gouv.fr/particuliers/vosdroits/F2300 |
| Salaire médian | Insee Première n° 2079, https://www.insee.fr/fr/statistiques/8657156 |
| Population | INSEE, https://www.insee.fr/fr/statistiques/5225246 |
| Taux de change | BCE, https://data.ecb.europa.eu/data/datasets/EXR/EXR.A.USD.EUR.SP00.A |
| Indemnité et avantages des députés, 2026 | Assemblée nationale, fiche de synthèse n° 7 (janvier 2026), https://www.assemblee-nationale.fr/dyn/synthese/deputes-groupes-parlementaires/la-situation-materielle-du-depute ; DFP, https://www.assemblee-nationale.fr/dyn/deontologie/fiches-pratiques/frais-de-mandat ; budget 2026, https://www.assemblee-nationale.fr/dyn/17/divers/budget/Presentation-Budget-AN-2026.html |
| Députés, scrutins et présence en commission | Assemblée nationale, open data (Licence Ouverte), https://data.assemblee-nationale.fr/acteurs/deputes-en-exercice ; Règlement (art. 42 et 159), https://www.assemblee-nationale.fr/dyn/17/divers/texte_reference/02_reglement_assemblee_nationale.pdf |

## Mesure d’audience et vie privée

Le site mesure sa fréquentation avec PostHog, un outil d’audience hébergé dans l’Union européenne. Le but : savoir quelles pages sont lues et quelles fonctions servent, pour améliorer le site.

- **Ni cookie ni stockage local pour cette mesure.** Rien n’est écrit sur ton appareil et la mesure ne te suit pas d’une visite à l’autre. Seul ton choix de thème clair ou sombre est gardé dans ton navigateur, pour toi.
- **Aucun enregistrement de session.** Ni ton écran, ni tes clics, ni ce que tu tapes ne sont enregistrés.
- **Ce qui est compté :** les pages vues, le passage entre mode simple et mode détaillé, le thème choisi, les sections affichées, la profondeur de défilement, les clics vers les sources, les définitions ouvertes, les étapes du simulateur et les boutons de partage.
- **Aucun montant exact.** Le simulateur envoie une tranche de revenu et une tranche d’impôt, ton statut, ta situation, ton nombre d’enfants et le nombre de réponses « Je ne sais pas ». Tes réponses détaillées restent dans ton navigateur.
- **Adresses nettoyées.** Les paramètres d’un lien partagé du simulateur (revenu, impôt) sont retirés de l’adresse avant tout envoi.
