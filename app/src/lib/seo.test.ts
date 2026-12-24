// Garde-fous SEO : titres et descriptions orientés requêtes, pied de page qui maille les pages encore peu liées, pas de JSON-LD FAQPage.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, it } from 'node:test';
import { ROUTES, indexable } from '../routes.ts';

const lire = (rel: string) => fs.readFileSync(path.resolve(import.meta.dirname, rel), 'utf8');
const route = (chemin: string) => {
  const r = ROUTES.find((x) => x.path === chemin);
  assert.ok(r, chemin);
  return r;
};

/** Pages que Google ne connaissait pas encore (Search Console, 14–20 décembre 2026). */
const PAGES_PEU_LIEES = [
  '/retraites/', '/niches-fiscales/', '/prix/', '/europe/', '/eurodeputes/', '/aide/', '/aide/detaille/',
  '/marches/', '/marches/detaille/', '/methode/', '/donnees/', '/accessibilite/', '/lecture-facile/',
];

describe('titres et descriptions SEO', () => {
  it('cible « salaire d’un député » avec les montants officiels 2026 sur /deputes/', () => {
    const r = route('/deputes/');
    assert.match(r.title, /^Salaire d’un député 2026 : 7 637 € brut/);
    assert.match(r.description, /^Salaire d’un député français en 2026 : 7 637,39 € brut \(5 953,34 € net\/mois\)/);
    assert.match(r.description, /7 238 € de frais/);
    assert.match(r.description, /11 463 € de collaborateurs/);
  });

  it('répond à « où vont mes impôts » avec les parts publiques et le déficit 2026 sur /ou-vont-mes-impots/', () => {
    const r = route('/ou-vont-mes-impots/');
    assert.match(r.title, /^Où vont mes impôts en 2026 \?/);
    assert.match(r.description, /^À quoi servent mes impôts \?/);
    assert.match(r.description, /42 % social, 16 % santé, 9 % école/);
    assert.match(r.description, /Budget État 2026 : 134,6 Md€ de déficit/);
  });

  it('garde « Où va mon argent » en tête du titre de l’accueil', () => {
    assert.match(route('/').title, /^Où va mon argent \?/);
  });

  it('garde « Où va mon argent » dans chaque titre et des descriptions uniques', () => {
    const descriptions = new Set<string>();
    for (const r of ROUTES) {
      assert.ok(r.title.includes('Où va mon argent'), r.path);
      assert.ok(!descriptions.has(r.description), `description en double : ${r.path}`);
      descriptions.add(r.description);
    }
  });
});

describe('maillage interne et indexation des pages peu liées', () => {
  const app = lire('../App.tsx');
  const debut = app.indexOf('const PIED');
  const pied = app.slice(debut, app.indexOf('];', debut));

  it('liste les 13 pages dans le pied de page, présent sur toutes les pages', () => {
    for (const chemin of PAGES_PEU_LIEES) {
      assert.ok(pied.includes(`['${chemin}',`), `pied de page sans lien vers ${chemin}`);
    }
  });

  it('garde ces 13 pages indexables, donc dans le sitemap', () => {
    for (const chemin of PAGES_PEU_LIEES) assert.ok(indexable(route(chemin)), `${chemin} non indexable`);
  });

  it('ne touche pas au menu : 5 rubriques au maximum', () => {
    const rubriques = app.slice(app.indexOf('const RUBRIQUES'), app.indexOf('const rubriqueDe'));
    assert.ok((rubriques.match(/value: '/g) ?? []).length <= 5);
  });
});

describe('données structurées et llms.txt', () => {
  it('n’injecte plus de JSON-LD FAQPage au pré-rendu', () => {
    assert.ok(!lire('../../scripts/prerender.mjs').includes('faqJsonLd'));
  });

  it('fait pointer llms.txt vers les adresses canoniques des pages', () => {
    assert.ok(!lire('../../scripts/prerender.mjs').includes('index.md) :'));
  });
});
