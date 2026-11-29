---
title: "Étiquetage morpho-syntaxique"
description: "La grammaire de Renouvier (pronoms, négations, connecteurs, temps), comptée à découvert, et ce qu'elle date."
---

# Étiquetage morpho-syntaxique

Étiqueter un texte, c'est écrire sous chaque mot sa nature (pronom, préposition, verbe à l'imparfait). Les étiqueteurs automatiques le font par apprentissage statistique, avec un taux d'erreur mesurable en moyenne mais impossible à localiser mot par mot. Cette page fait le choix inverse : **n'étiqueter que ce qui est sûr, et publier chaque règle.** Elle recourt aux classes grammaticales fermées (on peut lister *tous* les déterminants du français), aux désinences verbales sans ambiguïté et à des dictionnaires de décision établis mot par mot. La couverture est de 59 % des mots du corpus ; le reste est laissé sans étiquette plutôt qu'étiqueté au risque d'erreur.

Le corpus, celui de la page [Lexicométrie](/recherche/linguistique/lexicometrie/), réunit les **Essais** de 1875, l'**Esquisse** de 1885-1886 et **Le Personnalisme** de 1903, avec le tome révisé de 1892 pour point de contrôle. On compte ici non plus les mots pleins, mais la grammaire (pronoms, négations, connecteurs, temps), soit la couche de la langue qu'un auteur surveille le moins, et qui a beaucoup à dire. **Ouvrir un pli ne fait rien disparaître.**

<div class="dp" id="dp">
<style>
/* ===================== LE DÉPLIANT — feuille de style locale =====================
   Sélecteurs préfixés par #dp : le dépliant l’emporte sur le style natif des details de
   Material sans recourir à !important, et n'affecte aucune autre page du site.
   ================================================================================= */

/* --- Remise à zéro du details de Material --- */
#dp details {
  display: block; margin: 0; padding: 0; border: 0; border-radius: 0;
  background: none; box-shadow: none; font-size: inherit;
}
#dp summary {
  display: block; margin: 0; padding: 0; border: 0; border-radius: 0;
  background: none; box-shadow: none; font-size: inherit; font-weight: inherit;
  list-style: none; cursor: pointer;
}
#dp summary::-webkit-details-marker { display: none; }

#dp {
  /* Le dépliant emprunte ses couleurs au thème du site : il vit en clair comme en sombre. */
  --dp-fg:      var(--md-typeset-color, #1c1c1c);
  --dp-bg:      var(--md-default-bg-color, #ffffff);
  --dp-accent:  var(--md-accent-fg-color, #37474f);
  --dp-muted:   var(--md-default-fg-color--light, rgba(0,0,0,.54));
  --dp-rule:    var(--md-default-fg-color--lighter, rgba(0,0,0,.24));
  --dp-faint:   var(--md-default-fg-color--lightest, rgba(0,0,0,.06));
  --dp-serif:   "Iowan Old Style", "Palatino Linotype", Palatino, "Book Antiqua", Georgia, "Times New Roman", serif;
  --dp-sans:    var(--md-text-font-family, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif);
  --dp-pas:     1.1rem;
  font-family: var(--dp-sans);
  color: var(--dp-fg);
  line-height: 1.62;
  margin: 2.2rem 0 3rem;
}
#dp *, #dp *::before, #dp *::after { box-sizing: border-box; }

/* --- Barre d'outils --- */
#dp .dp-outils {
  position: sticky; top: 0; z-index: 5;
  display: flex; flex-wrap: wrap; align-items: center; gap: .45rem;
  padding: .5rem 0 .55rem; margin-bottom: 1.3rem;
  border-bottom: 1px solid var(--dp-rule); background: var(--dp-bg);
}
#dp .dp-bouton {
  font: inherit; font-size: .7rem; letter-spacing: .04em;
  padding: .28rem .68rem; cursor: pointer;
  color: var(--dp-fg); background: none;
  border: 1px solid var(--dp-rule); border-radius: 2px;
}
#dp .dp-bouton:hover { border-color: var(--dp-accent); color: var(--dp-accent); }
#dp .dp-bouton:focus-visible { outline: 2px solid var(--dp-accent); outline-offset: 2px; }
#dp .dp-compteur {
  margin-left: auto; font-size: .68rem; color: var(--dp-muted);
  font-variant-numeric: tabular-nums; letter-spacing: .02em;
}

/* --- Le pli --- */
#dp .dp-pli { display: block; margin: .05rem 0; }
#dp .dp-pli + .dp-pli { margin-top: .2rem; }
#dp .dp-titre { display: flex; align-items: baseline; gap: .5rem; padding: .34rem 0; border-radius: 2px; }
#dp .dp-titre:hover .dp-texte { color: var(--dp-accent); }
#dp .dp-titre:focus-visible { outline: 2px solid var(--dp-accent); outline-offset: 2px; }

/* Le chevron du pli */
#dp .dp-titre::before {
  content: ""; flex: 0 0 auto; position: relative; top: -.14em;
  width: .32em; height: .32em;
  border-right: 1.5px solid var(--dp-muted); border-bottom: 1.5px solid var(--dp-muted);
  border-top: 0; border-left: 0; background: none;
  transform: rotate(-45deg); transform-origin: center;
  transition: transform .18s ease, border-color .18s ease;
}
#dp .dp-pli[open] > .dp-titre::before { transform: rotate(45deg); border-color: var(--dp-accent); }
#dp .dp-titre:hover::before { border-color: var(--dp-accent); }
#dp .dp-texte { font-weight: 600; transition: color .15s ease; }

/* La marque de lecture : pleine tant que le pli n'a jamais été ouvert, creuse ensuite.
   C'est la mémoire du parcours : d'un coup d'œil, on voit ce qu'on n'a pas encore vu. */
#dp .dp-titre::after {
  content: ""; flex: 0 0 auto; margin-left: auto; align-self: center;
  width: .4em; height: .4em; border-radius: 50%;
  background: var(--dp-accent); opacity: .5; border: 0;
  transition: background .2s ease, box-shadow .2s ease, opacity .2s ease;
}
#dp .dp-pli.dp-vu > .dp-titre::after {
  background: transparent; box-shadow: inset 0 0 0 1px var(--dp-rule); opacity: 1;
}

/* Le corps : chaque niveau ajoute un filet à gauche. Les filets s'empilent comme
   les plis d'un papier qu'on ouvre : la profondeur se compte à l'œil. */
#dp .dp-corps {
  margin: .05rem 0 .5rem .16rem;
  padding: .15rem 0 .15rem var(--dp-pas);
  border-left: 1px solid var(--dp-rule);
}
#dp .dp-pli[open] > .dp-corps { animation: dp-ouvre .22s ease both; }
@keyframes dp-ouvre { from { opacity: 0; transform: translateY(-2px); } to { opacity: 1; transform: none; } }
#dp .dp-corps > p { margin: .5rem 0; }
#dp .dp-corps > p:first-child { margin-top: .2rem; }

/* --- Rangs : le rang encode la nature du pli, il ne le décore pas --- */
#dp .dp-rang {
  flex: 0 0 auto; min-width: 5.4rem;
  font-size: .61rem; letter-spacing: .11em; text-transform: uppercase;
  color: var(--dp-muted); font-weight: 500; white-space: nowrap;
}
@media (max-width: 44rem) { #dp .dp-rang { min-width: 0; } }

/* Le titre du livre : trois mots empilés, en sérif, comme une page de titre de 1854.
   Ce sont les mots de Renouvier — ils prennent donc sa voix. */
#dp .dp-pli[data-rang="titre"] > .dp-titre .dp-texte {
  font-family: var(--dp-serif); font-size: 1.35rem; font-weight: 400; letter-spacing: .01em;
}
#dp .dp-pli[data-rang="titre"] > .dp-titre { padding: .1rem 0; }
#dp .dp-pli[data-rang="titre"] > .dp-titre .dp-rang { display: none; }
#dp .dp-pli[data-rang="titre"] > .dp-titre::before { top: -.3em; }
#dp .dp-pli[data-rang="titre"]:first-of-type { margin-top: .3rem; }
#dp .dp-pli[data-rang="titre"] + .dp-pli[data-rang="titre"] { margin-top: -.1rem; }
#dp .dp-pli[data-rang="titre"] > .dp-corps { margin-top: .3rem; margin-bottom: .9rem; }
#dp .dp-pli[data-rang="essai"] > .dp-titre .dp-texte { font-size: 1.05rem; }
#dp .dp-pli[data-rang="essai"] > .dp-corps { border-left-color: var(--dp-accent); }

/* --- La voix de Renouvier ---
   Sérif : Renouvier parle. Sans sérif : on parle de lui. La typographie dit qui parle. */
#dp .dp-cite {
  font-family: var(--dp-serif); font-size: .95rem; line-height: 1.72;
  margin: .75rem 0; padding: .5rem 0 .5rem .9rem;
  border-left: 2px solid var(--dp-rule); color: var(--dp-fg);
}
#dp .dp-cite p { margin: .5rem 0; }
#dp .dp-cite p:first-child { margin-top: 0; }
#dp .dp-cite p:last-child { margin-bottom: 0; }
#dp .dp-source {
  display: block; margin-top: .45rem; font-family: var(--dp-sans);
  font-size: .66rem; letter-spacing: .04em; color: var(--dp-muted); font-style: normal;
}

/* --- Les encarts didactiques --- */
#dp .dp-note {
  margin: .8rem 0; padding: .65rem .85rem;
  background: var(--dp-faint); border-radius: 2px;
  font-size: .87rem; line-height: 1.58;
}
#dp .dp-note p { margin: .4rem 0; }
#dp .dp-note p:first-of-type { margin-top: 0; }
#dp .dp-note p:last-child { margin-bottom: 0; }
#dp .dp-etiquette {
  display: block; margin-bottom: .32rem;
  font-size: .61rem; letter-spacing: .13em; text-transform: uppercase;
  font-weight: 700; color: var(--dp-accent);
}
#dp .dp-note--cle { box-shadow: inset 2px 0 0 var(--dp-accent); }

/* --- La charnière : la forme de toute catégorie ---
   Chaque catégorie de Renouvier a la même forme : deux contraires, et leur synthèse.
   C'est une machine. La montrer, c'est expliquer neuf chapitres d'un coup. */
#dp .dp-machine { margin: 1rem 0; display: grid; gap: .4rem; }
#dp .dp-charniere {
  display: grid; grid-template-columns: 1fr auto 1fr auto 1.05fr;
  align-items: center; gap: .45rem; padding: .48rem .7rem;
  border: 1px solid var(--dp-rule); border-radius: 2px; font-size: .82rem;
}
#dp .dp-terme { text-align: center; font-family: var(--dp-serif); }
#dp .dp-op { color: var(--dp-muted); font-size: .82em; text-align: center; }
#dp .dp-synthese { text-align: center; font-family: var(--dp-serif); font-weight: 700; color: var(--dp-accent); }
#dp .dp-nom { font-size: .61rem; letter-spacing: .1em; text-transform: uppercase; color: var(--dp-muted); text-align: right; }
@media (max-width: 44rem) {
  #dp .dp-charniere { grid-template-columns: 1fr auto 1fr; row-gap: .25rem; }
  #dp .dp-charniere .dp-op--fleche { display: none; }
  #dp .dp-synthese, #dp .dp-nom { grid-column: 1 / -1; text-align: center; }
  #dp .dp-synthese::before { content: "↓ "; color: var(--dp-muted); font-weight: 400; }
  #dp .dp-nom { order: -1; text-align: center; margin-bottom: .15rem; }
}

/* --- Le miroir III / IV --- */
#dp .dp-cadre { overflow-x: auto; margin: .85rem 0; -webkit-overflow-scrolling: touch; }
#dp .dp-miroir { width: 100%; min-width: 30rem; border-collapse: collapse; font-size: .79rem; display: table; }
#dp .dp-miroir th, #dp .dp-miroir td {
  padding: .38rem .5rem; text-align: left; vertical-align: top;
  border-bottom: 1px solid var(--dp-faint);
}
#dp .dp-miroir th {
  font-size: .61rem; letter-spacing: .09em; text-transform: uppercase;
  color: var(--dp-muted); font-weight: 600; border-bottom-color: var(--dp-rule);
}
#dp .dp-miroir td:first-child { font-family: var(--dp-serif); font-weight: 700; white-space: nowrap; }
#dp .dp-ch { font-size: .68rem; color: var(--dp-muted); letter-spacing: .03em; white-space: nowrap; }

/* --- La thèse : mise en avant, mais en linéale. C'est un commentaire, pas Renouvier. --- */
#dp .dp-these {
  font-size: 1.02rem; line-height: 1.55; font-weight: 500;
  margin: .4rem 0 1.3rem; padding: .6rem 0 .6rem .9rem;
  border-left: 2px solid var(--dp-accent);
}

/* --- Divers --- */
#dp .dp-chapo { font-size: .84rem; color: var(--dp-muted); margin: .1rem 0 .65rem; }
#dp .dp-epigraphe {
  font-family: var(--dp-serif); font-size: .76rem; letter-spacing: .06em;
  text-transform: uppercase; color: var(--dp-accent); margin: .25rem 0 .75rem;
}
#dp .dp-liste { margin: .55rem 0; padding-left: 1.05rem; }
#dp .dp-liste li { margin: .28rem 0; }
#dp .dp-legende {
  display: flex; flex-wrap: wrap; gap: 1rem;
  font-size: .68rem; color: var(--dp-muted);
  margin-top: 1.6rem; padding-top: .8rem; border-top: 1px solid var(--dp-faint);
}
#dp .dp-puce { display: inline-block; width: .4em; height: .4em; border-radius: 50%; background: var(--dp-accent); opacity: .5; margin-right: .35em; vertical-align: middle; }
#dp .dp-puce--vue { background: transparent; box-shadow: inset 0 0 0 1px var(--dp-rule); opacity: 1; }

@media (prefers-reduced-motion: reduce) {
  #dp *, #dp *::before, #dp *::after { animation: none !important; transition: none !important; }
}
/* --- Le double miroir : le même outil sur le monde, puis sur l'homme.
   À gauche il échoue (gris), à droite il réussit (accent). La couleur porte l'argument. --- */
#dp .dp-double td.dp-non { color: var(--dp-muted); }
#dp .dp-double td.dp-oui { color: var(--dp-accent); font-weight: 600; font-family: var(--dp-serif); }
#dp .dp-double th.dp-tete-non, #dp .dp-double th.dp-tete-oui { text-align: left; }
#dp .dp-double th.dp-tete-oui { color: var(--dp-accent); }

/* --- L'escalier des formulaires : quatre marches, un pli à chaque charnière --- */
#dp .dp-escalier { margin: 1rem 0; display: grid; gap: .3rem; }
#dp .dp-marche {
  display: grid; grid-template-columns: 4.6rem 1fr; gap: .7rem; align-items: baseline;
  padding: .45rem .7rem; border-left: 2px solid var(--dp-rule); font-size: .84rem;
}
#dp .dp-marche--pli {
  border-left-color: var(--dp-accent); background: var(--dp-faint);
  font-family: var(--dp-serif); font-size: .8rem;
}
#dp .dp-marche-num { font-size: .61rem; letter-spacing: .1em; text-transform: uppercase; color: var(--dp-muted); }
#dp .dp-marche--pli .dp-marche-num { color: var(--dp-accent); font-family: var(--dp-sans); }
@media (max-width: 44rem) {
  #dp .dp-marche { grid-template-columns: 1fr; gap: .15rem; }
}
/* --- L'appareil critique ---
   Deux états d'une même phrase, l'un sous l'autre, la variante seule en relief.
   C'est la figure de cette page : tout le reste du texte est identique, et c'est
   précisément ce qui rend le mot changé lisible. */
#dp .dp-variante {
  margin: 1rem 0; border: 1px solid var(--dp-rule); border-radius: 2px; overflow: hidden;
}
#dp .dp-var-ligne {
  display: grid; grid-template-columns: 3.2rem 1fr; gap: .7rem; align-items: baseline;
  padding: .6rem .8rem; font-family: var(--dp-serif); font-size: .92rem; line-height: 1.55;
}
#dp .dp-var-ligne + .dp-var-ligne { border-top: 1px solid var(--dp-faint); }
#dp .dp-var-an {
  font-family: var(--dp-sans); font-size: .63rem; letter-spacing: .09em;
  color: var(--dp-muted); font-variant-numeric: tabular-nums; white-space: nowrap;
}
#dp .dp-var-ligne--neuf { background: var(--dp-faint); }
#dp .dp-var-ligne--neuf .dp-var-an { color: var(--dp-accent); font-weight: 700; }
#dp .dp-avant { text-decoration: line-through; text-decoration-thickness: 1px; opacity: .55; }
#dp .dp-apres { color: var(--dp-accent); font-weight: 700; }
#dp .dp-ajout {
  color: var(--dp-accent); box-shadow: inset 0 -.5em 0 -.1em var(--dp-faint);
}
@media (max-width: 44rem) {
  #dp .dp-var-ligne { grid-template-columns: 1fr; gap: .1rem; }
}

/* --- La balance : ce qui entre, ce qui sort, ce qui ne bouge pas --- */
#dp .dp-balance { display: grid; gap: .35rem; margin: 1rem 0; }
#dp .dp-poste {
  display: grid; grid-template-columns: 1.5rem 1fr; gap: .6rem; align-items: baseline;
  padding: .42rem .7rem; border-left: 2px solid var(--dp-rule); font-size: .85rem;
}
#dp .dp-poste--plus { border-left-color: var(--dp-accent); }
#dp .dp-poste--socle { border-left-style: dotted; }
#dp .dp-signe { font-family: var(--dp-serif); font-weight: 700; text-align: center; color: var(--dp-muted); }
#dp .dp-poste--plus .dp-signe { color: var(--dp-accent); }
#dp .dp-renvoi { margin: .95rem 0 0; font-size: .8rem; color: var(--dp-muted); }
#dp .dp-renvoi a { color: var(--dp-accent); }

/* --- tableaux de chiffres (ajout lexicométrie) --- */
#dp table.dp-tab{border-collapse:collapse;margin:.9rem 0;font-size:.86em;line-height:1.45;width:auto}
#dp table.dp-tab th,#dp table.dp-tab td{border:1px solid var(--md-default-fg-color--lightest);padding:.28rem .6rem;text-align:right;font-variant-numeric:tabular-nums}
#dp table.dp-tab th:first-child,#dp table.dp-tab td:first-child{text-align:left;font-style:normal}
#dp table.dp-tab thead th{background:var(--md-code-bg-color);font-weight:600}
#dp table.dp-tab td.dp-t92{color:var(--dp-muted);font-style:italic}
</style>
<div class="dp-outils">
<button class="dp-bouton" type="button" data-dp="tout">Tout déplier</button>
<button class="dp-bouton" type="button" data-dp="rien">Tout replier</button>
<button class="dp-bouton" type="button" data-dp="neufs">Aller au premier pli non ouvert</button>
<span class="dp-compteur" id="dp-compteur" aria-live="polite"></span>
</div>

<details class="dp-pli" data-rang="protocole">
<summary class="dp-titre"><span class="dp-rang">la règle du jeu</span><span class="dp-texte">Étiqueter à découvert</span></summary>
<div class="dp-corps">
<p>On n'emploie que trois familles d'étiquettes, correspondant à trois degrés de certitude.</p>
<p><strong>Les classes fermées.</strong> Déterminants, pronoms, prépositions, conjonctions, négations et formes conjuguées d'<em>être</em> et d'<em>avoir</em> forment des listes finies, connues en entier. Un mot y figure ou n'y figure pas ; l'appartenance à la classe est sûre, même quand la fonction exacte (<em>le</em> article ou pronom, <em>que</em> relatif ou conjonction) ne l'est pas. Elles couvrent à elles seules plus de la moitié de tout texte français.</p>
<p><strong>Les désinences sans ambiguïté.</strong> Une forme en <em>-erait</em> est un conditionnel ; une forme en <em>-ait</em> ou <em>-aient</em> hors conditionnel, un imparfait ; une forme en <em>-èrent</em>, un passé simple. Ces règles valent <em>sauf exceptions, toutes listées</em>, car le français tend des pièges. Ainsi, <em>fait</em>, <em>sait</em> et <em>parfait</em> ne sont pas des imparfaits ; <em>diffèrent</em> et <em>considèrent</em> sont des présents, non des passés simples ; ni <em>vrai</em> ni <em>considérons</em> ne sont des futurs ; <em>considérait</em> (imparfait de <em>considérer</em>) se distingue de <em>considérerait</em> (conditionnel) par une seule syllabe. Chaque piège rencontré dans le corpus a été tranché individuellement. Les principales décisions figurent au dernier pli, leur intégralité (dictionnaires et programme) dans la page <a href="/recherche/linguistique/methode/">Méthode et reproductibilité</a>.</p>
<p><strong>Les adverbes en <em>-ment</em>.</strong> <em>Nécessairement</em> est un adverbe, <em>mouvement</em> un nom, <em>forment</em> un verbe, et aucune règle mécanique ne les départage tous. Les terminaisons sûres (<em>-quement</em>, <em>-ellement</em>, <em>-amment</em>…) sont traitées par règle, le reste mot par mot. Le résidu non classé compte 918 occurrences sur plus d'un million, soit moins d'un mot sur mille.</p>
<table class="dp-tab">
<thead><tr><th>strate</th><th>mots étiquetés</th></tr></thead>
<tbody>
<tr><td>1875</td><td>59,1 %</td></tr>
<tr><td>1885-1886</td><td>59,3 %</td></tr>
<tr><td>1903</td><td>58,3 %</td></tr>
<tr><td class="dp-t92"><em>1892</em></td><td class="dp-t92">58,4 %</td></tr>
</tbody>
</table>
<p>Les 41 % restants (l'essentiel des noms, adjectifs et verbes au présent) demeurent volontairement sans étiquette. On perd en couverture ce qu'on gagne en certitude. Chaque chiffre des plis suivants est ainsi vérifiable à la main.</p>
</div>
</details>

<details class="dp-pli" data-rang="voix">
<summary class="dp-titre"><span class="dp-rang">le paradoxe</span><span class="dp-texte">Le « je » s'efface dans <em>Le Personnalisme</em></span></summary>
<div class="dp-corps">
<p>Les fréquences des pronoms personnels pour 10 000 mots, mesure la plus simple de l'appareil, livrent le résultat le plus étonnant de toute l'étude.</p>
<table class="dp-tab">
<thead><tr><th>pronom</th><th>1875</th><th>1886</th><th>1903</th><th>1892</th></tr></thead>
<tbody>
<tr><td><strong>je, j'</strong></td><td><strong>53,6</strong></td><td><strong>27,2</strong></td><td><strong>5,4</strong></td><td class="dp-t92">19,7</td></tr>
<tr><td>me, m', moi</td><td>21,2</td><td>10,6</td><td>4,9</td><td class="dp-t92">7,0</td></tr>
<tr><td>nous</td><td>66,4</td><td>47,0</td><td>65,8</td><td class="dp-t92">52,1</td></tr>
<tr><td>on</td><td>71,7</td><td>65,3</td><td>44,1</td><td class="dp-t92">72,3</td></tr>
<tr><td>il, ils</td><td>127,9</td><td>136,3</td><td>118,0</td><td class="dp-t92">109,7</td></tr>
</tbody>
</table>
<p>D'un livre à l'autre, le <em>je</em> est divisé par dix. L'auteur des <em>Essais</em> parle en son nom à chaque page, qu'il expose, maintienne ou réponde :</p>
<div class="dp-cite">
<p>Il est vrai que je ne comprends la loi de finalité que sous condition d'une conscience posée, apte à poursuivre un but.</p>
<span class="dp-source">Deuxième Essai, t. III, p. 247</span>
</div>
<p>L'auteur du <em>Personnalisme</em> a presque cessé de dire <em>je</em>. Sa phrase type est impersonnelle, à sujet abstrait :</p>
<div class="dp-cite">
<p>La justice subjective comporte donc une limitation mutuelle des actes des agents moraux.</p>
<span class="dp-source">Le Personnalisme, p. 36</span>
</div>
<p>Le paradoxe est que la doctrine prend le nom de la <em>personne</em> au moment précis où la première personne quitte la prose. Il se dissout si l'on distingue deux choses que le mot <em>personnel</em> confond, la thèse et le ton. La thèse (toute vérité est affirmée par quelqu'un) n'a jamais été aussi ferme ; le ton n'a plus besoin de la porter, car elle est portée par le système entier. Le <em>je</em> des <em>Essais</em> était un instrument de combat ; le combat gagné, l'instrument se range. Reste le <em>nous</em> de méthode, qui fléchit dans l'Esquisse mais retrouve en 1903 son niveau de 1875 (66,4 → 47,0 → 65,8). Pronom de l'auteur et de son lecteur marchant ensemble, il était constitutif et demeure.</p>
</div>
</details>

<details class="dp-pli" data-rang="négation">
<summary class="dp-titre"><span class="dp-rang">l'archaïsme tenu</span><span class="dp-texte">Point ou pas</span></summary>
<div class="dp-corps">
<p>Le français du XIXᵉ siècle connaît deux négations pleines, la moderne <em>ne… pas</em> et l'ancienne <em>ne… point</em>, déjà littéraire. Suivent la part de <em>point</em> parmi les deux et la densité totale de la négation.</p>
<table class="dp-tab">
<thead><tr><th>strate</th><th>ne… pas</th><th>ne… point</th><th>part de <em>point</em></th><th><em>ne</em> pour 10 000 mots</th></tr></thead>
<tbody>
<tr><td>1875</td><td>2 613</td><td>554</td><td><strong>17,5 %</strong></td><td>163</td></tr>
<tr><td>1885-1886</td><td>2 286</td><td>329</td><td>12,6 %</td><td>136</td></tr>
<tr><td>1903</td><td>951</td><td>143</td><td>13,1 %</td><td>135</td></tr>
<tr><td class="dp-t92"><em>1892</em></td><td class="dp-t92">499</td><td class="dp-t92">86</td><td class="dp-t92">14,7 %</td><td class="dp-t92">138</td></tr>
</tbody>
</table>
<p>Deux faits ressortent. D'abord, <em>point</em> recule après les <em>Essais</em> sans disparaître et se stabilise jusqu'au bout autour d'une négation sur huit, signe que l'élégance d'époque est tenue, non abandonnée. Il figure encore en 1903 :</p>
<div class="dp-cite">
<p>Elle n'est pas positivement logique, et c'est pour cette raison qu'on ne voit point le devoir figurer dans les tables de catégories.</p>
<span class="dp-source">Le Personnalisme, p. 47</span>
</div>
<p>Les deux négations cohabitent ici dans la même phrase, <em>pas</em> pour le constat, <em>point</em> pour la pointe. Ensuite, la densité globale montre que les <em>Essais</em> nient davantage (163 <em>ne</em> pour 10 000 mots, contre 135-136 par la suite). Un traité polémique se construit par opposition, contre Hume, contre Hegel, contre l'infini actuel ; la prose tardive expose plus qu'elle ne réfute, et sa grammaire en porte la trace.</p>
</div>
</details>

<details class="dp-pli" data-rang="démonstration">
<summary class="dp-titre"><span class="dp-rang">l'armature</span><span class="dp-texte">L'appareil démonstratif décline</span></summary>
<div class="dp-corps">
<p>Les connecteurs forment l'armature visible du raisonnement. Presque tous baissent, et le détail (pour 10 000 mots) est instructif.</p>
<table class="dp-tab">
<thead><tr><th>connecteur</th><th>1875</th><th>1886</th><th>1903</th><th>1892</th></tr></thead>
<tbody>
<tr><td><strong>donc</strong></td><td><strong>15,8</strong></td><td>10,4</td><td><strong>8,4</strong></td><td class="dp-t92">11,6</td></tr>
<tr><td>si</td><td>36,5</td><td>27,2</td><td>24,9</td><td class="dp-t92">29,2</td></tr>
<tr><td>mais</td><td>46,8</td><td>42,2</td><td>37,2</td><td class="dp-t92">42,9</td></tr>
<tr><td>ainsi</td><td>16,7</td><td>16,3</td><td>11,9</td><td class="dp-t92">14,1</td></tr>
<tr><td>en effet</td><td>6,2</td><td>4,0</td><td>3,7</td><td class="dp-t92">6,9</td></tr>
<tr><td>lorsque</td><td>3,6</td><td>1,8</td><td>0,9</td><td class="dp-t92">3,6</td></tr>
<tr><td>au contraire</td><td>3,3</td><td>2,3</td><td>1,9</td><td class="dp-t92">2,4</td></tr>
<tr><td>pourtant</td><td>2,8</td><td>1,7</td><td>1,3</td><td class="dp-t92">1,9</td></tr>
<tr><td>car</td><td>8,5</td><td>7,5</td><td>8,6</td><td class="dp-t92">7,2</td></tr>
<tr><td>cependant</td><td>3,5</td><td>3,3</td><td>4,6</td><td class="dp-t92">3,1</td></tr>
<tr><td>parce que</td><td>3,2</td><td>3,0</td><td>4,3</td><td class="dp-t92">1,1</td></tr>
</tbody>
</table>
<p><em>Donc</em> est presque divisé par deux, <em>si</em> et <em>ainsi</em> sont en net repli, et <em>lorsque</em> est divisé par quatre. La machine à inférer tourne moins vite. Mais <em>car</em> tient, et <em>cependant</em> comme <em>parce que</em> montent, signe que la justification résiste mieux que la déduction. La concession est partagée (<em>cependant</em> monte, <em>pourtant</em> est divisé par deux). On passe d'une prose qui <em>démontre</em> à une prose qui <em>explique</em>.</p>
<p>La ponctuation va dans le même sens, avec 20,8 points d'interrogation pour 10 000 mots dans les <em>Essais</em>, 9,6 dans l'<em>Esquisse</em> et 6,8 dans <em>Le Personnalisme</em>, soit trois fois moins. Le traité de 1875 pense par questions, en salves :</p>
<div class="dp-cite">
<p>Mais qu'est-ce qu'une probabilité morale ? Qu'est-ce qu'un motif de croire ? Qu'est-ce que croire ?</p>
<span class="dp-source">Deuxième Essai, t. II, p. 90</span>
</div>
<p>Ces trois questions en treize mots, chacune creusant sous la précédente, sont la respiration même du criticisme militant. La prose de 1903, qui a rangé ce soufflet, pose, déroule et conclut sans interpeller.</p>
</div>
</details>

<details class="dp-pli" data-rang="temps">
<summary class="dp-titre"><span class="dp-rang">les modes</span><span class="dp-texte">Le traité conjecture, l'histoire rapporte</span></summary>
<div class="dp-corps">
<p>Une fois les pièges écartés, quatre temps verbaux sont identifiables par leur seule terminaison (fréquences pour 10 000 mots).</p>
<table class="dp-tab">
<thead><tr><th>strate</th><th>imparfait</th><th>conditionnel</th><th>futur</th><th>passé simple</th></tr></thead>
<tbody>
<tr><td>1875</td><td>29,3</td><td><strong>50,5</strong></td><td><strong>24,7</strong></td><td>1,9</td></tr>
<tr><td>1885-1886</td><td>48,8</td><td>38,6</td><td>14,8</td><td>3,8</td></tr>
<tr><td>1903</td><td><strong>54,0</strong></td><td>44,5</td><td>9,2</td><td>4,5</td></tr>
<tr><td class="dp-t92"><em>1892</em></td><td class="dp-t92">39,8</td><td class="dp-t92">48,4</td><td class="dp-t92">19,6</td><td class="dp-t92">0,6</td></tr>
</tbody>
</table>
<p>Chaque livre a son mode dominant, qui en trace le portrait. Les <em>Essais</em> sont le règne du <strong>conditionnel</strong>, mode du traité critique, qui pèse des hypothèses, envisage ce qui s'ensuivrait et écarte ce qu'on ne saurait conclure :</p>
<div class="dp-cite">
<p>La réciproque simple <em>eq</em> = <em>e</em> (non <em>m</em>) n'est pas généralement vraie, et de ce qu'une espèce de <em>m</em> est espèce de l'autre que <em>q</em>, on ne saurait conclure qu'une espèce de <em>q</em> soit espèce de l'autre que <em>m</em>.</p>
<span class="dp-source">Premier Essai, t. II, p. 18</span>
</div>
<p>L'<em>Esquisse</em> fait basculer la prose dans l'<strong>imparfait</strong>, temps de l'historien des doctrines, qui rapporte ce que tel penseur <em>admettait</em> ou ce qu'il <em>démontrait</em> :</p>
<div class="dp-cite">
<p>Il démontrait que la pluralité est impossible, à l'aide toujours du grand axiome éléatique de la <em>non existence du non être</em>.</p>
<span class="dp-source">Esquisse, t. I, p. 41</span>
</div>
<p>Dans <em>Le Personnalisme</em>, livre-bilan, la prose demeure dans l'imparfait, surtout celui de l'historien des théories de la perception et de la physique. Le <strong>futur</strong>, en revanche, s'éteint (divisé par 2,7), car il était pour une bonne part le futur d'architecte, celui qui annonce la suite du traité :</p>
<div class="dp-cite">
<p>Puis des considérations accessoires la corroborent, notamment celle qui se tire des faits dits de hasard et de la loi des grands nombres, comme nous le verrons tout à l'heure.</p>
<span class="dp-source">Deuxième Essai, t. II, p. 90</span>
</div>
<p>Moins d'annonces signifie moins d'échafaudage, le dernier livre n'ayant plus de chantier à promettre. Quant au <strong>passé simple</strong>, il est marginal partout, avec deux à quatre formes pour 10 000 mots et presque aucune dans le tome de contrôle. Renouvier ne narre pas, même quand il fait de l'histoire ; il tient les doctrines au bout de son imparfait, à distance constante du présent où il juge.</p>
</div>
</details>

<details class="dp-pli" data-rang="datation">
<summary class="dp-titre"><span class="dp-rang">l'épreuve</span><span class="dp-texte">Dater les textes par la grammaire : le test de 1892</span></summary>
<div class="dp-corps">
<p>Reste la dernière expérience, la plus forte. La stylométrie sait depuis longtemps que les mots-outils (<em>de</em>, <em>que</em>, <em>mais</em>, <em>ne</em>, <em>donc</em>…) forment une signature involontaire, stable chez un auteur mais sensible à ses époques. On a donc découpé chaque strate en segments de 20 000 mots, mesuré dans chaque segment la fréquence des 120 mots-outils les plus courants, puis calculé la distance moyenne entre segments (Delta de Burrows).</p>
<table class="dp-tab">
<thead><tr><th>comparaison</th><th>distance</th></tr></thead>
<tbody>
<tr><td>à l'intérieur d'une même strate</td><td>0,94 – 1,12</td></tr>
<tr><td>1875 ↔ 1885-1886</td><td>1,164</td></tr>
<tr><td>1885-1886 ↔ 1903</td><td><strong>1,074</strong></td></tr>
<tr><td>1875 ↔ 1903</td><td><strong>1,279</strong></td></tr>
</tbody>
</table>
<p>Dans l'ensemble, les distances entre époques sont supérieures aux distances internes, mais l'écart est faible et non général, puisque la distance entre 1885-1886 et 1903 (1,074) reste inférieure à la dispersion interne de 1875 (1,117). Les trois strates se distinguent sans s'opposer nettement, et les mots-outils ne sont pas indifférents au genre, un traité n'employant pas <em>je</em> ou <em>nous</em> comme une histoire des doctrines. Du moins les distances respectent-elles la chronologie, 1875 et 1903 étant les plus éloignés et 1885-1886 se plaçant entre les deux. Trois points ne suffisent pas à établir une évolution continue ; ils sont compatibles avec elle.</p>
<p>Ce constat appelle un test. Le tome de contrôle porte la date de 1892, mais c'est la révision d'un texte écrit sous l'Empire, vers 1864, et donc un composé de deux mains du même homme à trente ans d'écart. Si la signature grammaticale date effectivement les textes, elle doit voir sous la date de couverture. On a cherché, pour chacun de ses quatre segments, la strate dont il est le plus proche.</p>
<table class="dp-tab">
<thead><tr><th>segment</th><th>dist. 1875</th><th>dist. 1886</th><th>dist. 1903</th><th>verdict</th></tr></thead>
<tbody>
<tr><td>1892 — 1ᵉʳ</td><td><strong>0,826</strong></td><td>0,889</td><td>0,902</td><td><strong>1875</strong></td></tr>
<tr><td>1892 — 2ᵉ</td><td><strong>0,638</strong></td><td>0,894</td><td>0,925</td><td><strong>1875</strong></td></tr>
<tr><td>1892 — 3ᵉ</td><td><strong>0,909</strong></td><td>1,018</td><td>1,040</td><td><strong>1875</strong></td></tr>
<tr><td>1892 — 4ᵉ</td><td>0,797</td><td><strong>0,728</strong></td><td>0,742</td><td><strong>1886</strong></td></tr>
</tbody>
</table>
<p>Trois segments sur quatre votent 1875, mais le premier ne compte pas. Il couvre pour l'essentiel l'Introduction de 1892, qui reprend le Résumé des principes de la psychologie rationnelle déjà présent dans la strate 1875 (Deuxième Essai, t. III), au point que 81 % de ses mots s'y retrouvent à l'identique. Des trois segments indépendants qui restent, deux votent 1875 et un 1885-1886. Le résultat est compatible avec une syntaxe restée proche de celle des <em>Essais</em>, sans prouver que la révision de 1892 ait laissé intacte la langue de 1864. Quant au dernier segment, il penche vers la langue tardive, inflexion que la statistique constate sans pouvoir, seule, l'assigner à telle ou telle couche de la révision. Ici, le comptage passe le relais à la philologie.</p>
<p class="dp-renvoi">Celle-ci a déjà fait sa part, puisque la page <a href="/recherche/complications/evolution/">Comment je suis arrivé à cette conclusion</a> compare mot à mot les états successifs de l'Introduction, c'est-à-dire du premier segment, celui qui vote 1875. Les repentirs de 1892 ont échappé à la grammaire, et l'inflexion du quatrième segment vient d'ailleurs, des derniers chapitres du tome.</p>
</div>
</details>

<details class="dp-pli" data-rang="méthode">
<summary class="dp-titre"><span class="dp-rang">les décisions</span><span class="dp-texte">Note de méthode, pièges et dictionnaires</span></summary>
<div class="dp-corps">
<p><strong>Corpus et préparation</strong> sont identiques à ceux de la page <a href="/recherche/linguistique/lexicometrie/">Lexicométrie</a> (strates closes, césures recollées, élisions détachées, inversions <em>est-il</em> dénouées, sans quoi les pronoms inversés échapperaient au comptage).</p>
<p><strong>Classes fermées retenues.</strong> Déterminants (articles, démonstratifs, possessifs, indéfinis) ; pronoms personnels (sujets et compléments), qui servent au pli sur les personnes ; prépositions ; conjonctions de coordination et de subordination ; adverbes de négation ; formes conjuguées d'<em>être</em> et d'<em>avoir</em> ; une liste d'adverbes de haute fréquence (<em>ainsi</em>, <em>aussi</em>, <em>encore</em>, <em>toujours</em>…).</p>
<p><strong>Ambiguïtés assumées.</strong> <em>Il</em> inclut l'impersonnel (<em>il faut</em>), ce qui n'affecte pas la chute du <em>je</em>. <em>Que</em> n'étant pas ventilé entre relatif, conjonction et adverbe, on ne l'interprète jamais seul. <em>En</em>, <em>le</em> et <em>leur</em>, qui cumulent leurs emplois, ne portent aucune conclusion de cette page. Le découpage en phrases protège les abréviations courantes ; ses erreurs résiduelles, non mesurées, sont supposées peser à peu près également sur les quatre strates, donc peu sur leurs écarts.</p>
<p><strong>Dictionnaires de décision (extraits).</strong> Écartés de l'imparfait : <em>fait, ait, sait, aient, parfait, satisfait, imparfait, bienfait, souhait, trait, attrait, extrait, portrait, abstrait, soustrait, retrait, distrait</em>. Écartés du passé simple (présents en <em>-èrent</em> et voisins) : <em>diffèrent, demeurent, tirent, figurent, suggèrent, opèrent, concourent, altèrent, meurent, attirent, acquièrent, mesurent, considèrent, préfèrent, espèrent</em>. Écartés du futur : <em>vrai, barbara</em> (le mode syllogistique), et les présents en <em>-rons</em> des verbes en <em>-rer</em> (<em>considérons, ignorons, comparons…</em>). Distinction fine : <em>-erait</em> = conditionnel, <em>-érait</em> = imparfait (<em>considérerait</em> / <em>considérait</em>). Imparfaits réintégrés hors règle : <em>offrait, découvrait, démontrait, souffrait, ouvrait</em>. En <em>-ment</em>, classés noms : <em>mouvement, sentiment, développement, moment, jugement, fondement, entendement, commencement, changement, raisonnement, élément, événement…</em> ; classés verbes : <em>forment, réclament, affirment, expriment…</em> ; <em>comment</em> à part. Toute forme en <em>-ment</em> non couverte par une règle ou une liste reste sans étiquette et compte au résidu (0,088 % des mots).</p>
<p><strong>Delta de Burrows.</strong> Segments de 20 000 mots (18 pour 1875, 19 pour 1886, 8 pour 1903, 4 pour 1892) ; 120 mots-outils les plus fréquents du corpus commun ; fréquences centrées-réduites sur l'ensemble des segments ; distance = moyenne des écarts absolus. Le classement d'un segment se fait par distance au profil moyen de chaque strate.</p>
<p><strong>Reproductibilité.</strong> Comme pour la page voisine, tout repose sur un unique programme de dépouillement, des règles énoncées et les transcriptions publiques de ce site. La page <a href="/recherche/linguistique/methode/">Méthode et reproductibilité</a> publie le programme intégral, les dictionnaires complets et des valeurs-témoins. Que quiconque refait le comptage retrouve ces nombres, telle est la définition même du protocole.</p>
</div>
</details>

<div class="dp-legende">
<span><span class="dp-puce"></span> pli jamais ouvert</span>
<span><span class="dp-puce dp-puce--vue"></span> pli déjà ouvert</span>
<span>texte en sérif = Renouvier</span>
<span>texte en linéale = commentaire</span>
</div>
</div>

<script>
(function () {
  var racine = document.getElementById("dp");
  if (!racine) return;
  var plis = Array.prototype.slice.call(racine.querySelectorAll("details.dp-pli"));
  var compteur = document.getElementById("dp-compteur");

  function majCompteur() {
    if (!compteur) return;
    var ouverts = plis.filter(function (p) { return p.open; }).length;
    var vus = plis.filter(function (p) { return p.classList.contains("dp-vu"); }).length;
    var reste = plis.length - vus;
    compteur.textContent = ouverts + (ouverts > 1 ? " plis ouverts sur " : " pli ouvert sur ")
      + plis.length + " · " + reste + (reste > 1 ? " jamais ouverts" : " jamais ouvert");
  }

  plis.forEach(function (pli) {
    pli.addEventListener("toggle", function () {
      if (pli.open) pli.classList.add("dp-vu");
      majCompteur();
    });
  });

  racine.addEventListener("click", function (e) {
    var b = e.target.closest("[data-dp]");
    if (!b) return;
    var action = b.getAttribute("data-dp");
    if (action === "tout") {
      plis.forEach(function (p) { p.open = true; p.classList.add("dp-vu"); });
    } else if (action === "rien") {
      plis.forEach(function (p) { p.open = false; });
    } else if (action === "neufs") {
      var cible = plis.filter(function (p) { return !p.classList.contains("dp-vu"); })[0];
      if (!cible) return;
      var parent = cible.parentElement;
      while (parent && parent !== racine) {
        if (parent.tagName === "DETAILS") parent.open = true;
        parent = parent.parentElement;
      }
      cible.scrollIntoView({ behavior: "smooth", block: "center" });
      var t = cible.querySelector("summary");
      if (t) t.focus({ preventScroll: true });
    }
    majCompteur();
  });

  majCompteur();
})();
</script>

---

## Note de méthode

Cette page suit les règles des dépliants de la sous-section « Œuvres à déplier », [Comment je suis arrivé à cette conclusion](../complications/evolution.md) et [La physique du personnalisme](../complications/physique-tardive.md). Le pli y conserve tout, les voies non prises restent visibles, la profondeur se compte aux filets, le parcours se souvient et la typographie dit qui parle (sérif pour Renouvier, linéale pour le commentaire).

Elle en ajoute une qui lui est propre, selon laquelle **aucun nombre n'y figure qui ne sorte du programme publié** sur la page [Méthode et reproductibilité](methode.md), appliqué aux transcriptions du site ; chaque citation est donnée avec son tome et sa page.

**Sources.** *Essais de critique générale*, 2ᵉ éd., Au Bureau de la Critique philosophique, 1875 : *Premier Essai*, t. II–III ; *Deuxième Essai*, t. II–III. — *Esquisse d'une classification systématique des doctrines philosophiques*, t. I (1885) et t. II (1886). — *Le Personnalisme, suivi d'une étude sur la perception externe et sur la force*, Félix Alcan, 1903. — Point de contrôle : *Troisième Essai, Les Principes de la nature*, 2ᵉ éd. corrigée et augmentée, 1892, t. I. Transcriptions intégrales de ce site ; étiquetage et comptages sur ces transcriptions.
