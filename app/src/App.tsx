import { Suspense, lazy, useEffect, useRef, useState } from 'react';
import { DetailedView, MarchesView, PrixUnitairesView, SimpleView, Guide, DettePublique, Tva } from './vues';
import { Hero } from './components/Hero';
import { MonArgentView } from './components/MonArgent';
import { ContentPage } from './components/ContentPage';
import { EnSavoirPlus } from './components/EnSavoirPlus';
import { Accueil } from './components/Accueil';
import { Europe } from './components/Europe';
import { Niches } from './components/Niches';
import { Recap } from './components/Recap';
import { Retraites } from './components/Retraites';
const Deputes = lazy(() => import('./components/Deputes').then((m) => ({ default: m.Deputes })));
const Eurodeputes = lazy(() => import('./components/Eurodeputes').then((m) => ({ default: m.Eurodeputes })));
import { useSimulateur } from './hooks/useSimulateur';
import { useMonArgent } from './hooks/useMonArgent';
import { BrandMark } from './components/Brand';
import { useAide } from './hooks/useAide';
import { useMarches } from './hooks/useMarches';
import { usePrixUnitaires } from './hooks/usePrixUnitaires';
import { Tabs } from './ui';
import type { Mode, Sujet } from './lib/types';
import { useThemeMode } from './ui/theme-mode';
import { ThemeToggle } from './ui/ThemeToggle';
import { relancerImpressionTicket } from './lib/ticket-imprime';
import { impotCourant, impotMemorise, memoriserImpot } from './lib/maPart';
import { useSuiviPages } from './hooks/useSuiviPages';
import { findRoute, jsonLd, legacyHash, pathOf, type Page, type RouteDef } from './routes';

/** Menu par thème : chaque onglet ouvre la première page de son groupe. */
type Rubrique = { value: string; label: string; short: string; pages: [Page, string, string][] };
const RUBRIQUES: Rubrique[] = [
  { value: 'ticket', label: 'Le ticket de la France', short: 'Ticket', pages: [['recap', '/ticket-de-la-france/', 'Le ticket']] },
  { value: 'retraites', label: 'Retraites', short: 'Retraites', pages: [['retraites', '/retraites/', 'Retraites']] },
  { value: 'elus', label: 'Élus', short: 'Élus', pages: [['deputes', '/deputes/', 'Députés'], ['eurodeputes', '/eurodeputes/', 'Eurodéputés']] },
  { value: 'depenses', label: 'Dépenses', short: 'Dépenses', pages: [['aide', '/aide/', 'Aide à l’étranger'], ['niches', '/niches-fiscales/', 'Niches fiscales'], ['europe', '/europe/', 'Europe']] },
  { value: 'achats', label: 'Achats publics', short: 'Achats', pages: [['marches', '/marches/', 'Marchés publics'], ['prix', '/prix/', 'Prix unitaires']] },
];
const rubriqueDe = (page: Page) => RUBRIQUES.find((r) => r.pages.some(([p]) => p === page));
const MODES: { value: Mode; label: string }[] = [
  { value: 'simple', label: 'Simple' },
  { value: 'detaille', label: 'Détaillé' },
];
const PIED: [string, string][] = [
  ['/retraites/', 'Retraites'],
  ['/niches-fiscales/', 'Niches fiscales'],
  ['/europe/', 'France et Union européenne'],
  ['/aide/', 'Aide à l’étranger'],
  ['/aide/detaille/', 'Aide par pays (détaillé)'],
  ['/marches/', 'Marchés publics'],
  ['/marches/detaille/', 'Marchés publics : tableau détaillé'],
  ['/prix/', 'Prix unitaires'],
  ['/ou-vont-mes-impots/', 'Où vont mes impôts ?'],
  ['/dette-publique/', 'Dette publique'],
  ['/a-quoi-sert-la-tva/', 'À quoi sert la TVA ?'],
  ['/methode/', 'Méthode'],
  ['/methode/#mesure-d-audience-et-vie-privee', 'Vie privée et mesure d’audience'],
  ['/deputes/', 'Ce que coûte un député'],
  ['/eurodeputes/', 'Eurodéputés élus en France'],
  ['/questions-frequentes/', 'Questions fréquentes'],
  ['/donnees/', 'Données à télécharger'],
  ['/lecture-facile/', 'Facile à lire'],
  ['/accessibilite/', 'Accessibilité : partiellement conforme'],
];

const BASE = import.meta.env.BASE_URL.replace(/\/$/, '');
/** Lien interne : chemin de la table des routes → adresse réelle (avec le chemin de base). */
export const href = (path: string) => BASE + path;
const SUJETS_DONNEES = ['aide', 'marches', 'prix', 'argent'];

/** Chemin courant sans le chemin de base. */
function cheminCourant(): string {
  const p = window.location.pathname;
  return BASE && p.startsWith(BASE) ? p.slice(BASE.length) || '/' : p;
}

/** Met à jour <title>, description, canonical, Open Graph et JSON-LD (repris tels quels par le pré-rendu). */
function useHead(r: RouteDef) {
  useEffect(() => {
    const abs = __SITE_URL__ + (r.canonical ?? r.path);
    document.title = r.title;
    const meta = (attr: 'name' | 'property', key: string, content: string) => {
      let el = document.head.querySelector<HTMLMetaElement>(`meta[${attr}="${key}"]`);
      if (!el) { el = document.createElement('meta'); el.setAttribute(attr, key); document.head.appendChild(el); }
      el.content = content;
    };
    const link = (rel: string, h: string, extra?: { type?: string; hreflang?: string }) => {
      const sel = `link[rel="${rel}"]${extra?.type ? `[type="${extra.type}"]` : ''}${extra?.hreflang ? `[hreflang="${extra.hreflang}"]` : ''}`;
      let el = document.head.querySelector<HTMLLinkElement>(sel);
      if (!el) {
        el = document.createElement('link');
        el.rel = rel;
        if (extra?.type) el.type = extra.type;
        if (extra?.hreflang) el.hreflang = extra.hreflang;
        document.head.appendChild(el);
      }
      el.href = h;
    };
    meta('name', 'description', r.description);
    meta('property', 'og:title', r.title);
    meta('property', 'og:description', r.description);
    meta('property', 'og:url', abs);
    const og = `${__SITE_URL__}/${r.og ?? 'og-image.png'}`;
    meta('property', 'og:image', og);
    meta('property', 'og:image:alt', r.og ? `Ticket de caisse de la page « ${r.title.split(' · ')[0]} », avec ses chiffres principaux et sa source.` : 'Ticket de caisse « Ton ticket » : ton impôt réparti entre les missions du budget de l’État.');
    meta('name', 'twitter:title', r.title);
    meta('name', 'twitter:description', r.description);
    meta('name', 'twitter:image', og);
    meta('name', 'robots', r.page === 'introuvable' ? 'noindex' : 'index, follow');
    link('canonical', abs);
    link('describedby', `${__SITE_URL__}/llms.txt`);
    if (r.page !== 'introuvable') {
      link('alternate', `${__SITE_URL__}${r.path}index.md`, { type: 'text/markdown' });
      link('alternate', abs, { hreflang: 'fr' });
    }
    let ld = document.getElementById('ld-json');
    if (!ld) { ld = document.createElement('script'); ld.id = 'ld-json'; ld.setAttribute('type', 'application/ld+json'); document.head.appendChild(ld); }
    ld.textContent = JSON.stringify(r.page === 'introuvable' ? [] : jsonLd(r, __SITE_URL__));
  }, [r]);
}

/** Hauteur réelle de l'en-tête collant, exposée en --header-h (ancres, focus non masqué, sommaire collant). */
function useHeaderHeight(ref: React.RefObject<HTMLElement | null>) {
  useEffect(() => {
    const el = ref.current;
    if (!el) return;
    const set = () => document.documentElement.style.setProperty('--header-h', `${el.getBoundingClientRect().height}px`);
    const ro = new ResizeObserver(set);
    ro.observe(el);
    el.addEventListener('transitionend', set);
    el.addEventListener('transitionrun', set);
    return () => { ro.disconnect(); el.removeEventListener('transitionend', set); el.removeEventListener('transitionrun', set); };
  }, [ref]);
}

function useScrollState() {
  const [scrolled, setScrolled] = useState(false);
  useEffect(() => {
    const on = () => setScrolled(window.scrollY > 8);
    on();
    window.addEventListener('scroll', on, { passive: true });
    return () => window.removeEventListener('scroll', on);
  }, []);
  return scrolled;
}

/**
 * Navigation par vraies adresses (/aide, /marches/detaille…) avec l'History API.
 * Les liens restent des <a href> : un clic interne est intercepté pour éviter un rechargement complet.
 * Les ancres de section (#ukraine) et le lien d'évitement (#contenu) ne changent jamais de page.
 */
function useRoute() {
  const [path, setPath] = useState(() => {
    const ancien = legacyHash(window.location.hash);
    if (ancien) { history.replaceState(null, '', href(ancien)); return ancien; }
    return cheminCourant();
  });
  const mainRef = useRef<HTMLElement>(null);
  useEffect(() => {
    const onPop = () => setPath(cheminCourant());
    const onClick = (e: MouseEvent) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = (e.target as Element).closest?.('a');
      if (!a || a.target || a.hasAttribute('download')) return;
      const u = new URL(a.href, window.location.href);
      if (u.origin !== window.location.origin || (BASE && !u.pathname.startsWith(BASE))) return;
      const p = BASE ? u.pathname.slice(BASE.length) || '/' : u.pathname;
      if (/\.[a-z0-9]+$/i.test(p) && !p.endsWith('.html')) return; // fichier (JSON, CSV, .md, .txt)
      if (p === cheminCourant() && u.hash) return; // ancre de la page courante : comportement natif
      if (findRoute(p).page === 'introuvable') return;
      // « Ta part » suit d'une page à l'autre : le lien reprend l'impôt de la visite (le simulateur garde ses propres paramètres).
      const impot = impotMemorise();
      if (impot && !u.search && !p.startsWith('/mon-argent')) u.search = `?impot=${impot}`;
      e.preventDefault();
      history.pushState(null, '', u.pathname + u.search + u.hash);
      setPath(p);
      if (u.hash) requestAnimationFrame(() => document.getElementById(u.hash.slice(1))?.scrollIntoView());
      else {
        window.scrollTo({ top: 0 });
        // Changement de page : le focus va au contenu principal (lecteurs d'écran, clavier).
        requestAnimationFrame(() => mainRef.current?.focus({ preventScroll: true }));
      }
    };
    window.addEventListener('popstate', onPop);
    document.addEventListener('click', onClick);
    return () => { window.removeEventListener('popstate', onPop); document.removeEventListener('click', onClick); };
  }, []);
  return { route: findRoute(path), mainRef };
}

/** true dès que la clé a changé au moins une fois depuis le premier affichage (navigation interne). */
function useNavigue(cle: string): boolean {
  const [premiere] = useState(cle);
  const [navigue, setNavigue] = useState(false);
  if (!navigue && cle !== premiere) setNavigue(true);
  return navigue;
}

export default function App() {
  const { route, mainRef } = useRoute();
  useHead(route);
  useSuiviPages(route);
  // Seules les données de la page affichée sont téléchargées (offre-unique.json pèse près de 300 Ko).
  const besoin = route.data;
  const { data, error, loading } = useAide(besoin.includes('aide-app.json'));
  const { data: marches, error: errM } = useMarches(besoin.includes('offre-unique.json'));
  const { data: prix, error: errP } = usePrixUnitaires(besoin.includes('prix-unitaires.json'));
  const { data: sim, error: errS } = useSimulateur(besoin.includes('simulateur.json'));
  const argent = useMonArgent(route.page === 'argent' ? route.mode : 'simple');
  // Mémorise l'impôt de l'adresse (?impot=…) ou du simulateur pour la durée de la visite.
  useEffect(() => { impotCourant(window.location.search); }, []);
  useEffect(() => { if (argent.impot != null) memoriserImpot(argent.impot); }, [argent.impot]);
  const mode = route.mode;
  const estSujet = SUJETS_DONNEES.includes(route.page);
  const sujet = (estSujet ? route.page : 'aide') as Sujet;
  const rubrique = rubriqueDe(route.page);
  const scrolled = useScrollState();
  const headerRef = useRef<HTMLElement>(null);
  useHeaderHeight(headerRef);
  const { mode: themeMode, toggle: toggleTheme } = useThemeMode();
  // Changement de vue (navigation dans l'application) : fondu CSS court (.ui-swap). Pas au premier affichage,
  // qui a sa propre ouverture en cascade (voir « Ouverture de page » dans components.css).
  const navigue = useNavigue(`${sujet}-${mode}`);
  // L'impression du ticket ne se jouait qu'au chargement (main.tsx pose data-ticket-imprime et --deja).
  // À chaque changement de page, on les remet à zéro : le ticket de la nouvelle page s'imprime à nouveau.
  // La bascule Simple/Détaillé (même page) ne touche pas à ça, donc pas de rejeu ni d'à-coup.
  const pagePrec = useRef(route.page);
  useEffect(() => {
    if (pagePrec.current === route.page) return;
    pagePrec.current = route.page;
    relancerImpressionTicket();
  }, [route.page]);

  return (
    <>
      <a className="sr-only" href="#contenu">Aller au contenu</a>
      <header ref={headerRef} className="ui-header" data-scrolled={scrolled}>
        <div className="ui-container ui-header__row">
          <a className="ui-brand" href={href('/')} aria-label="Où va mon argent, accueil">
            <BrandMark />
            <span>Où va <em>mon argent</em></span>
          </a>
          <nav aria-label="Sujets" className="app-nav">
            <Tabs items={RUBRIQUES} value={rubrique?.value ?? ''} label="Sujets" dataAttr="data-sujet" hrefOf={(v) => href(RUBRIQUES.find((r) => r.value === v)!.pages[0][1])} />
          </nav>
          <a
            className="ui-btn ui-btn--primary app-sim-link"
            href={href(pathOf('argent'))}
            aria-current={route.page === 'argent' ? 'page' : undefined}
            data-lien-simulateur
          >
            Calculer ma part
          </a>
          <div className="app-controls">
            {estSujet && (
              <nav className="app-mode" aria-label="Mode d’affichage">
                <Tabs items={MODES} value={mode} label="Mode d’affichage" variant="brand" dataAttr="data-mode-btn" hrefOf={(m) => href(pathOf(sujet, m))} />
              </nav>
            )}
            <ThemeToggle mode={themeMode} onToggle={toggleTheme} />
          </div>
        </div>
      </header>

      <main id="contenu" ref={mainRef} tabIndex={-1} data-density={mode === 'detaille' ? 'compact' : 'comfortable'}>
        {rubrique && rubrique.pages.length > 1 && (
          <nav className="ui-container app-sous-nav" aria-label={`Rubrique ${rubrique.label}`}>
            <ul>
              {rubrique.pages.map(([p, chemin, libelle]) => (
                <li key={p}><a href={href(chemin)} aria-current={route.page === p ? 'page' : undefined}>{libelle}</a></li>
              ))}
            </ul>
          </nav>
        )}
        {estSujet ? (
          <>
            <section className={`ui-hero${mode === 'detaille' ? ' ui-hero--compact' : ''}`}>
              <div className="ui-container">
                <Hero sujet={sujet} mode={mode} aide={data} marches={marches} prix={prix} sim={sim} argent={argent} onGoArgent={() => {}} />
              </div>
            </section>
            <div className="ui-container">
              {sujet === 'aide' && loading && <div className="ui-skeleton" style={{ height: 420 }} aria-label="Chargement des données" />}
              {sujet === 'aide' && error && <p className="ui-card ui-error">Impossible de charger aide-app.json ({error}).</p>}
              {sujet === 'marches' && errM && <p className="ui-card ui-error">Impossible de charger offre-unique.json ({errM}).</p>}
              {sujet === 'argent' && errS && <p className="ui-card ui-error">Impossible de charger simulateur.json ({errS}).</p>}
              {sujet === 'prix' && errP && <p className="ui-card ui-error">Impossible de charger prix-unitaires.json ({errP}).</p>}
              <div key={`${sujet}-${mode}`} className={navigue ? 'ui-swap' : undefined}>
                  <Suspense fallback={<div className="ui-skeleton" style={{ height: 420 }} aria-label="Chargement de la vue" />}>
                  {sujet === 'argent' && sim && <MonArgentView sim={sim} argent={argent} mode={mode} />}
                  {sujet === 'prix' && prix && <PrixUnitairesView data={prix} mode={mode} />}
                  {sujet === 'marches' && marches && <MarchesView data={marches} mode={mode} />}
                  {sujet === 'aide' && data && (mode === 'simple' ? <SimpleView data={data} /> : <DetailedView data={data} />)}
                  </Suspense>
              </div>
            </div>
          </>
        ) : (
          route.page === 'accueil' ? <Accueil sim={sim} /> : route.page === 'europe' ? <Europe sim={sim} /> : route.page === 'recap' ? <Recap sim={sim} argent={argent} /> : route.page === 'niches' ? <Niches /> : route.page === 'retraites' ? <Retraites /> : route.page === 'deputes' ? <Suspense fallback={<div className="ui-container"><div className="ui-skeleton" style={{ height: 520 }} aria-label="Chargement de la page" /></div>}><Deputes /></Suspense> : route.page === 'eurodeputes' ? <Suspense fallback={<div className="ui-container"><div className="ui-skeleton" style={{ height: 520 }} aria-label="Chargement de la page" /></div>}><Eurodeputes /></Suspense> : route.page === 'guide' || route.page === 'dette' || route.page === 'tva' ? <Suspense fallback={<div className="ui-container"><div className="ui-skeleton" style={{ height: 520 }} aria-label="Chargement de la page" /></div>}>{route.page === 'guide' ? <Guide sim={sim} /> : route.page === 'dette' ? <DettePublique /> : <Tva />}</Suspense> : <ContentPage page={route.page} />
        )}
        <EnSavoirPlus page={route.page} />
      </main>

      <footer className="ui-footer">
        <div className="ui-container ui-footer__grid">
          <div>
            <a className="ui-brand" href={href('/')}><BrandMark /><span>Où va <em>mon argent</em></span></a>
            <p style={{ marginTop: 'var(--sp-3)' }}>Suivre l’argent public, chiffre par chiffre, source par source.</p>
            <nav aria-label="Pages d’information">
              <ul className="ui-footer__links">
                {PIED.map(([p, l]) => <li key={p}><a href={href(p)} aria-current={route.path === p ? 'page' : undefined}>{l}</a></li>)}
              </ul>
            </nav>
          </div>
          <div>
            <h2 className="ui-footer__title">Sources</h2>
            <p>Loi de finances 2026 (état B), barème de l’impôt sur le revenu 2026, INSEE (population), BCE (taux de change), OCDE (aide au développement, base DAC2A, en millions de dollars), données essentielles de la commande publique (DECP), pièces de marchés publiées par les acheteurs, Jaune budgétaire PLF 2027 (relations financières avec l’UE).</p>
          </div>
          <div>
            <h2 className="ui-footer__title">Principe</h2>
            <p>Aucun chiffre inventé : chaque donnée vient d’un fichier du projet, avec sa fiabilité et ses limites.</p>
            <p><a href="https://github.com/BonelliNathan/ou-va-mon-argent">Code source et méthode sur GitHub</a></p>
          </div>
        </div>
      </footer>
    </>
  );
}
