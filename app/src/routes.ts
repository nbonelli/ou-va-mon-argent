// Table des pages : chemin, vue, titre, description, indexation. Lu aussi par scripts/prerender.mjs (Node) ;
// les montants des descriptions SEO viennent des JSON générés, sans aucun chiffre écrit en dur.
import europe from './data/europe.json' with { type: 'json' };
import faqChiffres from './data/faq-chiffres.json' with { type: 'json' };
import niches from './data/niches.json' with { type: 'json' };
import prelevements from './data/prelevements.json' with { type: 'json' };
import recap from './data/recap.json' with { type: 'json' };
import retraites from './data/retraites.json' with { type: 'json' };

export type Page = 'accueil' | 'recap' | 'niches' | 'retraites' | 'deputes' | 'eurodeputes' | 'europe' | 'aide' | 'marches' | 'prix' | 'argent' | 'guide' | 'dette' | 'tva' | 'methode' | 'questions' | 'donnees' | 'accessibilite' | 'facile' | 'introuvable';
export type RouteDef = {
  path: string;
  page: Page;
  mode: 'simple' | 'detaille';
  title: string;
  description: string;
  /** Chemin canonique si différent du chemin (variante non indexée). */
  canonical?: string;
  /** Fichiers JSON nécessaires au premier rendu. */
  data: string[];
  /** Image Open Graph propre à la page (public/og/, générée par scripts/og-pages.mjs) ; sinon og-image.png. */
  og?: string;
};

const SITE = 'Où va mon argent';
const fmtFr = (n: number) => String(n).replace('.', ',');
const fmtMd = (meur: number) => fmtFr(Math.round(meur / 100) / 10);

const ANNEE_NICHES = niches.meta.annee.match(/\d{4}/)?.[0] ?? '';
const NICHES_MD = Math.round(niches.total_meur / 1000);
const RETRAITES_MD = fmtFr(retraites.poids.depenses_md);
const PO_MD = fmtFr(prelevements.total_md_arrondi).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
const PO_PIB = fmtFr(prelevements.pct_pib_arrondi);
const DETTE_MD = fmtFr(recap.dette.md).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
const DETTE_PIB = fmtFr(recap.dette.pct_pib);
const SEP_MILLIERS = (s: string) => s.replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
const DEPENSE_PUBLIQUE_MD = SEP_MILLIERS(String(Math.round(faqChiffres.depense_publique.total_md)));
const { depense_publique: dp, etat, deputes: dep } = faqChiffres;
const fmtInt = (n: number) => SEP_MILLIERS(String(Math.round(n)));
const fmtEur = (n: number) => SEP_MILLIERS(fmtFr(n));
const DETTE_PAR_HABITANT = SEP_MILLIERS(String(faqChiffres.dette.par_habitant_eur));
const TVA_PO_MD = fmtFr(Math.round(faqChiffres.prelevements.tva_md));
const TVA_PO_PCT = fmtFr(Math.round(faqChiffres.prelevements.pct_tva));
const TVA_ETAT_PCT = fmtFr(Math.round(faqChiffres.prelevements.pct_tva_recettes_etat));
const EU_VERSE_MD = fmtMd(europe.france_2025.contribution_nette_meur);
const EU_RETOUR_MD = fmtFr(europe.france_2025.retours_texte_md);
const EU_SOLDE_MD = fmtFr(Math.abs(europe.france_2025.solde_comptable_texte_md));

export const ROUTES: RouteDef[] = [
  { path: '/', page: 'accueil', mode: 'simple', data: ['simulateur.json'],
    title: `${SITE} ? Où vont les impôts et l’argent public`,
    description: `Où va l’argent public et à quoi servent mes impôts ? Budget, dette (${DETTE_MD} Md€), retraites, TVA, députés : les chiffres officiels, sourcés et expliqués simplement.` },
  { path: '/ticket-de-la-france/', page: 'recap', mode: 'simple', og: 'og/ticket-de-la-france.png', data: ['simulateur.json'],
    title: `Budget et dette de la France : combien ? · ${SITE}`,
    description: `Combien l’État reçoit, dépense et doit : prélèvements obligatoires (${PO_PIB} % du PIB), dette (${DETTE_MD} Md€, ${DETTE_PIB} % du PIB) et intérêts, avec les sources.` },
  { path: '/ou-vont-mes-impots/', page: 'guide', mode: 'simple', data: ['simulateur.json'],
    title: `Où vont mes impôts en ${etat.annee} ? Le détail · ${SITE}`,
    description: `À quoi servent mes impôts ? Dépense publique ${dp.annee} (${DEPENSE_PUBLIQUE_MD} Md€) : ${Math.round(dp.pct_protection_sociale)} % social, ${Math.round(dp.pct_sante)} % santé, ${Math.round(dp.pct_enseignement)} % école. Budget État ${etat.annee} : ${fmtFr(etat.deficit_a_financer_md)} Md€ de déficit.` },
  { path: '/dette-publique/', page: 'dette', mode: 'simple', data: [],
    title: `À combien s’élève la dette de la France ? · ${SITE}`,
    description: `La dette publique de la France atteint ${DETTE_MD} Md€ (${DETTE_PIB} % du PIB), soit ${DETTE_PAR_HABITANT} € par habitant. Qui la détient, combien coûtent les intérêts : chiffres officiels.` },
  { path: '/a-quoi-sert-la-tva/', page: 'tva', mode: 'simple', data: [],
    title: `À quoi sert la TVA en France ? · ${SITE}`,
    description: `La TVA rapporte ${TVA_PO_MD} Md€ par an et pèse ${TVA_PO_PCT} % des prélèvements obligatoires, ${TVA_ETAT_PCT} % des recettes fiscales de l’État. Comment elle marche, et qui en profite.` },
  { path: '/niches-fiscales/', page: 'niches', mode: 'simple', og: 'og/niches-fiscales.png', data: [],
    title: `Combien coûtent les niches fiscales ? · ${SITE}`,
    description: `Une niche fiscale est une réduction d’impôt. Elles coûtent environ ${NICHES_MD} Md€ de recettes en ${ANNEE_NICHES} : les plus grosses, qui en profite, et les sources.` },
  { path: '/retraites/', page: 'retraites', mode: 'simple', og: 'og/retraites.png', data: [],
    title: `Combien coûtent les retraites en France ? · ${SITE}`,
    description: `Les retraites ont coûté ${RETRAITES_MD} Md€ en ${retraites.poids.annee} (COR). Qui les paie, quel déficit, combien de cotisants par retraité, et un simulateur pour tester.` },
  { path: '/deputes/', page: 'deputes', mode: 'simple', og: 'og/deputes.png', data: ['simulateur.json'],
    title: `Salaire d’un député ${dep.annee} : ${fmtInt(dep.brut_mensuel)} € brut · ${SITE}`,
    description: `Salaire d’un député français en ${dep.annee} : ${fmtEur(dep.brut_mensuel)} € brut (${fmtEur(dep.net_mensuel)} € net/mois), ${fmtInt(dep.dfp_mensuelle_metropole)} € de frais et ${fmtInt(dep.credit_collaborateurs_mensuel)} € de collaborateurs. Source : Assemblée nationale.` },
  { path: '/eurodeputes/', page: 'eurodeputes', mode: 'simple', og: 'og/eurodeputes.png', data: [],
    title: `Combien gagne un eurodéputé français ? · ${SITE}`,
    description: 'Combien touche un eurodéputé français : salaire, frais et moyens, groupes des élus, votes par appel nominal et présence. Sources : Parlement européen et HATVP.' },
  { path: '/aide/', page: 'aide', mode: 'simple', og: 'og/aide.png', data: ['aide-app.json', 'simulateur.json'],
    title: `Où va l’aide de la France à l’étranger ? · ${SITE}`,
    description: `Combien la France donne et prête aux pays en développement, en direct ou via l’UE et les organisations internationales (OCDE ${recap.aide.annee}). Dons et prêts séparés.` },
  { path: '/aide/detaille/', page: 'aide', mode: 'detaille', og: 'og/aide.png', data: ['aide-app.json', 'simulateur.json'],
    title: `Quels pays reçoivent l’aide française ? · ${SITE}`,
    description: `Tableaux détaillés de l’aide publique au développement de la France (${recap.aide.annee}) : par pays, Maghreb, Ukraine, UE, organisations multilatérales, dons et prêts.` },
  { path: '/marches/', page: 'marches', mode: 'simple', og: 'og/marches.png', data: ['offre-unique.json'],
    title: `Marchés publics sans concurrence ? · ${SITE}`,
    description: `Part des marchés publics français attribués avec une seule offre, par acheteur, d’après les données essentielles de la commande publique (DECP ${recap.marches.annee}).` },
  { path: '/marches/detaille/', page: 'marches', mode: 'detaille', og: 'og/marches.png', data: ['offre-unique.json'],
    title: `Offre unique : quel acheteur, quel taux ? · ${SITE}`,
    description: `Tableau complet des acheteurs publics et de leur taux d’offre unique (DECP ${recap.marches.annee}), par procédure et système de publication, avec limites des données.` },
  { path: '/prix/', page: 'prix', mode: 'simple', og: 'og/prix.png', data: ['prix-unitaires.json'],
    title: `Combien coûte une chaise d’école ? · ${SITE}`,
    description: 'Prix unitaires de mobilier scolaire relevés dans des pièces de marchés publics françaises, avec la source officielle de chaque ligne et ses limites.' },
  { path: '/prix/detaille/', page: 'prix', mode: 'detaille', og: 'og/prix.png', canonical: '/prix/', data: ['prix-unitaires.json'],
    title: `Prix unitaires : quelle méthode ? · ${SITE}`,
    description: 'Prix unitaires de mobilier scolaire relevés dans des pièces de marchés publics : tableau complet, méthode de relevé et limites de comparaison.' },
  { path: '/mon-argent/', page: 'argent', mode: 'simple', og: 'og/mon-argent.png', data: ['simulateur.json'],
    title: `Où vont mes impôts ? Simulateur gratuit · ${SITE}`,
    description: `Entre ton revenu : vois ce que tu paies en ${ANNEE_NICHES} en impôt sur le revenu, TVA, CSG et cotisations, et où va chaque euro. Le calcul reste dans ton navigateur.` },
  { path: '/mon-argent/detaille/', page: 'argent', mode: 'detaille', og: 'og/mon-argent.png', canonical: '/mon-argent/', data: ['simulateur.json'],
    title: `Combien je paie d’impôts ? Le détail · ${SITE}`,
    description: 'Version détaillée du simulateur : statut, taille d’entreprise, logement, placements, assurances. Chaque ligne cite sa source ; calcul fait dans ton navigateur.' },
  { path: '/europe/', page: 'europe', mode: 'simple', og: 'og/europe.png', data: ['simulateur.json'],
    title: `Combien la France verse-t-elle à l’UE ? · ${SITE}`,
    description: `La France a versé ${EU_VERSE_MD} Md€ au budget de l’UE et reçu ${EU_RETOUR_MD} Md€ en ${prelevements.annee} (solde net −${EU_SOLDE_MD} Md€). Par habitant et politique (Jaune budgétaire UE).` },
  { path: '/methode/', page: 'methode', mode: 'simple', data: [],
    title: `Comment sont calculés les chiffres ? · ${SITE}`,
    description: `Sources, calculs et limites du site : budget ${ANNEE_NICHES}, prélèvements obligatoires, retraites (COR), dette, aide (OCDE), marchés (DECP) et simulateur fiscal.` },
  { path: '/questions-frequentes/', page: 'questions', mode: 'simple', data: [],
    title: `Où vont mes impôts ? Questions-réponses · ${SITE}`,
    description: 'Où vont mes impôts ? À quoi servent la TVA et la Sécurité sociale ? Combien coûtent les retraites, les députés, la dette par habitant ? Réponses courtes et sourcées.' },
  { path: '/donnees/', page: 'donnees', mode: 'simple', data: [],
    title: `Où trouver les données ouvertes ? · ${SITE}`,
    description: `Télécharge les fichiers ouverts du site : budget ${ANNEE_NICHES}, prélèvements obligatoires, retraites, niches, dette, élus, aide et marchés. Source, date et licence.` },
  { path: '/accessibilite/', page: 'accessibilite', mode: 'simple', data: [],
    title: `Le site est-il accessible ? (RGAA) · ${SITE}`,
    description: 'État d’accessibilité du site Où va mon argent au regard du RGAA 4.1 : non audité officiellement, partiellement conforme d’après nos contrôles automatisés.' },
  { path: '/lecture-facile/', page: 'facile', mode: 'simple', data: ['simulateur.json'],
    title: `Où vont les impôts ? Facile à lire · ${SITE}`,
    description: 'Où va l’argent public ? Le site expliqué en facile à lire (FALC) : phrases courtes, mots simples et chiffres officiels sur les impôts et les dépenses publiques.' },
];

export const NOT_FOUND: RouteDef = {
  path: '/404.html', page: 'introuvable', mode: 'simple', data: [],
  title: `Page introuvable · ${SITE}`, description: 'Cette page n’existe pas sur Où va mon argent.',
};

/** Chemin de la vue d'un sujet dans un mode donné. */
export function pathOf(page: Page, mode: 'simple' | 'detaille' = 'simple'): string {
  const slug: Partial<Record<Page, string>> = { aide: 'aide', marches: 'marches', prix: 'prix', argent: 'mon-argent' };
  const s = slug[page];
  if (s) return mode === 'detaille' ? `/${s}/detaille/` : `/${s}/`;
  return ROUTES.find((r) => r.page === page)?.path ?? '/';
}

/** « /aide » ou « /aide/ » ou « /aide/index.html » → route ; sinon page introuvable. */
export function findRoute(path: string): RouteDef {
  let p = path.replace(/index\.html$/, '');
  if (!p.endsWith('/')) p += '/';
  return ROUTES.find((r) => r.path === p) ?? NOT_FOUND;
}

/** Anciennes adresses « #aide/detaille », « #argent »… → nouveau chemin (les ancres de section ne sont pas touchées). */
export function legacyHash(hash: string): string | null {
  const m = hash.match(/^#(aide|marches|prix|argent)(\/detaille)?$/);
  if (!m) return null;
  return pathOf(m[1] === 'argent' ? 'argent' : (m[1] as Page), m[2] ? 'detaille' : 'simple');
}

export const indexable = (r: RouteDef) => !r.canonical && r.page !== 'introuvable';

const URL_DECP = 'https://data.economie.gouv.fr/explore/dataset/decp-2022-marches-valides/';
const LICENCE_ETALAB = 'https://www.etalab.gouv.fr/licence-ouverte-open-licence/';
const AUTEUR = { '@type': 'Person', name: 'Nathan Bonelli', url: 'https://github.com/BonelliNathan' };
const DATE_MODIF = retraites.meta.genere;

const LABELS_ARIANE: Record<Page, string> = {
  accueil: 'Accueil',
  recap: 'Ticket de la France',
  niches: 'Niches fiscales',
  retraites: 'Retraites',
  deputes: 'Députés',
  eurodeputes: 'Eurodéputés',
  europe: 'France et Union européenne',
  aide: 'Aide au développement',
  marches: 'Marchés publics',
  prix: 'Prix unitaires',
  argent: 'Simulateur',
  guide: 'Où vont mes impôts',
  dette: 'Dette publique',
  tva: 'TVA',
  methode: 'Méthode',
  questions: 'Questions fréquentes',
  donnees: 'Données ouvertes',
  accessibilite: 'Accessibilité',
  facile: 'Facile à lire',
  introuvable: 'Page introuvable',
};

const CITATIONS: Partial<Record<Page, string[]>> = {
  recap: [prelevements.source_url, 'https://ec.europa.eu/eurostat', 'https://www.legifrance.gouv.fr/'],
  niches: ['https://www.budget.gouv.fr/'],
  retraites: ['https://www.cor-retraites.fr/', 'https://www.ccomptes.fr/', 'https://www.oecd.org/'],
  deputes: ['https://data.assemblee-nationale.fr/'],
  eurodeputes: ['https://data.europarl.europa.eu/', 'https://www.hatvp.fr/'],
  europe: [europe.meta.source_url],
  aide: [recap.aide.source_url],
  marches: [URL_DECP],
  prix: [URL_DECP],
  guide: [faqChiffres.depense_publique.source_url, prelevements.source_url],
  dette: [recap.dette.source_url, 'https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr'],
  tva: [recap.etat_2026.source_url, prelevements.source_url],
  methode: [prelevements.source_url, 'https://www.cor-retraites.fr/', recap.aide.source_url],
};

/** Élément de fil d'Ariane : `item` est un objet nommé, pour que Google ne le lise pas comme « élément sans nom ». */
function elementAriane(position: number, name: string, url: string): object {
  return { '@type': 'ListItem', position, name, item: { '@type': 'WebPage', '@id': url, name } };
}

function breadcrumb(r: RouteDef, siteUrl: string): object {
  const items: object[] = [elementAriane(1, 'Accueil', `${siteUrl}/`)];
  if (r.page !== 'accueil') {
    const parent = pathOf(r.page, 'simple');
    if (r.mode === 'detaille' && parent !== r.path) {
      items.push(elementAriane(2, LABELS_ARIANE[r.page], `${siteUrl}${parent}`));
      items.push(elementAriane(3, `${LABELS_ARIANE[r.page]} (détaillé)`, `${siteUrl}${r.path}`));
    } else {
      items.push(elementAriane(2, LABELS_ARIANE[r.page], `${siteUrl}${r.path}`));
    }
  }
  return { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: items };
}

/** Retire du texte d'une réponse les liens de navigation (« Retour en haut ») que la page ajoute sous chaque section. */
export function nettoyerReponse(texte: string): string {
  return texte.replace(/\s*Retour en haut/g, '').replace(/\s+/g, ' ').trim();
}

/** Construit un bloc JSON-LD FAQPage à partir des paires question / réponse visibles sur /questions-frequentes/. */
export function faqJsonLd(items: Array<{ question: string; answer: string }>): object {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    inLanguage: 'fr-FR',
    mainEntity: items.map(({ question, answer }) => ({
      '@type': 'Question',
      name: question,
      acceptedAnswer: { '@type': 'Answer', text: nettoyerReponse(answer) },
    })),
  };
}

/** Données structurées schema.org de la page (WebSite, BreadcrumbList, Article, Dataset, WebApplication). */
export function jsonLd(r: RouteDef, siteUrl: string): object[] {
  const url = siteUrl + (r.canonical ?? r.path);
  const out: object[] = [
    {
      '@context': 'https://schema.org', '@type': 'WebSite', name: SITE, url: `${siteUrl}/`,
      inLanguage: 'fr-FR', author: AUTEUR,
      description: 'Suivre l’argent public français, chiffre par chiffre, source par source.',
    },
    breadcrumb(r, siteUrl),
  ];

  const ds = (name: string, description: string, file: string, isBasedOn: string, temporalCoverage: string, license: string) => ({
    '@context': 'https://schema.org', '@type': 'Dataset', name, description, url,
    creator: AUTEUR, license, isBasedOn, temporalCoverage, inLanguage: 'fr-FR', isAccessibleForFree: true,
    distribution: [{ '@type': 'DataDownload', encodingFormat: 'application/json', contentUrl: `${siteUrl}/${file}` }],
  });

  if (CITATIONS[r.page]) {
    out.push({
      '@context': 'https://schema.org', '@type': 'Article',
      headline: r.title.replace(/ · Où va mon argent$/, ''),
      description: r.description, url, inLanguage: 'fr-FR',
      author: AUTEUR, dateModified: DATE_MODIF,
      citation: CITATIONS[r.page],
    });
  }

  if (r.page === 'recap') {
    out.push(ds(`Prélèvements obligatoires en France (${prelevements.annee}, Insee)`,
      `Total des prélèvements obligatoires (${PO_MD} Md€, ${PO_PIB} % du PIB) par bénéficiaire et par catégorie, comptes nationaux Insee.`,
      'donnees/prelevements.json', prelevements.source_url, String(prelevements.annee), LICENCE_ETALAB));
    out.push(ds('Détenteurs de la dette négociable de l’État français (Banque de France)',
      'Répartition de la dette négociable de l’État par catégorie de détenteurs (résidents et non-résidents), jeu DET2 Banque de France.',
      'dette.json', 'https://webstat.banque-france.fr/', String(prelevements.annee), LICENCE_ETALAB));
  }
  if (r.page === 'niches') {
    out.push(ds(`Dépenses fiscales (niches fiscales) en France, PLF ${ANNEE_NICHES}`,
      `Coût budgétaire des niches fiscales (environ ${NICHES_MD} Md€ en ${ANNEE_NICHES}), principaux dispositifs et bénéficiaires, d’après le Budget vert PLF ${ANNEE_NICHES}.`,
      'donnees/niches.json', 'https://www.budget.gouv.fr/', ANNEE_NICHES, LICENCE_ETALAB));
  }
  if (r.page === 'retraites') {
    out.push(ds(`Système des retraites en France (${retraites.poids.annee}, COR, Cour des comptes, OCDE)`,
      `Dépenses de retraites (${RETRAITES_MD} Md€ en ${retraites.poids.annee}), trois lectures du solde, ratio cotisants/retraités, comparaisons OCDE et rendements boursiers historiques.`,
      'donnees/retraites.json', 'https://www.cor-retraites.fr/', String(retraites.poids.annee), LICENCE_ETALAB));
    out.push({
      '@context': 'https://schema.org', '@type': 'WebApplication',
      name: 'Simulateur pédagogique répartition et capitalisation des retraites',
      url, applicationCategory: 'FinanceApplication', operatingSystem: 'Tout navigateur web',
      inLanguage: 'fr-FR', isAccessibleForFree: true,
      offers: { '@type': 'Offer', price: 0, priceCurrency: 'EUR' }, creator: AUTEUR,
      description: 'Compare à titre pédagogique une carrière en répartition et en capitalisation sur les données historiques (COR, Shiller, barèmes officiels).',
    });
  }
  if (r.page === 'deputes') {
    out.push(ds('Députés de l’Assemblée nationale : indemnités, groupes et participation',
      'Groupes politiques, indemnité de fonction, moyens de mandat, participation aux scrutins publics et présence en commission (open data Assemblée nationale).',
      'deputes.json', 'https://data.assemblee-nationale.fr/', ANNEE_NICHES, LICENCE_ETALAB));
  }
  if (r.page === 'eurodeputes') {
    out.push(ds('Eurodéputés élus en France : moyens, votes et présence (Parlement européen)',
      'Indemnités, groupes politiques, votes par appel nominal, registre de présence et déclarations HATVP des députés européens élus en France.',
      'eurodeputes.json', 'https://data.europarl.europa.eu/', ANNEE_NICHES, 'https://creativecommons.org/licenses/by/4.0/'));
  }
  if (r.page === 'europe') {
    out.push(ds(`France et budget de l’Union européenne (${prelevements.annee}, Jaune budgétaire)`,
      `Contribution française (${EU_VERSE_MD} Md€), retours européens (${EU_RETOUR_MD} Md€) et solde net (−${EU_SOLDE_MD} Md€) par politique, d’après le Jaune budgétaire UE.`,
      'simulateur.json', europe.meta.source_url, String(prelevements.annee), LICENCE_ETALAB));
  }
  if (r.page === 'aide') {
    out.push(ds(`Aide publique au développement de la France par pays et par canal (OCDE, ${recap.aide.annee})`,
      `Versements nets d’aide publique au développement de la France en ${recap.aide.annee} par pays, région OCDE et canal (bilatéral, multilatéral, UE), extraction API SDMX OCDE.`,
      'aide-app.json', recap.aide.source_url, String(recap.aide.annee), 'https://www.oecd.org/en/about/terms-conditions.html'));
  }
  if (r.page === 'marches') {
    out.push(ds(`Marchés publics français attribués avec une seule offre (DECP ${recap.marches.annee})`,
      `Taux de marchés publics attribués avec une seule offre en ${recap.marches.annee}, par acheteur, procédure et système de publication (données DECP).`,
      'offre-unique.json', URL_DECP, String(recap.marches.annee), LICENCE_ETALAB));
  }
  if (r.page === 'prix') {
    out.push(ds('Prix unitaires de mobilier scolaire relevés dans des marchés publics',
      'Prix unitaires hors taxes de mobilier scolaire relevés dans des pièces de marchés publics françaises, avec la source et les limites de chaque ligne.',
      'prix-unitaires.json', URL_DECP, String(recap.marches.annee), LICENCE_ETALAB));
  }
  if (r.page === 'argent') {
    out.push({
      '@context': 'https://schema.org', '@type': 'WebApplication',
      name: 'Où va mon argent ? Simulateur', url,
      applicationCategory: 'FinanceApplication', operatingSystem: 'Tout navigateur web',
      inLanguage: 'fr-FR', isAccessibleForFree: true,
      offers: { '@type': 'Offer', price: 0, priceCurrency: 'EUR' }, creator: AUTEUR,
      description: `Additionne ce qu’un foyer paie à la puissance publique en ${ANNEE_NICHES} (cotisations, CSG, impôt, TVA, taxes) et répartit l’impôt selon le budget de l’État. Calcul local.`,
    });
    out.push(ds(`Budget général de l’État ${ANNEE_NICHES} et dépense publique (LFI, Insee)`,
      `Crédits de paiement ${ANNEE_NICHES} par mission du budget général (loi de finances, état B), voté/dépensé et dépense publique par fonction (Insee).`,
      'simulateur.json', 'https://www.legifrance.gouv.fr/', ANNEE_NICHES, LICENCE_ETALAB));
  }
  return out;
}
