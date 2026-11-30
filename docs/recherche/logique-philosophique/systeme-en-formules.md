---
title: "Le système en formules"
description: "Dix leçons de logique formelle sur les textes de Renouvier, où chaque raisonnement est mis en forme avec ce qu'il pose, ce qu'il en tire et ce qu'il faut refuser pour échapper à sa conclusion."
---

# Le système en formules

<style>
/* ====== Le système en formules : styles propres à la page ======
   Tout vient des jetons du site (rp.css) : couleurs, polices, rayons.
   Les quatre thèmes suivent d'eux-mêmes. */

/* référence d'une citation en retrait */
.md-typeset .lg-ref { font-family: var(--police-interface); font-size: .72rem; line-height: 1.5; color: var(--text-muted); margin: .55rem 0 0; }
.md-typeset .lg-ref a { color: inherit; text-decoration: none; }
.md-typeset .lg-ref a:hover, .md-typeset .lg-ref a:focus-visible { color: var(--link); }
.md-typeset .lg-ref em { color: inherit; }

/* statuts : un mot, précédé d'une marque dont la forme et la couleur sont constantes */
.lg-st { display: inline-flex; align-items: center; gap: .38em; font-family: var(--police-titres); font-size: .66rem; font-weight: 600; letter-spacing: -.02em; line-height: 1.5; padding: .06rem .5rem .06rem .42rem; border-radius: .4rem; background: var(--bg-sidebar); color: var(--text); white-space: nowrap; vertical-align: .08em; margin-right: .25em; }
.lg-st::before { content: ""; flex: none; width: .5em; height: .5em; border-radius: .1em; background: var(--lg-c); }
.lg-st--defini { --lg-c: var(--accent2); }
.lg-st--pose { --lg-c: var(--accent); }
.lg-st--deduit { --lg-c: var(--accent4); }
.lg-st--suppose { --lg-c: var(--accent3); }
.lg-st--suppose::before { background: transparent; box-shadow: inset 0 0 0 .13em var(--lg-c); }
.lg-st--choisi { --lg-c: var(--nav-active); }
.lg-st--choisi::before { transform: rotate(45deg) scale(.88); }
.lg-st--loi { --lg-c: var(--text-muted); }
.lg-st--loi::before { border-radius: 50%; }
td .lg-st, .lg-etats .lg-st { background: var(--bg); }

[dir] .md-typeset ul.lg-legende { list-style: none; margin: .9rem 0 1.2rem; padding: 0; display: grid; gap: .4rem; }
[dir] .md-typeset ul.lg-legende > li { margin: 0; display: grid; grid-template-columns: 5.2rem 1fr; align-items: baseline; gap: .6rem; }
.md-typeset ul.lg-legende > li::before { display: none; }
.md-typeset ul.lg-legende .lg-st { justify-self: start; margin: 0; }

/* démonstrations numérotées */
.md-typeset .lg-preuve .md-typeset__table { display: block; }
.md-typeset .lg-preuve table:not([class]) { display: table; width: 100%; }
.md-typeset .lg-preuve td:first-child, .md-typeset .lg-preuve th:first-child { width: 2.1rem; padding-right: .2rem; text-align: center; font-family: var(--police-titres); font-size: .7rem; font-weight: 600; color: var(--text-muted); }
.md-typeset .lg-preuve td:nth-child(2) { white-space: nowrap; }
.md-typeset .lg-preuve table:not([class]) th { min-width: 0; }
.md-typeset .lg-preuve th:nth-child(3) { width: 38%; }
.md-typeset .lg-preuve th:nth-child(4) { width: 36%; }
.md-typeset .lg-regles .md-typeset__table { display: block; }
.md-typeset .lg-regles table:not([class]) { display: table; width: 100%; }
.md-typeset .lg-regles td:first-child, .md-typeset .lg-regles td:nth-child(2) { white-space: nowrap; }
.md-typeset .lg-preuve td:nth-child(4) { font-family: var(--police-interface); font-size: .74rem; line-height: 1.5; }
.md-typeset .lg-preuve td:nth-child(4) em { color: inherit; }
@media screen and (max-width: 44.9375em) {
  .md-typeset .lg-preuve table:not([class]) thead { display: none; }
  .md-typeset .lg-preuve table:not([class]), .md-typeset .lg-preuve tbody, .md-typeset .lg-preuve tr, .md-typeset .lg-preuve td { display: block; width: auto; }
  .md-typeset .lg-preuve tr { position: relative; padding: .6rem .8rem .65rem 2.5rem; border-radius: .5rem; }
  .md-typeset .lg-preuve table:not([class]) td { padding: 0; }
  .md-typeset .lg-preuve td:first-child { position: absolute; left: .75rem; top: .78rem; width: 1.2rem; text-align: left; }
  .md-typeset .lg-preuve td:nth-child(2) { white-space: normal; margin-bottom: .15rem; }
  .md-typeset .lg-preuve td:nth-child(4) { margin-top: .35rem; }
}

/* tableau des quatre cas, tableau des appuis */
.md-typeset .lg-cas .md-typeset__table { display: block; }
.md-typeset .lg-cas table:not([class]) { display: table; width: 100%; }
.md-typeset .lg-cas table:not([class]) tbody th { background: transparent; white-space: nowrap; vertical-align: top; text-align: left; font-family: var(--police-interface); font-size: .76rem; font-weight: 600; color: var(--strong-color); }
.md-typeset .lg-cas td:nth-child(3) { background: color-mix(in srgb, var(--accent4) 8%, transparent); }
@media screen and (max-width: 44.9375em) {
  .md-typeset .lg-cas table:not([class]) thead { display: none; }
  .md-typeset .lg-cas table:not([class]), .md-typeset .lg-cas tbody, .md-typeset .lg-cas tr, .md-typeset .lg-cas td, .md-typeset .lg-cas table:not([class]) tbody th { display: block; width: auto; }
  .md-typeset .lg-cas table:not([class]) tbody tr { background: transparent; }
  .md-typeset .lg-cas table:not([class]) tbody th { padding: .9rem 0 .3rem; font-size: .82rem; white-space: normal; }
  .md-typeset .lg-cas table:not([class]) td { padding: .6rem .8rem .7rem; border-radius: .5rem; margin-bottom: .3rem; background: var(--bg-sidebar); }
  .md-typeset .lg-cas td::before { content: attr(data-col); display: block; font-family: var(--police-interface); font-size: .72rem; font-weight: 600; margin-bottom: .15rem; }
}
.md-typeset .lg-appuis .md-typeset__table { display: block; }
.md-typeset .lg-appuis table:not([class]) { display: table; width: 100%; }
.md-typeset .lg-appuis td:nth-child(3) { font-family: var(--police-interface); font-size: .76rem; }

/* exercices */
.md-typeset .lg-exo { font-family: var(--police-titres); font-size: .7rem; font-weight: 700; letter-spacing: -.01em; color: var(--text-muted); margin: 1.8rem 0 -.5rem; }
.md-typeset details.lg-reponse { margin: .6rem 0 1.6rem; }
.md-typeset details.lg-reponse > summary { cursor: pointer; }
.md-typeset details.lg-reponse > summary:focus-visible { outline: 2px solid var(--nav-active); outline-offset: -2px; border-radius: var(--rayon); }

/* outils */
.lg-outil { background: var(--quote-bg); border-radius: var(--rayon); padding: 1rem 1.1rem 1.15rem; margin: 1.3rem 0 1.6rem; font-family: var(--police-interface); font-size: .76rem; line-height: 1.5; color: var(--text); }
html:not(.rp-js) .lg-outil { display: none; }
.md-typeset .lg-outil p { margin: .5rem 0; }
.md-typeset .lg-outil__titre { font-family: var(--police-titres); font-weight: 700; font-size: .8rem; letter-spacing: -.02em; margin: 0 0 .55rem; }
.lg-outil label.lg-champ { display: block; font-weight: 600; margin: .7rem 0 .25rem; }
.lg-outil select, .lg-outil input[type="text"] { width: 100%; font: inherit; font-size: .8rem; padding: .5rem .65rem; border: 0; border-radius: .5rem; background: var(--bg); color: var(--text); }
.lg-outil input[type="text"] { font-family: var(--police-titres); letter-spacing: -.01em; }
.lg-outil select:focus-visible, .lg-outil input:focus-visible, .lg-outil button:focus-visible { outline: 2px solid var(--nav-active); outline-offset: 2px; }
.lg-touches { display: flex; flex-wrap: wrap; gap: .3rem; margin: .45rem 0 .1rem; }
.lg-touche { font-family: var(--police-titres); font-size: .86rem; line-height: 1; min-width: 2.3rem; height: 2.3rem; padding: 0 .5rem; border: 0; border-radius: .5rem; background: var(--bg); color: var(--text); cursor: pointer; transition: background-color .15s; }
.lg-touche:hover { background: var(--hover-bg); }
.lg-touche--mot { font-family: var(--police-interface); font-size: .72rem; font-weight: 600; }
.md-typeset .lg-aide { color: var(--text-muted); font-size: .7rem; }
.md-typeset .lg-verdict { font-weight: 600; margin: .9rem 0 .5rem; min-height: 1.2rem; }
.lg-sortie { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.md-typeset table.lg-tv { display: table; border: 0; border-collapse: separate; border-spacing: 0 .14rem; margin: 0; font-family: var(--police-titres); font-size: .72rem; letter-spacing: -.01em; background: transparent; box-shadow: none; overflow: visible; }
.md-typeset table.lg-tv th, .md-typeset table.lg-tv td { border: 0; padding: .3rem .8rem; text-align: center; white-space: nowrap; min-width: 0; }
.md-typeset table.lg-tv th { font-weight: 600; color: var(--text); background: transparent; vertical-align: bottom; }
.md-typeset table.lg-tv td { color: var(--text); background: var(--bg); }
.md-typeset table.lg-tv td.lg-f { color: var(--text-muted); }
.md-typeset table.lg-tv tr > :first-child { border-radius: .4rem 0 0 .4rem; }
.md-typeset table.lg-tv tr > :last-child { border-radius: 0 .4rem .4rem 0; font-weight: 700; }
.md-typeset table.lg-tv th.lg-res { font-family: var(--police-interface); letter-spacing: 0; }
@media screen and (max-width: 44.9375em) { .md-typeset table.lg-tv th, .md-typeset table.lg-tv td { padding: .3rem .5rem; } .md-typeset table.lg-tv .lg-sep { padding-left: .9rem; } }
.md-typeset table.lg-tv tr.lg-contre td { background: var(--alerte-bg); }
.md-typeset table.lg-tv .lg-sep { padding-left: 1.6rem; }

.lg-bascules { display: flex; flex-wrap: wrap; gap: .35rem .4rem; margin: .5rem 0 .2rem; padding: 0; border: 0; }
.lg-bascules legend { padding: 0; font-weight: 600; margin-bottom: .35rem; }
.lg-bascule { display: inline-flex; align-items: center; gap: .45rem; padding: .38rem .7rem .38rem .55rem; border-radius: .5rem; background: var(--bg); cursor: pointer; font-weight: 600; user-select: none; -webkit-user-select: none; transition: background-color .15s; }
.lg-bascule:hover { background: var(--hover-bg); }
.lg-bascule input { width: .95rem; height: .95rem; margin: 0; accent-color: var(--nav-active); }
.lg-bascule:has(input:not(:checked)) { color: var(--text-muted); text-decoration: line-through; }
.lg-groupes { display: flex; flex-wrap: wrap; gap: .2rem 1.6rem; }
[dir] .md-typeset ul.lg-etats { list-style: none; margin: .8rem 0 0; padding: 0; display: grid; gap: .3rem; }
[dir] .md-typeset ul.lg-etats > li { margin: 0; padding: .5rem .7rem; border-radius: .5rem; background: var(--bg); display: grid; grid-template-columns: 1fr auto; gap: .15rem .8rem; align-items: baseline; }
.md-typeset ul.lg-etats > li::before { display: none; }
@media screen and (max-width: 44.9375em) { [dir] .md-typeset ul.lg-etats > li { grid-template-columns: 1fr; } .lg-etats .lg-etat { order: 3; } }
.lg-etats .lg-sur { grid-column: 1 / -1; color: var(--text-muted); font-size: .7rem; }
.lg-etats .lg-etat { font-family: var(--police-titres); font-size: .66rem; font-weight: 600; letter-spacing: -.02em; white-space: nowrap; }
[dir] .md-typeset ul.lg-etats > li.lg-tombe { background: var(--alerte-bg); }
.lg-etats li.lg-tombe .lg-quoi { color: var(--text-muted); }
[dir] .md-typeset ul.lg-etats > li.lg-suspendu { background: transparent; outline: 1px dashed var(--rail); outline-offset: -1px; }
.lg-etats li.lg-suspendu .lg-quoi { color: var(--text-muted); }
.lg-bouton { font: inherit; font-weight: 600; border: 0; border-radius: .5rem; padding: .38rem .75rem; background: var(--bg); color: var(--text); cursor: pointer; }
.lg-bouton:hover { background: var(--hover-bg); }
@media print { .lg-outil { display: none; } .md-typeset details.lg-reponse > :not(summary) { display: block; } }
</style>

Renouvier a écrit la logique en formules. Dès la première édition du *Premier Essai*, en 1854, il note la proposition universelle affirmative par l'équation *m* = *eq*, raisonne sur des lettres et classe les manières de conclure. En 1901, *Les Dilemmes de la métaphysique pure* soumettent les doctrines métaphysiques, la sienne comprise, à un examen qu'il dit « d'ordre exclusivement logique » ([p. 261][dil-74]) et dont les premières pages fixent la portée :

> la métaphysique, en son ensemble, est au-dessus de la démonstration, quoique la logique soit le lien nécessaire de ses parties
>
> [*Les Dilemmes de la métaphysique pure*, p. 2][dil-1]
> {: .lg-ref }

Cette page suit ce lien. Elle présente les outils de la logique formelle un à un, d'abord dans les termes de Renouvier puis dans la notation d'aujourd'hui, et s'en sert aussitôt pour mettre en forme l'un de ses raisonnements. Chaque mise en forme répond à trois questions, celle de ce qui est posé, celle de ce qui en est tiré, celle de ce qu'il faudrait refuser pour échapper à la conclusion. La lecture ne suppose aucune connaissance préalable de la logique.

Les formules en notation moderne et le choix des lettres sont de nous. Les équations comme *m* = *eq* et les lettres H, K, A, B et C viennent de Renouvier. Chaque citation est suivie de sa page dans l'édition transcrite sur ce site, dont la liste figure [à la fin](#sources).

## Les signes et les statuts

Les signes sont introduits au fil des leçons. Ce tableau sert d'aide-mémoire.

| Signe | Se lit | Leçon |
|:---:|:---|:---:|
| \(\neg p\) | non \(p\) | [2](#2-les-propositions-et-leurs-liaisons) |
| \(p \land q\) | \(p\) et \(q\) | [2](#2-les-propositions-et-leurs-liaisons) |
| \(p \lor q\) | \(p\) ou \(q\), l'un au moins | [2](#2-les-propositions-et-leurs-liaisons) |
| \(p \rightarrow q\) | si \(p\), alors \(q\) | [2](#2-les-propositions-et-leurs-liaisons) |
| \(p \leftrightarrow q\) | \(p\) si et seulement si \(q\) | [3](#3-tirer-une-conclusion) |
| \(\vdash\) | donc (ce qui précède le signe permet de conclure ce qui le suit) | [3](#3-tirer-une-conclusion) |
| \(\bot\) | l'absurde, c'est-à-dire une contradiction | [4](#4-la-reduction-a-labsurde) |
| \(:=\) | est défini comme | [5](#5-la-definition-du-nombre) |
| \(\forall x\) | pour tout \(x\) | [7](#7-les-quantificateurs) |
| \(\exists x\) | il existe au moins un \(x\) | [7](#7-les-quantificateurs) |
| \(\Diamond p\) | il est possible que \(p\) | [8](#8-le-possible-et-le-necessaire) |
| \(\Box p\) | il est nécessaire que \(p\) | [8](#8-le-possible-et-le-necessaire) |

Dans les démonstrations numérotées, chaque ligne porte son statut, qui dit d'où elle vient.

<ul class="lg-legende">
<li><span class="lg-st lg-st--defini">défini</span> une convention sur le sens d'un mot.</li>
<li><span class="lg-st lg-st--pose">posé</span> une proposition admise sans démonstration, principe ou prémisse.</li>
<li><span class="lg-st lg-st--suppose">supposé</span> une hypothèse admise le temps de la réfuter.</li>
<li><span class="lg-st lg-st--loi">loi</span> une formule vraie dans tous les cas, que l'on écrit sans rien supposer.</li>
<li><span class="lg-st lg-st--deduit">déduit</span> une proposition tirée de lignes précédentes par une règle.</li>
<li><span class="lg-st lg-st--choisi">choisi</span> une proposition affirmée par décision, là où la démonstration manque.</li>
</ul>

## 1. Ce que garantit la forme d'un raisonnement

Le *Premier Essai* donne en exemple un raisonnement dont les deux prémisses sont fausses et la conclusion vraie :

> Tout singe est homme, or tout Européen est singe, donc tout Européen est homme
>
> [*Premier Essai*, t. II, p. 193][pe2-35]
> {: .lg-ref }

Ce raisonnement est pourtant correct, puisque sa conclusion suit de ses prémisses. La logique formelle étudie cette correction, qu'elle nomme *validité*. Un raisonnement est valide quand sa forme exclut que les prémisses soient vraies et la conclusion fausse. Renouvier en énonce les deux faces. D'un côté, « *le faux dans le raisonnement ne résulte jamais du vrai* » ; de l'autre, « *le vrai résulte quelquefois du faux* », si bien que « la vérité de la conclusion n'entraîne point celle des prémisses » ([t. II, p. 192][pe2-35]).

Deux conséquences en découlent. La validité, d'abord, ne dit rien de la vérité des prémisses, qu'il faut établir ou accorder par ailleurs, et Renouvier le rappelle : « le logicien sait et se souvient que les conclusions sont subordonnées aux prémisses » ([t. II, p. 195][pe2-35]). Un raisonnement valide lie ensuite le sort de la conclusion à celui des prémisses dans les deux sens. Qui accorde les prémisses doit accorder la conclusion ; qui refuse la conclusion doit refuser au moins une prémisse.

Mettre un argument en forme revient donc à dresser la liste de ce qu'un adversaire peut refuser. Mettre un système en formules consiste à faire ce relevé pour chacun de ses arguments, puis à chercher quelles prémisses reviennent de l'un à l'autre. Le *Formulaire* du *Premier Essai*, publié en 1859 en tête du *Deuxième* et repris avec des retouches en 1875 à la fin du *Premier*, classe lui-même ses énoncés en « définitions, principes et conclusions » ([t. III, p. 269][pe3-form]). Il est cité ici dans l'état de 1875.

## 2. Les propositions et leurs liaisons

### La proposition et sa négation

Une *proposition* est un énoncé susceptible d'être vrai ou faux. La logique la désigne par une lettre, afin de ne retenir que la manière dont les propositions se lient entre elles. Renouvier procède ainsi pour définir deux propositions contradictoires, qu'il appelle H et K :

> Lorsque je pose ou que j'affirme H, ou que je dis que H est vrai (je ne distingue pas entre ces dernières expressions), j'entends supprimer ou nier K, ou dire que K est faux, que K n'est pas vrai. Réciproquement, en affirmant K j'entends nier H. De même en niant H je veux affirmer K, et réciproquement en niant K je veux affirmer H.
>
> [*Premier Essai*, t. I, p. 254][pe1-28]
> {: .lg-ref }

K est donc la *négation* de H, que l'on écrit \(\neg H\) et que l'on lit « non H ». Cette définition tient dans un tableau qui donne la valeur de \(\neg p\) pour chaque valeur de \(p\), V pour le vrai et F pour le faux. Un tel tableau est une *table de vérité*.

| \(p\) | \(\neg p\) |
|:---:|:---:|
| V | F |
| F | V |

### Et, ou, si… alors

Trois autres signes relient deux propositions. La *conjonction* \(p \land q\) est vraie quand les deux propositions le sont. La *disjonction* \(p \lor q\) est vraie quand l'une au moins l'est. L'*implication* \(p \rightarrow q\) n'est fausse que dans un cas, celui où \(p\) est vrai et \(q\) faux ; elle affirme seulement que \(p\) ne va pas sans \(q\).

| \(p\) | \(q\) | \(p \land q\) | \(p \lor q\) | \(p \rightarrow q\) |
|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | V |
| V | F | F | V | F |
| F | V | F | V | V |
| F | F | F | F | V |

Le « ou » de la logique actuelle admet que les deux propositions soient vraies ensemble. Renouvier définit le procédé de disjonction sur une alternative plus stricte, « *A est B ou C* », prise au sens où « *A n'est pas à la fois B et C* » et dont les deux membres « ne sont ni vraies ensemble, ni fausses ensemble » ([t. II, p. 194][pe2-35]). Il nomme « l'option forcée » le caractère d'une telle alternative ([t. I, p. 251][pe1-28]). Elle s'écrit \((p \lor q) \land \neg(p \land q)\).

L'implication traduit ce qu'il dit de deux propositions « tellement liées que si l'une est vraie, l'autre est vraie aussi par là même » ([t. II, p. 191][pe2-35]).

### Deux lois

De sa définition des contradictoires, Renouvier tire les deux lois qui règlent tout raisonnement ([t. I, p. 255][pe1-28]).

- Le *principe de contradiction* veut que « deux propositions contradictoires ne peuvent être vraies ensemble », ce qui s'écrit \(\neg(p \land \neg p)\).
- Le *principe de l'alternative*, ou du milieu exclu, veut que « deux propositions contradictoires ne peuvent être fausses ensemble », ce qui s'écrit \(p \lor \neg p\).

| \(p\) | \(\neg p\) | \(p \land \neg p\) | \(\neg(p \land \neg p)\) | \(p \lor \neg p\) |
|:---:|:---:|:---:|:---:|:---:|
| V | F | F | V | V |
| F | V | F | V | V |

Une formule vraie à toutes les lignes de sa table est une *loi logique*. Les deux principes en sont. La table en donne la raison, puisque ses deux colonnes de droite se calculent à partir du seul sens donné à « non », « et » et « ou ». Renouvier l'exprime en ramenant les deux principes à une règle unique :

> Selon moi, il n'y a qu'un principe de la logique, une première loi, qui est qu'il faut comprendre ce qu'on dit, ou, en d'autres termes, attacher un sens à ses paroles.
>
> [*Premier Essai*, t. I, p. 253-254][pe1-28]
> {: .lg-ref }

Il y met une condition, que la lettre \(p\) suppose remplie. Le terme doit être pris au même moment et dans le même sens : « *Un terme n'est point à la fois le même et l'autre qu'un autre terme, sans succession, sous le même rapport* » ([t. I, p. 249][pe1-28]). La leçon 5 montrera ce qu'il advient d'un raisonnement quand un mot y change de sens.

### Calculer une table

L'outil suivant calcule la table de toute formule écrite avec ces signes. La liste propose les lois et les règles employées dans la page, ainsi que les formes fautives de la leçon 3.

<div class="lg-outil" id="lg-table">
<p class="lg-outil__titre">Table de vérité</p>
<label class="lg-champ" for="lg-table-choix">Une formule de la page</label>
<select id="lg-table-choix">
<option value="¬(p ∧ ¬p)">Principe de contradiction</option>
<option value="p ∨ ¬p">Principe de l'alternative</option>
<option value="(p ∨ q) ∧ ¬(p ∧ q)">Alternative stricte de Renouvier</option>
<option value="((p → q) ∧ p) → q">Modus ponens</option>
<option value="((p → q) ∧ ¬q) → ¬p" selected>Modus tollens</option>
<option value="((p ∨ q) ∧ ¬p) → q">Disjonction</option>
<option value="((p → q) ∧ (q → r)) → (p → r)">Enchaînement</option>
<option value="(p → q) ↔ (¬q → ¬p)">Contraposée</option>
<option value="¬¬p ↔ p">Double négation</option>
<option value="(p → ⊥) → ¬p">Réduction à l'absurde</option>
<option value="((p ∨ q) ∧ (p → r) ∧ (q → r)) → r">Dilemme</option>
<option value="¬(p ∧ q) ↔ (¬p ∨ ¬q)">Négation d'une conjonction</option>
<option value="(p → q) ↔ (q → p)">Réciproque (forme fautive)</option>
<option value="((p → q) ∧ q) → p">Affirmation du conséquent (forme fautive)</option>
<option value="((p → q) ∧ ¬p) → ¬q">Négation de l'antécédent (forme fautive)</option>
</select>
<label class="lg-champ" for="lg-table-champ">Ou une formule à écrire</label>
<input type="text" id="lg-table-champ" autocomplete="off" autocapitalize="off" spellcheck="false" aria-describedby="lg-table-aide">
<div class="lg-touches" role="group" aria-label="Insérer un signe">
<button type="button" class="lg-touche" data-signe="¬" aria-label="non">¬</button>
<button type="button" class="lg-touche" data-signe=" ∧ " aria-label="et">∧</button>
<button type="button" class="lg-touche" data-signe=" ∨ " aria-label="ou">∨</button>
<button type="button" class="lg-touche" data-signe=" → " aria-label="si, alors">→</button>
<button type="button" class="lg-touche" data-signe=" ↔ " aria-label="si et seulement si">↔</button>
<button type="button" class="lg-touche" data-signe="⊥" aria-label="l'absurde">⊥</button>
<button type="button" class="lg-touche" data-signe="(" aria-label="parenthèse ouvrante">(</button>
<button type="button" class="lg-touche" data-signe=")" aria-label="parenthèse fermante">)</button>
<button type="button" class="lg-touche lg-touche--mot" data-efface="1">Effacer</button>
</div>
<p class="lg-aide" id="lg-table-aide">Les propositions s'écrivent par une lettre. Au clavier, les mots non, et, ou sont compris, ainsi que &gt; pour → et = pour ↔.</p>
<p class="lg-verdict" role="status" aria-live="polite"></p>
<div class="lg-sortie" tabindex="0" role="region" aria-label="Table de vérité de la formule"></div>
</div>
<script>
(function () {
  var racine = document.getElementById('lg-table');
  if (!racine || racine.getAttribute('data-pret')) return;
  racine.setAttribute('data-pret', '1');
  var champ = racine.querySelector('#lg-table-champ'), choix = racine.querySelector('#lg-table-choix');
  var verdict = racine.querySelector('.lg-verdict'), sortie = racine.querySelector('.lg-sortie');
  var REGLES = [
    [/^(¬|~|!|non(?![a-zA-Z]))/i, '¬'], [/^(∧|&&?|et(?![a-zA-Z]))/i, '∧'], [/^(∨|\|\|?|ou(?![a-zA-Z]))/i, '∨'],
    [/^(↔|<->|<=>)/, '↔'], [/^(→|->|=>|>)/, '→'], [/^=/, '↔'], [/^⊥/, '⊥'], [/^\(/, '('], [/^\)/, ')'], [/^[a-zA-Z]/, 'v']
  ];
  function jetons(s) {
    var t = [], i = 0;
    while (i < s.length) {
      if (/\s/.test(s.charAt(i))) { i++; continue; }
      var reste = s.slice(i), trouve = false;
      for (var k = 0; k < REGLES.length; k++) {
        var m = REGLES[k][0].exec(reste);
        if (m) { t.push(REGLES[k][1] === 'v' ? { t: 'v', n: m[0] } : { t: REGLES[k][1] }); i += m[0].length; trouve = true; break; }
      }
      if (!trouve) throw new Error('le signe « ' + s.charAt(i) + ' » n\'est pas reconnu');
    }
    return t;
  }
  function analyse(s) {
    var t = jetons(s), i = 0;
    function vu(x) { return i < t.length && t[i].t === x; }
    function equiv() { var a = impl(); while (vu('↔')) { i++; a = { o: '↔', a: a, b: impl() }; } return a; }
    function impl() { var a = disj(); if (vu('→')) { i++; return { o: '→', a: a, b: impl() }; } return a; }
    function disj() { var a = conj(); while (vu('∨')) { i++; a = { o: '∨', a: a, b: conj() }; } return a; }
    function conj() { var a = neg(); while (vu('∧')) { i++; a = { o: '∧', a: a, b: neg() }; } return a; }
    function neg() { if (vu('¬')) { i++; return { o: '¬', a: neg() }; } return atome(); }
    function atome() {
      if (i >= t.length) throw new Error('la formule s\'arrête trop tôt');
      var j = t[i];
      if (j.t === 'v') { i++; return { o: 'v', n: j.n }; }
      if (j.t === '⊥') { i++; return { o: '⊥' }; }
      if (j.t === '(') { i++; var a = equiv(); if (!vu(')')) throw new Error('une parenthèse n\'est pas fermée'); i++; return a; }
      throw new Error('une proposition est attendue avant « ' + j.t + ' »');
    }
    if (!t.length) throw new Error('aucune formule');
    var arbre = equiv();
    if (i < t.length) throw new Error(t[i].t === 'v' ? 'un signe manque avant « ' + t[i].n + ' »' : 'le signe « ' + t[i].t + ' » est mal placé');
    return arbre;
  }
  var RANG = { '↔': 1, '→': 2, '∨': 3, '∧': 4, '¬': 5, 'v': 6, '⊥': 6 };
  function entoure(c, o) {
    var s = texte(c);
    return (RANG[c.o] < 5 && !(c.o === o && (o === '∧' || o === '∨'))) ? '(' + s + ')' : s;
  }
  function texte(n) {
    if (n.o === 'v') return n.n;
    if (n.o === '⊥') return '⊥';
    if (n.o === '¬') return '¬' + (RANG[n.a.o] < 5 ? '(' + texte(n.a) + ')' : texte(n.a));
    return entoure(n.a, n.o) + ' ' + n.o + ' ' + entoure(n.b, n.o);
  }
  function vaut(n, e) {
    switch (n.o) {
      case 'v': return e[n.n];
      case '⊥': return false;
      case '¬': return !vaut(n.a, e);
      case '∧': return vaut(n.a, e) && vaut(n.b, e);
      case '∨': return vaut(n.a, e) || vaut(n.b, e);
      case '→': return !vaut(n.a, e) || vaut(n.b, e);
      default: return vaut(n.a, e) === vaut(n.b, e);
    }
  }
  function parties(n, vars, cols) {
    if (n.o === 'v') { if (vars.indexOf(n.n) < 0) vars.push(n.n); return; }
    if (n.o === '⊥') return;
    parties(n.a, vars, cols); if (n.b) parties(n.b, vars, cols);
    var s = texte(n);
    for (var k = 0; k < cols.length; k++) if (cols[k].s === s) return;
    cols.push({ s: s, n: n });
  }
  function cellule(balise, contenu, classe) { var c = document.createElement(balise); c.textContent = contenu; if (classe) c.className = classe; return c; }
  function calcule() {
    var s = champ.value;
    sortie.textContent = '';
    if (!s.replace(/\s/g, '')) { verdict.textContent = ''; return; }
    var arbre;
    try { arbre = analyse(s); } catch (err) { verdict.textContent = 'Formule illisible, car ' + err.message + '.'; return; }
    var vars = [], cols = [];
    parties(arbre, vars, cols);
    vars.sort(function (a, b) { return a.toLowerCase() < b.toLowerCase() ? -1 : 1; });
    if (vars.length > 5) { verdict.textContent = 'La table est limitée à cinq propositions.'; return; }
    if (!cols.length) cols.push({ s: texte(arbre), n: arbre });
    if (cols.length > 7) cols = [cols[cols.length - 1]];
    var lignes = 1 << vars.length, vraies = 0;
    var table = document.createElement('table'); table.className = 'lg-tv'; var tete = document.createElement('thead'), corps = document.createElement('tbody'), tr = document.createElement('tr');
    vars.forEach(function (v) { var c = cellule('th', v); c.scope = 'col'; tr.appendChild(c); });
    cols.forEach(function (c, k) { var fin = k === cols.length - 1 && cols.length > 1; var h = cellule('th', fin ? 'la formule' : c.s, (k === 0 && vars.length ? 'lg-sep' : '') + (fin ? ' lg-res' : '')); h.scope = 'col'; if (fin) h.title = c.s; tr.appendChild(h); });
    tete.appendChild(tr); table.appendChild(tete);
    for (var l = 0; l < lignes; l++) {
      var env = {}, ligne = document.createElement('tr');
      vars.forEach(function (v, k) { env[v] = !((l >> (vars.length - 1 - k)) & 1); ligne.appendChild(cellule('td', env[v] ? 'V' : 'F', env[v] ? '' : 'lg-f')); });
      var dernier = true;
      cols.forEach(function (c, k) { dernier = vaut(c.n, env); ligne.appendChild(cellule('td', dernier ? 'V' : 'F', (dernier ? '' : 'lg-f') + (k === 0 && vars.length ? ' lg-sep' : ''))); });
      if (dernier) vraies++; else ligne.className = 'lg-contre';
      corps.appendChild(ligne);
    }
    table.appendChild(corps); sortie.appendChild(table);
    var cas = lignes > 1 ? 'les ' + lignes + ' cas' : 'son seul cas';
    if (vraies === lignes) verdict.textContent = 'Vraie dans ' + cas + '. C\'est une loi logique.';
    else if (vraies === 0) verdict.textContent = 'Fausse dans ' + cas + '. C\'est une contradiction.';
    else verdict.textContent = 'Vraie dans ' + vraies + ' cas sur ' + lignes + '. Ce n\'est pas une loi, et ' + (lignes - vraies > 1 ? 'les lignes teintées en donnent les contre-exemples.' : 'la ligne teintée en donne le contre-exemple.');
  }
  choix.addEventListener('change', function () { champ.value = choix.value; calcule(); });
  champ.addEventListener('input', calcule);
  racine.querySelector('.lg-touches').addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('button') : null; if (!b) return;
    if (b.getAttribute('data-efface')) { champ.value = ''; }
    else {
      var signe = b.getAttribute('data-signe'), a = champ.selectionStart, z = champ.selectionEnd;
      if (a == null) { a = z = champ.value.length; }
      champ.value = champ.value.slice(0, a) + signe + champ.value.slice(z);
      var p = a + signe.length; champ.focus(); try { champ.setSelectionRange(p, p); } catch (err) {}
    }
    calcule(); if (b.getAttribute('data-efface')) champ.focus();
  });
  champ.value = choix.value; calcule();
})();
</script>

Exercice
{: .lg-exo }

Dresser à la main la table de \((p \lor q) \land \neg(p \land q)\), l'alternative au sens strict de Renouvier, puis la comparer à celle que calcule l'outil. À quelles lignes la formule est-elle vraie ?

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

Aux deux lignes où une seule des deux propositions est vraie. La formule est fausse quand \(p\) et \(q\) sont vrais ensemble et quand ils sont faux ensemble, ce que Renouvier demande de deux membres qui « ne sont ni vraies ensemble, ni fausses ensemble » ([t. II, p. 194][pe2-35]).

</details>

## 3. Tirer une conclusion

### Quatre règles

Une *règle d'inférence* est une forme de raisonnement valide. Le signe \(\vdash\) sépare ce dont on part de ce que l'on conclut, de sorte que « \(p \rightarrow q,\ p \vdash q\) » se lit « de \(p \rightarrow q\) et de \(p\), on conclut \(q\) ». Quatre règles suffisent à presque tous les arguments de cette page. Renouvier les expose dans la troisième partie du *Premier Essai*.

<div class="lg-regles" markdown="1">

| Règle | Forme | Dans les termes de Renouvier |
|:---|:---|:---|
| *Modus ponens* | \(p \rightarrow q,\ p \vdash q\) | « Si *A* est, *B* est ; or *A* est, donc *B* est. » ([t. II, p. 195][pe2-35]) |
| *Modus tollens* | \(p \rightarrow q,\ \neg q \vdash \neg p\) | « *A* étant, par là même *B* est ; or *B* n'est pas, donc *A* n'est pas. » ([p. 191][pe2-35]) |
| Disjonction | \(p \lor q,\ \neg p \vdash q\) | « lorsqu'il est établi que *A n'est pas B*, on conclut : *A est C* » ([p. 194][pe2-35]) |
| Enchaînement | \(p \rightarrow q,\ q \rightarrow r \vdash p \rightarrow r\) | « *Le contenu du contenu est contenu dans le contenant.* » ([p. 102][pe2-34]) |

</div>

Une règle est valide quand l'implication qui mène de ses prémisses réunies à sa conclusion est une loi logique. Le *modus ponens* correspond ainsi à la loi \(((p \rightarrow q) \land p) \rightarrow q\), que l'outil de la leçon 2 permet de vérifier.

Renouvier appelle « réduction à l'absurde » la deuxième de ces règles ([t. II, p. 191][pe2-35]). L'usage actuel la nomme *modus tollens* et réserve le premier nom au cas, étudié à la leçon 4, où la conséquence tirée est une contradiction.

### Écrire une démonstration

Une *démonstration* est une suite de lignes numérotées, dont chacune est soit posée, soit tirée de lignes précédentes par une règle que l'on nomme. Renouvier en donne un exemple de géométrie, celui d'un polygone dont la somme des angles vaut deux droits :

> le polygone n'étant pas triangle, la somme de ses angles, par là même, est autre que deux droits (ce qu'il faut établir d'ailleurs) ; mais cette somme est deux droits, donc il est faux que le polygone ne soit pas triangle. Donc il est triangle.
>
> [*Premier Essai*, t. II, p. 191-192][pe2-35]
> {: .lg-ref }

Notons \(T\) la proposition « le polygone est un triangle » et \(D\) la proposition « la somme de ses angles vaut deux droits ». Les lettres sont choisies pour un raisonnement et ne valent que pour lui ; chaque démonstration de cette page commence par dire ce que les siennes désignent.

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(\neg T \rightarrow \neg D\) | si le polygone n'est pas un triangle, la somme de ses angles diffère de deux droits | <span class="lg-st lg-st--pose">posé</span> « ce qu'il faut établir d'ailleurs » |
| 2 | \(D\) | la somme vaut deux droits | <span class="lg-st lg-st--pose">posé</span> |
| 3 | \(\neg\neg T\) | il est faux que le polygone ne soit pas un triangle | <span class="lg-st lg-st--deduit">déduit</span> *modus tollens*, lignes 1 et 2, \(D\) niant \(\neg D\) |
| 4 | \(T\) | le polygone est un triangle | <span class="lg-st lg-st--deduit">déduit</span> double négation, ligne 3 |

</div>

Le passage de la ligne 3 à la ligne 4 applique une remarque que Renouvier fait juste avant : « Démontrer la fausseté d'une proposition, c'est (en vertu du principe d'identité) démontrer la vérité de sa contradictoire. » ([p. 191][pe2-35]) La démonstration ne vaut que ce que valent ses deux premières lignes, et il le signale lui-même pour la première.

### La contraposée et la réciproque

Deux formules sont *équivalentes* quand elles ont la même valeur à chaque ligne de leur table, ce que note le signe \(\leftrightarrow\). L'implication \(p \rightarrow q\) équivaut à sa *contraposée* \(\neg q \rightarrow \neg p\). Elle n'équivaut pas à sa *réciproque* \(q \rightarrow p\).

Renouvier applique les deux remarques, en 1901, au rapport de deux thèses, le finitisme (toute collection réelle forme un nombre fini, noté \(F\)) et le déterminisme absolu (noté \(D\)) :

> Le finitisme implique donc la négation du déterminisme absolu, s'accorde avec le libre arbitre et l'accident. Mais la réciproque n'est pas vraie. L'indéterminisme n'implique pas logiquement la négation de l'infini actuel.
>
> [*Dilemmes*, p. 257][dil-73]
> {: .lg-ref }

Il affirme donc \(F \rightarrow \neg D\) et refuse \(\neg D \rightarrow F\). Cinq pages plus loin, le même lien se lit dans l'autre sens : « la théorie déterministe […] implique analytiquement l'infinitisme » ([p. 262][dil-74]), soit \(D \rightarrow \neg F\). Les deux phrases disent la même chose, puisque la seconde formule est la contraposée de la première.

Le mot « s'accorde » marque un lien plus faible que l'implication. Deux thèses s'accordent quand leur réunion n'entraîne aucune contradiction, sans que l'une oblige à admettre l'autre.

### Deux formes fautives

La première conclut de \(p \rightarrow q\) et de \(q\) à \(p\). Elle est invalide, car \(q\) peut être vrai sans que \(p\) le soit, et c'est le cas que Renouvier décrit en écrivant que « la vérité de la conclusion n'entraîne point celle des prémisses ». La seconde conclut de \(p \rightarrow q\) et de \(\neg p\) à \(\neg q\). Le passage cité plus haut l'écarte, puisque le déterminisme implique l'infini actuel sans que l'indéterminisme en implique la négation.

Exercice
{: .lg-exo }

Vérifier dans l'outil de la leçon 2 que les formes « *modus ponens* » et « *modus tollens* » sont des lois, et que la forme « affirmation du conséquent » n'en est pas une. Quelle ligne de la table fournit le contre-exemple ?

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

La ligne où \(p\) est faux et \(q\) vrai. Les deux prémisses \(p \rightarrow q\) et \(q\) y sont vraies, la conclusion \(p\) y est fausse.

</details>


## 4. La réduction à l'absurde

### La règle

Pour établir \(\neg p\), on suppose \(p\), on en tire une contradiction, puis on rejette la supposition. Le signe \(\bot\) note la contradiction, c'est-à-dire la réunion d'une proposition et de sa négation. La règle repose sur le principe de contradiction, comme Renouvier le dit de la forme voisine qu'il décrit : « Cette conclusion repose sur ce que *B* ne peut pas tout à la fois être et ne pas être » ([t. II, p. 191][pe2-35]).

### L'espace n'est pas une chose en soi

La première partie du *Premier Essai* soutient qu'il n'existe pas de chose en soi pour la connaissance. Une *chose en soi* serait ce que l'on croit « pouvoir poser à part de toute représentation » ([t. I, p. 41][pe1-6]). Au chapitre VII, Renouvier accorde à ses adversaires l'existence de telles choses, dans un but qu'il déclare : « notre but est de faire apparaître l'absurdité, l'impossibilité de cette dernière hypothèse » ([p. 44][pe1-7]). Il s'appuie pour cela sur deux principes.

Le premier veut que la chose en soi, si elle existe, ait les caractères de ce que nous nous représentons sous son nom. Renouvier l'appelle plus loin « principe de conformité du sujet avec l'objet représenté » ([p. 64][pe1-11]). Le second est le « principe du nombre » ([p. 47][pe1-7]). Il affirme que des choses qui existent ensemble composent un tout, et qu'« avec un tout donné, un nombre est toujours donné », c'est-à-dire l'un « des nombres déterminés, différents de tous autres nombres » ([p. 46][pe1-7]).

La preuve vient au chapitre VIII :

> L'espace envisagé dans la représentation a pour caractère essentiel la divisibilité ; l'espace, chose en soi, doit donc avoir des parties, et des parties effectives qui sont aussi des choses en soi : la conformité de la chose et du représenté l'exige. Mais l'espace est aussi toujours et partout homogène, de sorte que s'il a des parties, ses parties elles-mêmes en ont. Donc la division de l'espace est sans terme, et cela, soit qu'il s'agisse de l'espace total ou de ce qu'on appelle une étendue finie. Donc, tout nombre assigné ou assignable en fait des parties de l'espace, est impropre à nous donner le nombre effectif de ces parties. Donc enfin, l'espace, chose en soi, se compose de choses sans nombre, et il existe des choses réelles, actuelles, qui ne sont pas en nombre déterminé, ce qui est absurde.
>
> [*Premier Essai*, t. I, p. 50][pe1-8]
> {: .lg-ref }

### La mise en forme

Quatre lettres suffisent.

- \(E\) : l'espace est une chose en soi.
- \(P\) : l'espace a des parties effectives, qui sont elles-mêmes des choses en soi.
- \(S\) : toute partie de l'espace a elle-même des parties, sans terme.
- \(I\) : il existe des choses réelles, actuelles, qui ne sont pas en nombre déterminé.

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(E \rightarrow P\) | si l'espace est une chose en soi, il a des parties effectives | <span class="lg-st lg-st--pose">posé</span> conformité, l'espace représenté étant divisible |
| 2 | \(P \rightarrow S\) | s'il a des parties, ses parties en ont, sans terme | <span class="lg-st lg-st--pose">posé</span> homogénéité |
| 3 | \(S \rightarrow I\) | des parties effectives sans terme sont des choses sans nombre déterminé | <span class="lg-st lg-st--pose">posé</span> aucun nombre assigné ne les épuise |
| 4 | \(\neg I\) | des choses réelles sont toujours en nombre déterminé | <span class="lg-st lg-st--pose">posé</span> principe du nombre |
| 5 | \(E\) | l'espace est une chose en soi | <span class="lg-st lg-st--suppose">supposé</span> la thèse de l'adversaire |
| 6 | \(P\) | il a des parties effectives | <span class="lg-st lg-st--deduit">déduit</span> *modus ponens*, lignes 1 et 5 |
| 7 | \(S\) | sa division est sans terme | <span class="lg-st lg-st--deduit">déduit</span> *modus ponens*, lignes 2 et 6 |
| 8 | \(I\) | il existe des choses sans nombre déterminé | <span class="lg-st lg-st--deduit">déduit</span> *modus ponens*, lignes 3 et 7 |
| 9 | \(\bot\) | contradiction | <span class="lg-st lg-st--deduit">déduit</span> lignes 4 et 8 |
| 10 | \(\neg E\) | l'espace n'est pas une chose en soi | <span class="lg-st lg-st--deduit">déduit</span> réduction à l'absurde, qui rejette la ligne 5 |

</div>

La démonstration est valide. Elle établit que les propositions des lignes 1 à 5 ne peuvent être vraies ensemble, et rien de plus. La logique ne désigne pas celle qu'il faut abandonner. Renouvier abandonne \(E\) ; un adversaire peut conserver \(E\) s'il refuse l'une des quatre premières lignes.

### Trois issues, et ce que Renouvier leur répond

**Nier la divisibilité** (ligne 1). L'espace en soi serait un et sans parties. Renouvier répond qu'alors « il n'y a rien de commun entre ce dernier et l'espace représenté qui est essentiellement composé, divisible, relatif » ([p. 51][pe1-8]). L'issue coûte la conformité, sans laquelle le mot « espace » ne désigne plus rien de connu.

**Tenir les parties pour seulement possibles** (lignes 1 et 3). La distinction de l'acte et de la puissance donne à l'espace des parties actuelles en nombre déterminé, et des parties « en puissance » qui « ne forment aucun nombre, ce qui n'a rien de contradictoire » ([p. 52][pe1-8]). Renouvier accorde la distinction tant qu'il s'agit de la représentation, puisque « toute la difficulté serait levée si nous n'avions pas à sortir de la représentation ». Il la refuse pour une chose en soi, dont les parties n'attendraient pas qu'un corps les occupe pour exister, et conclut par une alternative :

> Il faut prendre un parti, il faut choisir entre l'hypothèse d'une infinité actuelle de choses en soi et celle d'un nombre infini de représentations possibles.
>
> [*Premier Essai*, t. I, p. 53][pe1-8]
> {: .lg-ref }

**Refuser le principe du nombre** (ligne 4). L'adversaire soutiendra alors « qu'il existe une infinité de choses, et une infinité actuelle » ([p. 53][pe1-8]). Renouvier lui objecte qu'un tel nombre serait « un nombre qui n'est pas un nombre » ([p. 54][pe1-8]).

### Ce qui porte la conclusion

Deux appuis portent la conclusion, et Renouvier les distingue dans les observations du chapitre VII.

Le premier est la ligne 4. Celui qui admet, comme Leibniz, un tout dont les parties sont sans fin « ne se contredit pas dans les termes » ([p. 48][pe1-7]). Il ne se contredit que si le nombre est une loi de toute pensée. Renouvier le soutient, et tient pour « une gageure impossible » de penser hors de cette loi ([p. 49][pe1-7]). Il dit ailleurs à quel titre il reçoit les lois de ce genre, qu'il nomme catégories : « J'arrive aux catégories empiriquement ; je les fixe par hypothèse, et je les propose pour être vérifiées. » ([*Deuxième Essai*, t. I, p. 2][de1-1])

Le second est le dernier pas, qui va de la contradiction au rejet de l'hypothèse. Il suppose que ce qui est contradictoire pour la pensée ne peut exister. Un adversaire peut le refuser et soutenir « que des attributs contradictoires conviennent à un même sujet », ce que Renouvier appelle « la contradiction érigée en méthode » ([p. 49][pe1-7]). Aucune démonstration n'atteint cet adversaire, puisque toute démonstration emploie le principe qu'il rejette. Renouvier demande donc qu'on le lui accorde :

> Qu'on me permette, en attendant, le libre usage d'un postulat, s'il faut le nommer ainsi, sans l'emploi duquel les philosophes même qui prétendent en infirmer la valeur ne parviendraient pas à exposer leurs propres conceptions.
>
> [*Premier Essai*, t. I, p. 49-50][pe1-7]
> {: .lg-ref }

La réduction à l'absurde prouve donc sous deux conditions, le principe du nombre et l'application du principe de contradiction aux choses. Renouvier les tient pour des lois de la pensée et reconnaît que la seconde a rang de postulat.

### La même forme, trois autres fois

Les chapitres IX à XI du *Premier Essai* répètent le raisonnement pour le temps, la matière et le mouvement. Le *Formulaire* le résume en une phrase :

> L'espace, le temps, la matière, le mouvement, s'ils étaient en soi, impliqueraient le continu en soi, et par suite un nombre infini de parties en soi de ce continu, ce qui est absurde, parce que l'infini et le nombre sont contradictoires entre eux
>
> [*Premier Essai*, t. III, p. 270][pe3-form]
> {: .lg-ref }

Exercice
{: .lg-exo }

Retrouver dans cette phrase l'hypothèse à réfuter, les deux implications et la prémisse d'où vient la contradiction.

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

L'hypothèse est « s'ils étaient en soi ». Les implications sont « impliqueraient le continu en soi » et « par suite un nombre infini de parties en soi ». La prémisse est « l'infini et le nombre sont contradictoires entre eux ». La conformité n'est plus nommée ; elle est contenue dans la première implication.

</details>

## 5. La définition du nombre

### Définition, principe, équivoque

Une *définition* fixe le sens d'un mot. Elle se note \(:=\) et n'est ni vraie ni fausse. Renouvier écrit que « toute définition première est une tautologie » ([*Premier Essai*, t. I, p. 3][pe1-1]). Un *principe* est au contraire une proposition, que l'on tient pour vraie sans la démontrer. La différence compte dans une discussion. On répond à un principe en le niant ; on répond à une définition en en proposant une autre.

Un mot pris en deux sens dans un même raisonnement produit une *équivoque*. Le raisonnement garde l'apparence d'une forme valide et cesse de l'être, puisqu'une lettre doit désigner la même proposition à chacune de ses occurrences. C'est la condition « sous le même rapport » de la leçon 2.

### Le principe du nombre, en deux propositions

Renouvier définit le nombre comme « le tout d'unités » ([t. I, p. 256][pe1-29]) et le nombre déterminé comme le résultat d'une addition d'unités une à une. Il ajoute : « La série des nombres est indéfinie » ([p. 257][pe1-29]). En 1901, le principe reçoit sa formule la plus nette, comme thèse du troisième dilemme :

> Toute composition réelle de parties distinctes réelles forme un tout déterminé qui est le nombre fini de ces parties composantes considérées comme des unités.
>
> [*Dilemmes*, p. 249][dil-72]
> {: .lg-ref }

La ligne 4 de la leçon précédente réunit donc deux propositions.

- \(N_1\) : toute collection réelle de choses distinctes forme un tout, et ce tout a un nombre.
- \(N_2\) : tout nombre est déterminé, c'est-à-dire fini.

De \(N_1\) et de \(N_2\), il suit par enchaînement que toute collection réelle est finie.

### L'objection de Couturat (1896)

Louis Couturat consacre à ce principe un dialogue entre un finitiste et un infinitiste, dans *De l'infini mathématique*. Le finitiste y dit de la métaphysique de l'école néo-criticiste qu'elle « repose uniquement sur l'impossibilité du nombre infini concret » ([p. 457][cout]). L'infinitiste lui répond en séparant les deux propositions :

> Votre raisonnement suppose, d'une part, qu'il n'y a pas d'autres nombres entiers possibles que les nombres *finis* contenus dans la suite naturelle ; d'autre part, que toute multitude donnée a un nombre, et que toute collection d'unités est un nombre entier. Il faudrait pourtant choisir entre ces deux conceptions du nombre entier. Ou bien vous appelez *nombre entier* toute collection d'unités, et alors la collection dont nous parlons aura un nombre entier qui ne sera aucun des nombres finis, et par conséquent un nombre infini ; ou bien vous n'admettez pas d'autres nombres entiers que ceux de la suite naturelle, et alors vous ne pourrez plus exiger que toute collection ait un nombre entier.
>
> [Couturat, *De l'infini mathématique*, p. 459][cout]
> {: .lg-ref }

L'objection a la forme d'un dilemme, étudiée à la leçon 6, et elle dénonce une équivoque. Au sens large, où « nombre » désigne toute collection d'unités, \(N_1\) est vrai et \(N_2\) cesse de l'être. Au sens étroit, où le mot désigne les seuls termes de la suite 1, 2, 3…, \(N_2\) est vrai et \(N_1\) demande une preuve. L'enchaînement ne vaut que si le mot garde le même sens dans les deux propositions.

### La réponse de 1899

Renouvier et Louis Prat répondent dans *La Nouvelle Monadologie*. Ils reprochent à la doctrine de l'infini d'introduire dans les mathématiques, « sous la forme d'une définition, l'abandon du jugement analytique qui en était réputé le fondement » ([p. 148][nm-69]). Leur note 65 ([p. 172][nm-notes]) nomme la définition visée, que Couturat expose d'après Georg Cantor, et lui oppose l'axiome d'Euclide « Le tout est plus grand que la partie ». La définition se lit ainsi chez Couturat :

> Un ensemble est dit *infini*, quand il est équivalent à une partie intégrante de lui-même. Il est dit *fini* dans le cas contraire.
>
> [Couturat, *De l'infini mathématique*, p. 618][cout-note]
> {: .lg-ref }

Un ensemble infini a donc, par définition, autant d'éléments que l'une de ses parties. Or le *Premier Essai* compte la proposition « *La partie est moindre que le tout* » parmi les jugements analytiques, vrais par le seul sens de leurs termes ([t. I, p. 238][pe1-27]).

### Ce que la forme montre

Les deux adversaires raisonnent validement et ne partagent pas leurs prémisses. Couturat reçoit une définition qui fait de l'égalité d'un tout et de sa partie la marque de l'infini. Renouvier tient l'inégalité du tout et de la partie pour un jugement analytique, qu'aucune définition ne peut suspendre. Le désaccord porte sur une définition et sur le statut d'un axiome ; les déductions sont hors de cause. La mise en forme le localise, et elle explique qu'aucun des deux ne puisse réfuter l'autre à partir de prémisses communes. Renouvier l'accorde en 1901 aux doctrines infinitistes, qu'il juge contraires aux principes de toute démonstration :

> Toutes ces doctrines étant fondées sur la violation systématique des principes dont dépend toute démonstration possible, elles possèdent le privilège d'être logiquement irréfutables.
>
> [*Dilemmes*, p. 259][dil-73]
> {: .lg-ref }

La ligne 4 garde donc son statut. Elle est posée.

## 6. Le raisonnement par cas et le dilemme

### La règle

Lorsque deux cas épuisent les possibilités et que chacun mène à la même conclusion, cette conclusion est acquise sans qu'il faille savoir lequel des deux est le vrai. La règle s'écrit \(p \lor q,\ p \rightarrow r,\ q \rightarrow r \vdash r\). Renouvier la décrit et en donne un exemple :

> Ce mode d'argument se construit ainsi : *A* est *B* ou non *B* ; or d'un côté *B* est *C*, et d'un autre côté non *B* est *C* ; donc *A* est *C*. […] Exemple : Ou la philosophie peut conduire au vrai, ou elle ne peut pas ; si elle peut conduire au vrai, on doit l'étudier ; si elle ne peut, on doit l'étudier encore ; donc on doit étudier la philosophie.
>
> [*Premier Essai*, t. II, p. 200][pe2-35]
> {: .lg-ref }

Notons \(V\) la proposition « la philosophie peut conduire au vrai » et \(O\) la proposition « on doit étudier la philosophie ».

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(V \lor \neg V\) | la philosophie peut conduire au vrai, ou elle ne le peut pas | <span class="lg-st lg-st--loi">loi</span> principe de l'alternative |
| 2 | \(V \rightarrow O\) | si elle le peut, on doit l'étudier | <span class="lg-st lg-st--pose">posé</span> |
| 3 | \(\neg V \rightarrow O\) | si elle ne le peut pas, on doit l'étudier encore | <span class="lg-st lg-st--pose">posé</span> |
| 4 | \(O\) | on doit étudier la philosophie | <span class="lg-st lg-st--deduit">déduit</span> dilemme, lignes 1, 2 et 3 |

</div>

Renouvier marque ce qui sépare cette forme de la réduction à l'absurde : « Il ne fait pas connaître lequel est le vrai, comme la réduction à l'absurde. Mais, de ces données contraires et incertaines, il fait ressortir, sans en adopter aucune, une certaine conclusion. » ([t. II, p. 201][pe2-35])

### Les choses sont des phénomènes pour la connaissance

Le chapitre XV du *Premier Essai* résume par un dilemme toute la critique de la chose en soi :

> ou nous parlons des choses (de quoi parlerions-nous ?) en tant qu'elles représentent et sont représentées, sous forme objective ou subjective d'ailleurs ; ou nous parlons des choses en tant qu'elles ont de tout autres rapports, ou qu'elles n'en ont aucun ; mais *en tant qu'elles représentent et sont représentées*, les choses se confondent avec les représentations ; et *en tant qu'elles ont de tout autres rapports ou qu'elles n'en ont aucun*, elles n'apparaissent pas et sont comme n'étant pas ; donc les choses sont des phénomènes quant à la connaissance, et les phénomènes sont les choses.
>
> [*Premier Essai*, t. I, p. 95][pe1-15]
> {: .lg-ref }

Notons \(R\) la proposition « on parle des choses en tant qu'elles représentent et sont représentées », \(C\) la proposition « les choses se confondent avec les représentations » et \(Z\) la proposition « les choses n'apparaissent pas et sont comme n'étant pas ».

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(R \lor \neg R\) | on parle des choses comme représentées, ou autrement | <span class="lg-st lg-st--loi">loi</span> principe de l'alternative |
| 2 | \(R \rightarrow C\) | représentées, elles se confondent avec les représentations | <span class="lg-st lg-st--defini">défini</span> sens du mot représentation |
| 3 | \(\neg R \rightarrow Z\) | autrement, elles n'apparaissent pas | <span class="lg-st lg-st--pose">posé</span> |
| 4 | \(C \lor Z\) | elles sont des représentations, ou elles sont comme n'étant pas | <span class="lg-st lg-st--deduit">déduit</span> dilemme à deux conclusions, lignes 1, 2 et 3 |

</div>

La règle employée à la ligne 4 est une variante de la précédente, \(p \lor q,\ p \rightarrow r,\ q \rightarrow s \vdash r \lor s\). La conclusion de Renouvier s'en tire par la règle de disjonction. D'une chose qui apparaît, \(Z\) est faux, et il reste \(C\). Tout ce qui compte pour la connaissance est donc représentation, et la conclusion a la portée que dit le texte, « quant à la connaissance ». Renouvier l'avait précisé au chapitre VI : « Quand je dis *n'existent pas*, j'entends pour la connaissance au moins possible. S'il est une autre existence, en la négligeant, que négligeons-nous ? » ([t. I, p. 41][pe1-6])

Le *Premier Essai* contient ainsi, sur la chose en soi, deux conclusions de force inégale. Le dilemme, qui ne suppose pas le principe du nombre, établit qu'une chose en soi n'est rien pour la connaissance. La réduction à l'absurde de la leçon 4, qui le suppose, établit que l'espace, le temps, la matière et le mouvement en soi sont contradictoires.

### La matière, par dilemme et par l'absurde

Le chapitre X combine le dilemme et la réduction à l'absurde. Si la matière est une chose en soi, elle est divisible sans bornes ou elle est faite d'atomes. Le premier cas est vite jugé : « Les parties de la matière sont en nombre infini, nombre qui n'est pas nombre, ce qui est contradictoire. » ([t. I, p. 61][pe1-10]) Dans le second, l'atome étendu est représenté divisible, et la conformité lui donne « des parties effectives, actuelles, quoique non divisées », qui « en contiennent d'autres » ([p. 63][pe1-10]). Les deux cas mènent au nombre infini, que le principe du nombre exclut. La matière n'est donc pas une chose en soi.

### Quand un dilemme serre-t-il ?

La règle exige que les deux cas épuisent les possibilités. La condition est remplie d'elle-même quand l'alternative oppose une proposition à sa négation, puisque \(p \lor \neg p\) est une loi. Elle doit être établie dans les autres cas, et Renouvier s'adresse lui-même l'objection en 1901 : « On pourrait objecter que le dilemme ne serre pas, et qu'il y a une troisième alternative » ([*Dilemmes*, p. 248][dil-72]).

### Deux sens du mot

Les *Dilemmes* distinguent deux emplois du mot. Dans l'argument « d'ordre courant », la disjonction sert à montrer que « le choix est indifférent à la conclusion » ([p. 12][dil-6]). Dans une philosophie critique, le dilemme est une alternative :

> l'opposition mutuelle de deux thèses philosophiques telles, que l'acceptation ou la répudiation de l'une, avec ses corollaires, entraîne la négation ou l'affirmation de l'autre, sans qu'aucune des deux puisse être réfutée à l'aide de principes avoués par les deux parties qui les soutiennent
>
> [*Dilemmes*, p. 11-12][dil-6]
> {: .lg-ref }

Le premier emploi est une règle d'inférence, qui conclut. Le second pose deux thèses dont l'une est la négation de l'autre et qu'aucune prémisse commune ne départage ; de tels dilemmes « réclament une décision » ([p. 12][dil-6]). Les leçons 9 et 10 en donnent les exemples.

Exercice
{: .lg-exo }

Mettre en forme l'objection de Couturat lue à la leçon 5. On notera \(L\) la proposition « on appelle nombre entier toute collection d'unités », \(E\) la proposition « on n'admet d'autres nombres entiers que ceux de la suite naturelle », \(A\) la proposition « la collection dont parle Couturat a un nombre infini » et \(B\) la proposition « on ne peut plus exiger que toute collection ait un nombre entier ». Quelle règle l'objection emploie-t-elle ?

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

L'objection pose \(L \lor E\), \(L \rightarrow A\) et \(E \rightarrow B\), et conclut \(A \lor B\). C'est le dilemme à deux conclusions. Chacune des deux conclusions contredit l'une des propositions que réunit le principe du nombre, \(A\) la proposition \(N_2\) et \(B\) la proposition \(N_1\).

</details>

## 7. Les quantificateurs

### Les quatre propositions

Les lettres \(p\) et \(q\) traitent une proposition comme un bloc. Elles ne montrent pas ce qui lie « tout homme est mortel » à « quelque homme est mortel ». La logique des *quantificateurs* ouvre la proposition. Elle écrit \(M(x)\) pour « \(x\) est un \(m\) », \(\forall x\) pour « pour tout \(x\) » et \(\exists x\) pour « il existe au moins un \(x\) ».

Renouvier distingue quatre propositions simples et leur donne à chacune une équation : « La proposition universelle affirmative sera nettement représentée par l'équation *m* = *eq*, qu'il faut énoncer *m est espèce de q* » ([*Premier Essai*, t. II, p. 14][pe2-33]). La lettre *e* y marque « une espèce variable et un nombre indéterminé » ([p. 15][pe2-33]).

| Proposition | Exemple de Renouvier | Son équation | Notation actuelle |
|:---|:---|:---|:---|
| universelle affirmative | Tout homme est chevelu | *m* = *eq* | \(\forall x\,(M(x) \rightarrow Q(x))\) |
| particulière affirmative | Quelques hommes ont les cheveux noirs | *em* = *eq* | \(\exists x\,(M(x) \land Q(x))\) |
| universelle négative | Nul homme n'est heureux | *m* = *e* (non *q*) | \(\forall x\,(M(x) \rightarrow \neg Q(x))\) |
| particulière négative | Quelques hommes ne sont pas justes | *em* = *e* (non *q*) | \(\exists x\,(M(x) \land \neg Q(x))\) |

Les exemples et les équations se lisent aux pages 12 à 15 du tome II. Les équations traitent la proposition comme une égalité entre des classes d'individus, quand la notation actuelle parle d'un individu quelconque. La première édition, en 1854, parle d'« équation symbolique » ([p. 168][pe1854]).

### Le syllogisme

Le syllogisme repose pour Renouvier sur un principe : « *L'espèce de l'espèce d'un genre est espèce de ce genre.* » ([t. II, p. 101][pe2-34]) Il le met aussitôt en équations : « C'est donc avec pleine rigueur que le syllogisme du genre peut toujours être exprimé par la formule mathématique : *m* = *eq*, *p* = *em*, *p* = *eq*. » ([p. 102][pe2-34]) L'exemple de la leçon 1 s'y range, avec *m* pour singe, *q* pour homme et *p* pour Européen. La notation actuelle le démontre en raisonnant sur un individu quelconque, noté \(a\).

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(\forall x\,(M(x) \rightarrow Q(x))\) | tout singe est homme | <span class="lg-st lg-st--pose">posé</span> |
| 2 | \(\forall x\,(P(x) \rightarrow M(x))\) | tout Européen est singe | <span class="lg-st lg-st--pose">posé</span> |
| 3 | \(M(a) \rightarrow Q(a)\) | si \(a\) est singe, \(a\) est homme | <span class="lg-st lg-st--deduit">déduit</span> instanciation, ligne 1 |
| 4 | \(P(a) \rightarrow M(a)\) | si \(a\) est Européen, \(a\) est singe | <span class="lg-st lg-st--deduit">déduit</span> instanciation, ligne 2 |
| 5 | \(P(a) \rightarrow Q(a)\) | si \(a\) est Européen, \(a\) est homme | <span class="lg-st lg-st--deduit">déduit</span> enchaînement, lignes 4 et 3 |
| 6 | \(\forall x\,(P(x) \rightarrow Q(x))\) | tout Européen est homme | <span class="lg-st lg-st--deduit">déduit</span> généralisation, \(a\) étant quelconque |

</div>

Deux règles s'ajoutent ici aux précédentes. L'*instanciation* accorde à chacun ce qui vaut de tous. Renouvier cite la formule scolastique qui lui correspond, le *dictum de omni* : « *Ce qui peut être affirmé d'une classe peut être affirmé de tout ce qui est renfermé dans la classe* » ([t. II, p. 139-140][pe2-34]). La *généralisation* étend à tous ce qui a été démontré d'un individu quelconque.

### Nier un « tous », nier un « quelques »

Deux équivalences règlent la négation des quantificateurs.

\[ \neg \forall x\, P(x) \;\leftrightarrow\; \exists x\, \neg P(x) \qquad\qquad \neg \exists x\, P(x) \;\leftrightarrow\; \forall x\, \neg P(x) \]

Nier que tous les hommes soient justes revient à affirmer que quelques-uns ne le sont pas. Affirmer que nul ne l'est serait dire davantage. Renouvier sépare de même la proposition *contradictoire* d'une autre et sa *contraire* : « le contradictoire n'est pas la même chose que le contraire » ([t. I, p. 248][pe1-28]).

Le signe \(\exists\) veut dire « au moins un ». Une formule qui commence par lui affirme une existence et se tait sur le nombre.

### L'ordre des quantificateurs

« Tout homme a une mère » s'écrit \(\forall x\, \exists y\, M(y, x)\). « Il existe une mère de tous les hommes » s'écrit \(\exists y\, \forall x\, M(y, x)\). La seconde formule entraîne la première ; la première n'entraîne pas la seconde.

### Propriétés, relations, catégories

Un prédicat à une place, comme \(M(x)\), exprime une propriété. Un prédicat à deux places, comme \(R(x, y)\), exprime une relation. La doctrine de Renouvier tient que connaître, c'est toujours rapporter, et le *Formulaire* en fait sa première conclusion :

> Ainsi, *Tout phénomène est donné par rapport à d'autres phénomènes.*
>
> [*Premier Essai*, t. III, p. 271][pe3-form]
> {: .lg-ref }

Avec \(P(x)\) pour « \(x\) est un phénomène » et \(R(x, y)\) pour « \(x\) est donné par rapport à \(y\) », la phrase s'écrit

\[ \forall x\,\bigl(P(x) \rightarrow \exists y\,(P(y) \land y \neq x \land R(x, y))\bigr). \]

Le *Premier Essai* nomme cette thèse le « principe de relativité » ([t. I, p. 113][pe1-17]), et les *Dilemmes* l'énoncent ainsi en 1901 : « *la nature de l'esprit est telle, que nulle connaissance ne peut être atteinte et formulée, et par conséquent nulle existence réelle conçue, autrement qu'à l'aide de ses relations, et, en elle-même, comme un système de relations* » ([p. 11][dil-5]).

Les catégories sont les relations les plus générales. Le *Deuxième Essai* les énumère avec leurs trois termes ([t. I, p. 1-2][de1-1]). Chacune unit deux termes opposés dans un troisième, que le *Formulaire* nomme leur synthèse ([t. III, p. 274-276][pe3-form]).

| Catégorie | Termes opposés | Synthèse |
|:---|:---|:---|
| relation | distinct, identique | déterminé |
| nombre | un, multiple | tout |
| position | point, espace | étendue |
| succession | instant, temps | durée |
| qualité | différence, genre | espèce |
| devenir | rapport, non-rapport | changement |
| causalité | acte, puissance | force |
| finalité | état, tendance | passion |
| personnalité | soi, non-soi | conscience |

Les termes opposés sont ceux d'une relation. Aucun n'est une propriété qu'une chose porterait à part de l'autre, ce que le *Formulaire* dit du nombre : « aucune chose n'est *une*, abstraction faite de toute multiplicité ; aucune n'est *multiple*, abstraction faite de toute unité ; mais toute chose est représentée comme un *tout* » ([p. 279][pe3-form]). Dire d'une chose qu'elle est une et multiple ne viole donc pas le principe de contradiction, qui n'interdit le même et l'autre que « sous le même rapport ». Renouvier conclut : « Donc, l'application directe des catégories ne conduit pas à des propositions contradictoires. » ([p. 279][pe3-form]) Les antinomies naissent quand un terme est détaché de son corrélatif et posé seul, « sous les noms d'infini, d'absolu, d'inconditionné, de chose en soi » ([p. 279-280][pe3-form]).

### Le monde n'est pas le terme d'un rapport

Si connaître est rapporter, le tout des phénomènes pose une difficulté, que le *Formulaire* énonce ainsi :

> la relation composant la synthèse totale, ou le tout du monde, existe toute entre ses propres éléments, cela par *définition* ; le monde n'est donc pas l'un des termes d'un rapport ; il n'est donc pas assignable, comme d'autres objets le sont, par l'établissement ou par les conséquences des rapports qui les enveloppent
>
> [*Premier Essai*, t. III, p. 280][pe3-form]
> {: .lg-ref }

Notons \(A(x)\) pour « \(x\) est assignable par la science », \(H(y, x)\) pour « \(y\) est un terme extérieur à \(x\), auquel \(x\) est rapporté », et \(m\) pour le monde.

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(\forall x\,(A(x) \rightarrow \exists y\, H(y, x))\) | assigner un objet, c'est le rapporter à un terme qui lui est extérieur | <span class="lg-st lg-st--pose">posé</span> principe de relativité |
| 2 | \(\neg \exists y\, H(y, m)\) | rien n'est extérieur au monde | <span class="lg-st lg-st--defini">défini</span> le monde est le tout des phénomènes |
| 3 | \(A(m) \rightarrow \exists y\, H(y, m)\) | si le monde est assignable, un terme lui est extérieur | <span class="lg-st lg-st--deduit">déduit</span> instanciation, ligne 1 |
| 4 | \(\neg A(m)\) | le monde n'est pas assignable par la science | <span class="lg-st lg-st--deduit">déduit</span> *modus tollens*, lignes 3 et 2 |

</div>

La conclusion borne la science sans nier son objet. Renouvier maintient que les phénomènes du monde « forment un tout et un nombre » ([p. 281][pe3-form]), et ajoute que « ce monde mesuré n'est pas mesurable en fait pour les êtres qui en font partie » ([p. 282][pe3-form]). La notation sépare les deux affirmations. Il existe un nombre des phénomènes, ce qu'un \(\exists\) suffit à écrire, et nul ne peut dire lequel.

### Le commencement et les causes premières

La thèse déterministe est une proposition universelle. Renouvier la formule en 1901 : « *Tout phénomène a des antécédents qui renferment sa cause* » ([*Dilemmes*, p. 178][dil-56]). Avec \(C(y, x)\) pour « \(y\) est un antécédent de \(x\) qui renferme sa cause », elle s'écrit \(\forall x\, \exists y\, C(y, x)\). Chaque antécédent étant lui-même un phénomène, il a les siens, et la série remonte sans premier terme. C'est ce que Renouvier nomme le « *procès à l'infini* » ([p. 178][dil-56]).

Le raisonnement qui la réfute réunit une réduction à l'absurde, comme à la leçon 4, et un *modus tollens*.

- \(G\) : tout phénomène a des antécédents qui renferment sa cause.
- \(U\) : la série des phénomènes passés n'a pas de premier terme.
- \(T\) : les phénomènes passés, réels, distincts et successifs, composent un tout donné.
- \(I\) : il existe des choses réelles qui ne sont pas en nombre déterminé.

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(T\) | les phénomènes passés composent un tout donné | <span class="lg-st lg-st--pose">posé</span> ils sont réels, distincts et successifs |
| 2 | \((U \land T) \rightarrow I\) | un tout donné sans premier terme n'a pas de nombre déterminé | <span class="lg-st lg-st--pose">posé</span> aucun nombre assigné ne l'épuise |
| 3 | \(\neg I\) | des choses réelles sont toujours en nombre déterminé | <span class="lg-st lg-st--pose">posé</span> principe du nombre |
| 4 | \(U\) | la série n'a pas de premier terme | <span class="lg-st lg-st--suppose">supposé</span> |
| 5 | \(U \land T\) | elle est sans premier terme et compose un tout donné | <span class="lg-st lg-st--deduit">déduit</span> conjonction, lignes 4 et 1 |
| 6 | \(I\) | il existe des choses sans nombre déterminé | <span class="lg-st lg-st--deduit">déduit</span> *modus ponens*, lignes 2 et 5 |
| 7 | \(\bot\) | contradiction | <span class="lg-st lg-st--deduit">déduit</span> lignes 3 et 6 |
| 8 | \(\neg U\) | la série a un premier terme | <span class="lg-st lg-st--deduit">déduit</span> réduction à l'absurde, qui rejette la ligne 4 |
| 9 | \(G \rightarrow U\) | si tout phénomène a sa cause dans un antécédent, la série n'a pas de premier terme | <span class="lg-st lg-st--pose">posé</span> lien que Renouvier dit analytique |
| 10 | \(\neg G\) | il est faux que tout phénomène ait sa cause dans un antécédent | <span class="lg-st lg-st--deduit">déduit</span> *modus tollens*, lignes 9 et 8 |

</div>

La ligne 5 réunit deux lignes acquises, selon la règle \(p,\ q \vdash p \land q\). Les deux conclusions se lisent dans le *Formulaire*. La ligne 8 est le commencement : « Nous devons poser en fait le premier commencement, parce qu'une suite indéfinie et effective de phénomènes antérieurs est contradictoire » ([t. III, p. 283][pe3-form]). La ligne 10 reçoit sa forme exacte de la négation d'un « tous ».

\[ \neg \forall x\, \exists y\, C(y, x) \;\leftrightarrow\; \exists x\, \forall y\, \neg C(y, x) \]

Il existe au moins un phénomène dont aucun antécédent ne renferme la cause, ce que le *Formulaire* dit ainsi : « le principe de contradiction oblige à admettre une ou plusieurs causes premières qui terminent la suite ascendante des événements » ([p. 284][pe3-form]).

**La portée de « une ou plusieurs ».** La formule obtenue commence par \(\exists\). Elle affirme une cause première au moins et se tait sur leur nombre, sur leur date et sur ce qu'elles déterminent. Renouvier énumère ces silences : « Toutefois nous ne pouvons nous fixer logiquement, ni sur leur condition d'unité ou de pluralité, ni sur les époques où elles apparaissent, ni sur la question de savoir si elles prédéterminent ou non, sans exception, les phénomènes possibles après elles. » ([p. 284][pe3-form]) Passer de « toute série a un premier terme » à « un même terme est le premier de toutes les séries » serait intervertir les quantificateurs, et le *Formulaire* ne fait pas ce pas.

Il penche pour la pluralité lorsqu'il en vient aux consciences premières, et son texte a varié sur ce point. En 1859, l'hypothèse d'une pluralité primitive de consciences « est donc la seule rationnelle, et la donnée des consciences actuelles la vérifie » ([*Deuxième Essai*, 1re édition, p. XIII][de1859-form]). En 1875, elle « semble donc la seule rationnelle, et la donnée des consciences actuelles s'y trouve conforme » ([*Premier Essai*, t. III, p. 289][pe3-form]). L'affirmation s'est atténuée d'une édition à l'autre, et l'unité de la cause première appartient à un état ultérieur du système, dont la page [Comment je suis arrivé à cette conclusion][evolution] retrace l'histoire.

**Ce qu'il faut refuser pour échapper à la conclusion.** La ligne 1 réunit trois conditions. Renouvier les nomme en 1901 et dit ce que coûte leur refus. Le monde des phénomènes, « en tant que réels, distincts les uns des autres, et réellement successifs, a eu un commencement », et, « dans le cas contraire, il faudrait ou que la division des phénomènes fût illusoire, ou que leur succession ne fût qu'une apparence » ([*Dilemmes*, p. 249-250][dil-72]). Cette issue est celle qu'il attribue à Spinoza : « En ce cas, et en ce cas seulement, l'infinitisme, cessant d'être réaliste, est conciliable avec le principe de contradiction. Mais la réalité disparaît du monde phénoménal. » ([p. 252][dil-72])

Exercice
{: .lg-exo }

Écrire en formules « tout phénomène a une cause » et « il y a une cause de tous les phénomènes », puis dire laquelle entraîne l'autre.

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

La première s'écrit \(\forall x\, \exists y\, C(y, x)\), la seconde \(\exists y\, \forall x\, C(y, x)\). La seconde entraîne la première. La première laisse à chaque phénomène sa propre cause et n'entraîne pas la seconde.

</details>

## 8. Le possible et le nécessaire

### Deux signes de plus

\(\Diamond p\) se lit « il est possible que \(p\) », et \(\Box p\) « il est nécessaire que \(p\) ». Chacun se définit par l'autre, puisque le nécessaire est ce dont la négation est impossible, soit \(\Box p \leftrightarrow \neg \Diamond \neg p\). Renouvier établit ces équivalences lorsqu'il réduit à quatre les seize propositions modales de la tradition ([*Premier Essai*, t. II, p. 411-412][pe2-38]).

| Propositions que Renouvier réunit | Sa formule | Notation actuelle |
|:---|:---|:---|
| « Il est possible que A soit B », « Il n'est pas nécessaire que A ne soit pas B » | *A est pouvant être B* | \(\Diamond p\), \(\neg \Box \neg p\) |
| « Il est impossible que A soit B », « Il est nécessaire que A ne soit pas B » | *A est ne pouvant être B* | \(\neg \Diamond p\), \(\Box \neg p\) |
| « Il est possible que A ne soit pas B », « Il n'est pas nécessaire que A soit B » | *A est pouvant n'être pas B* | \(\Diamond \neg p\), \(\neg \Box p\) |
| « Il est impossible que A ne soit pas B », « Il est nécessaire que A soit B » | *A est ne pouvant n'être pas B* | \(\neg \Diamond \neg p\), \(\Box p\) |

### Deux sens du possible

Renouvier sépare deux emplois du mot. Le premier exprime une ignorance : « *nous appelons possible, en ce sens, tout rapport que nous n'avons ni raison de poser, ni raison d'exclure* » ([t. II, p. 201][pe2-35]). Le second désigne des possibles réels, les futurs que rien ne détermine encore, et la logique laisse leur existence en suspens : « s'il existe de vrais futurs ambigus, question toute différente à examiner ailleurs, ils offrent au jugement de possibilité ses exemples les plus frappants et ses types » ([p. 417][pe2-38]).

La logique ne tranche pas entre un monde où tout est nécessaire et un monde où certains futurs sont ouverts. Renouvier conclut son analyse par une égalité : « le *nécessaire* et le *possible* se présentent à nous avec une même valeur logique » ([t. II, p. 387][pe2-38]). Les deux thèses du quatrième dilemme de 1901 se laissent écrire avec ces signes. La thèse de la liberté admet des actes qui sont « des actes délibérés d'option entre des déterminations possibles, contradictoires l'une à l'autre » ([*Dilemmes*, p. 252][dil-72]), soit des propositions \(p\) telles que \(\Diamond p \land \Diamond \neg p\). L'antithèse déterministe soutient qu'« il n'y eut de possible, à chaque instant et partout, que ce qui fut » ([p. 253][dil-72]), soit \(\Diamond p \rightarrow p\) pour toute proposition \(p\).

### Le contradictoire et l'incompréhensible

Le possible logique est ce qui n'entraîne aucune contradiction. Renouvier en fait la seule limite de la croyance. Les croyances, écrit le *Formulaire*, « sans prétendre dépasser ces bornes en s'obstinant dans l'affirmation d'objets que la raison a déclarés contradictoires, demeurent libres de s'étendre au delà et bien loin de ce que l'analyse peut ou pourra jamais atteindre » ([t. III, p. 290][pe3-form]).

Il s'ensuit deux degrés, que les *Dilemmes* séparent en 1901. Un premier commencement est admissible bien qu'on ne puisse en rendre raison ; l'infini actuel est exclu. La doctrine de l'infini actuel, écrit Renouvier, « n'est pas simplement *incompréhensible*, comme un fait premier doit l'être en vertu de sa définition, mais *inintelligible* » ([p. 277][dil-76]). En formules, l'incompréhensible reste un \(\Diamond p\) ; l'inintelligible est un \(\neg \Diamond p\).

### L'indéfini et l'infini

La distinction qui porte le principe du nombre s'écrit avec les signes de cette leçon et de la précédente. Notons \(D(n)\) la proposition « \(n\) choses au moins sont données ».

- L'*indéfini* : \(\forall n\, \Diamond D(n)\). Quel que soit le nombre, il est possible que ce nombre de choses soit donné.
- L'*infini actuel* : \(\forall n\, D(n)\). Les choses données dépassent tout nombre.

Renouvier affirme le premier et tient le second pour contradictoire, soit \(\neg \Diamond\, \forall n\, D(n)\). Les deux positions sont compatibles, car \(\forall n\, \Diamond D(n)\) n'entraîne pas \(\Diamond\, \forall n\, D(n)\). Comme pour l'ordre des quantificateurs, la place du signe change le sens. Renouvier le dit en 1901 :

> Les nombres possibles sont indéfinis ; mais l'indéfini est la négation de l'infini actuel dont il exclut par sa définition la possibilité, *étant lui-même la possibilité sans terme*.
>
> [*Dilemmes*, p. 250][dil-72]
> {: .lg-ref }

La distinction décide de l'avenir. Le *Formulaire* admet que les phénomènes se prolongent sans terme, à une condition : « les phénomènes peuvent sans contradiction se prolonger indéfiniment dans l'avenir, pourvu qu'ils ne soient pas posés par prédétermination, mais comme de simples possibles » ([t. III, p. 285][pe3-form]). Un avenir sans terme et prédéterminé serait donné tout entier, donc infini en acte. La question de l'infini rejoint ainsi celle du déterminisme, que la leçon 10 reprend.

Exercice
{: .lg-exo }

Écrire avec les deux signes « il n'est pas nécessaire que \(p\) » et « il est impossible que \(p\) », puis donner pour chacune la formule équivalente qui emploie l'autre signe.

<details class="lg-reponse" markdown="1">
<summary>Réponse</summary>

\(\neg \Box p\) équivaut à \(\Diamond \neg p\), et \(\neg \Diamond p\) à \(\Box \neg p\). Ce sont la troisième et la deuxième ligne du tableau de Renouvier.

</details>

## 9. La liberté, démontrée ou choisie

### Aucune des deux thèses ne se démontre

Le chapitre XIII du *Deuxième Essai* examine la liberté et juge que l'analyse penche en sa faveur. Renouvier demande aussitôt ce que vaut ce jugement :

> L'analyse fait pencher en faveur de la liberté, contre la nécessité, la balance du jugement. Mais de quel jugement ? D'un jugement libre, s'il est vrai que je délibère librement, et que je ne suis point prédéterminé à recueillir et à combiner bien ou mal les éléments de ma conviction. Alors c'est à la liberté qu'il appartient de déclarer si la liberté est ou non. Dans cette hypothèse, que peut être pour moi la certitude, et qu'est-ce encore qu'une probabilité ? Si, au contraire, je porte nécessairement un jugement que nécessairement d'autres rejettent, comme je sais qu'ils le font, et si nécessairement je me trompe, où sera le signe de mon erreur, où la preuve de la vérité ?
>
> [*Deuxième Essai*, t. II, p. 92-93][de2-13]
> {: .lg-ref }

Le passage est un dilemme au premier sens de la leçon 6. Notons \(L\) la proposition « je juge librement », \(N\) la proposition « je juge nécessairement » et \(D\) la proposition « mon jugement sur la liberté vaut démonstration ».

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(L \lor N\) | je juge librement, ou je juge nécessairement | <span class="lg-st lg-st--pose">posé</span> l'alternative |
| 2 | \(L \rightarrow \neg D\) | libre, mon jugement est un acte, qui déclare sans démontrer | <span class="lg-st lg-st--pose">posé</span> |
| 3 | \(N \rightarrow \neg D\) | nécessaire, il s'oppose à des jugements contraires aussi nécessaires que lui, que rien ne départage | <span class="lg-st lg-st--pose">posé</span> |
| 4 | \(\neg D\) | mon jugement ne vaut pas démonstration | <span class="lg-st lg-st--deduit">déduit</span> dilemme, lignes 1, 2 et 3 |

</div>

Renouvier donne cette conclusion pour titre à l'une des sections où il résume Jules Lequier : « *Impossibilité de démontrer la liberté, aussi bien que de démontrer la nécessité.* » ([t. II, p. 418][de2-lequier]) Il en tire une conséquence : « Le problème de la liberté se pose donc jusque dans le fait de la solution qu'on y donne » ([p. 93][de2-13]).

### Le dilemme de Lequier en quatre cas

Renouvier reprend alors le raisonnement de Lequier, qu'il nomme « la double alternative » ([t. II, p. 421][de2-lequier]). Deux hypothèses sur ce qui est vrai s'y croisent avec deux affirmations possibles ([p. 420][de2-lequier]).

<div class="lg-cas">
<table>
<thead>
<tr><th></th><th scope="col">J'affirme la nécessité</th><th scope="col">J'affirme la liberté</th></tr>
</thead>
<tbody>
<tr>
<th scope="row">La nécessité est vraie</th>
<td data-col="J'affirme la nécessité">« je serai toujours hors d'état d'en garantir la réalité, puisque d'autre part, l'affirmation contradictoire est également nécessaire »</td>
<td data-col="J'affirme la liberté">« outre l'avantage d'une affirmation nécessaire, égal de part et d'autre, cet autre avantage des propriétés morales que je viens de reconnaître à mon postulat »</td>
</tr>
<tr>
<th scope="row">La liberté est vraie</th>
<td data-col="J'affirme la nécessité">« je l'affirme librement, je suis dans l'erreur au fond, et je ne me sauve même pas du doute »</td>
<td data-col="J'affirme la liberté">« je suis à la fois dans le vrai, par hypothèse, et j'ai les mérites et je recueille les avantages de mon affirmation libre »</td>
</tr>
</tbody>
</table>
</div>

Dans l'ordre où Renouvier énumère les quatre cas, le troisième et le quatrième sont ceux de la colonne de droite. Il conclut :

> Le troisième offre à l'agent moral une position plus favorable de beaucoup que les deux premiers, et le quatrième l'emporte sur tous les autres. Nous devons donc le choisir et nous y déterminer, si nous nous souvenons que c'est ici logiquement un cas de doute, comme nous l'avons montré, et comme le constate l'emploi même d'un mode de raisonner tel que le dilemme, pour en sortir
>
> [*Deuxième Essai*, t. II, p. 421][de2-lequier]
> {: .lg-ref }

Ce tableau a l'aspect d'une table de vérité et il est d'une autre espèce. Ses cases contiennent des appréciations, ce que l'on gagne ou ce que l'on risque dans chaque cas, quand une table de vérité ne contient que le vrai et le faux. Sa conclusion prescrit, puisqu'elle dit ce qu'il faut choisir et laisse indécis ce qui est vrai. Renouvier avait noté du dilemme en général qu'il « figure souvent dans les raisonnements qui regardent la pratique » ([*Premier Essai*, t. II, p. 200][pe2-35]).

La liberté reçoit donc le statut <span class="lg-st lg-st--choisi">choisi</span>. Le mot vient du résumé que Renouvier donne de Lequier : « Dans l'impuissance de rien démontrer, l'unique ressource qui reste est d'affirmer la liberté à titre de postulat. » La vérité ainsi affirmée y est dite « non pas prouvée, mais réclamée et digne d'être choisie » ([*Deuxième Essai*, t. II, p. 419][de2-lequier]). La mise en forme sépare deux questions que le mot « preuve » confond, celle de démontrer une proposition et celle de justifier qu'on l'affirme.

### Ce que l'affirmation entraîne

L'acte qui affirme la liberté ne reste pas isolé. Le chapitre XVII l'étend à toute certitude réfléchie : « Le principe de ces principes est la liberté. » ([t. II, p. 321][de2-17]) Le problème de la liberté remonte jusqu'aux vérités les plus immédiates et, écrit Renouvier, « il les infirme et les suspend toutes » ([p. 321][de2-17]). Affirmer un principe après examen est un acte du même ordre que d'affirmer la liberté. Le statut de choix s'étend alors aux principes eux-mêmes, comme le montre la dernière leçon.

## 10. Ce qui repose sur quoi

### L'examen de 1901

*Les Dilemmes de la métaphysique pure* ramènent les questions de la métaphysique à cinq alternatives, que la conclusion résume ([p. 247-255][dil-72]). Chaque ligne oppose une thèse à sa négation. Renouvier retient les cinq thèses.

| | Thèse | Antithèse |
|:---:|:---|:---|
| 1 | Le conditionné. La série des phénomènes se termine à un être premier « définissable par des relations ». | L'inconditionné. Elle se termine à « un être en soi, inconditionné et nécessaire ». |
| 2 | La loi. Une substance est « un sujet logique de qualités et de relations définissables ». | La substance. Elle est « un être en soi, et, en tant qu'en soi, indéfinissable, inconnaissable ». |
| 3 | Le fini. Toute composition réelle forme « un tout déterminé qui est le nombre fini de ces parties ». | L'infini. « Il existe des quantités concrètes dont les parties réelles et réellement distinctes ne composent pas des touts et des nombres déterminés. » |
| 4 | La liberté. « Il est des phénomènes qui ne sont pas entièrement, ou sous tous les rapports, prédéterminés par leurs antécédents et leurs circonstances ». | Le déterminisme. « Tout phénomène est entièrement déterminé par le fait donné de ses antécédents et de ses circonstances ». |
| 5 | La personne. « la conscience est le principe de la connaissance, et le principe de l'être en tant que connaissable ». | La chose. « La conscience et les personnes sont des produits du monde, non le monde l'œuvre de la personne. » |

### Les liens, et leur nature

Renouvier examine ensuite, sous le titre « Rapports logiques des dilemmes entre eux », ce qui lie ces alternatives ([p. 255][dil-73]). Notons \(T_3\) et \(T_4\) les thèses du fini et de la liberté, \(A_3\) et \(A_4\) leurs antithèses. Chaque antithèse est la négation de la thèse correspondante.

Les cinq thèses tiennent d'abord à un même principe : « Les thèses des cinq dilemmes sont liées entre elles par le *principe de relativité* » ([p. 255][dil-73]).

Du déterminisme à l'infini, le lien est une déduction, \(A_4 \rightarrow A_3\) : « L'hypothèse du déterminisme absolu entraîne celle de l'infinitisme, dans les phénomènes du temps passé, par le procès de la causalité sans terme » ([p. 262-263][dil-74]). Sa contraposée, \(T_3 \rightarrow T_4\), est le passage lu à la leçon 3.

De la liberté au fini, le lien \(T_4 \rightarrow T_3\) n'est pas une déduction. Qui admettrait à la fois la liberté et l'infini actuel ne tomberait dans aucune « contradiction formelle » ([p. 257][dil-73]). Renouvier fait pourtant ce pas, et il en nomme la nature. La conclusion qui va du déterminisme à l'infini « est analytique, tandis que l'inférence de la liberté à la limitation des phénomènes est une induction fondée sur un acte de conscience » ([p. 270][dil-75]).

De l'infini à la substance, il note de même que l'argument n'a plus « la forme déductive, ou analytique » ([p. 263][dil-74]).

Renouvier classe ainsi lui-même ses liens en deux espèces. Il dit de chacun des deux systèmes qu'il montre beaucoup de cohérence, « encore qu'on n'ait point le droit de le dire rigoureusement analytique dans toutes les liaisons de ses parties » ([p. 262][dil-74]).

### Le déterminisme réfuté, et la limite de cette réfutation

Le lien déductif permet une réfutation en trois lignes.

<div class="lg-preuve" markdown="1">

| | Formule | En clair | D'où vient la ligne |
|:---:|:---|:---|:---|
| 1 | \(A_4 \rightarrow A_3\) | le déterminisme absolu entraîne l'infini actuel | <span class="lg-st lg-st--pose">posé</span> lien analytique |
| 2 | \(\neg A_3\) | il n'y a pas d'infini actuel | <span class="lg-st lg-st--pose">posé</span> thèse du fini |
| 3 | \(\neg A_4\) | le déterminisme absolu est faux | <span class="lg-st lg-st--deduit">déduit</span> *modus tollens*, lignes 1 et 2 |

</div>

Renouvier la formule contre le système adverse : « à l'endroit même où ce système s'appuie sur le principe de contradiction, il le viole dans la conséquence à laquelle il arrive, car, s'il est vrai que le déterminisme, par le procès sans fin des effets et des causes, implique l'infini, il est vrai aussi que le concept du nombre infini réalisé est contradictoire en lui-même » ([p. 267-268][dil-75]). La ligne 3 est la thèse du quatrième dilemme, l'indéterminisme, que Renouvier définit comme « le terme contradictoire du déterminisme absolu » et dont la liberté de la personne est pour lui « le mode capital » ([p. 268][dil-75]).

La leçon 9 concluait qu'aucune des deux thèses ne se démontre, et la liberté paraît ici démontrée. Les deux résultats s'accordent. La ligne 3 vaut pour qui accorde la ligne 2, et l'adversaire la refuse. Renouvier le sait : « il n'y aurait rien de gagné contre l'adversaire qui se met au-dessus de ce principe » ([p. 259][dil-73]). La liberté est donc déduite à l'intérieur du système et reste sans démonstration devant l'adversaire, faute de prémisses communes. La symétrie est entière, puisque le système déterministe ne peut s'établir non plus « ni par voie de démonstration logique, sans pétition de principe, ni par l'expérience » ([p. 278][dil-76]). Renouvier conclut que, « de part et d'autre, la décision dépend d'un acte de croyance » ([p. 274][dil-75]).

### D'où viennent les principes

Reste la ligne 2, et avec elle tous les principes. Renouvier écarte l'idée de les démontrer :

> La solution des questions premières n'est pas du ressort du raisonnement et de la logique, parce que les premiers principes sont toujours pris en dehors du raisonnement, qui sans cela remonterait de prémisse en prémisse, et manquerait de raison pour se fixer tant qu'elles seraient contestées
>
> [*Dilemmes*, p. 277][dil-76]
> {: .lg-ref }

Il les remet à l'acte étudié à la leçon 9 : « C'est donc de la liberté qu'il faut attendre, après l'étude exacte et dans la connaissance la plus réfléchie des questions en tous leurs rapports, l'affirmation des premiers principes. » ([p. 278][dil-76])

Le système forme alors un cercle. La liberté affirme les principes ; les principes donnent la thèse du fini ; la thèse du fini réfute le déterminisme et rend ainsi la liberté. Renouvier a déclaré ce cercle dès la première page du *Premier Essai*, où « la critique de la connaissance se meut dans un cercle inévitable » ([t. I, p. 1][pe1-1]), et il y place la certitude en « clef de voûte », en précisant qu'elle « n'en sera pas la première pierre » ([p. 3][pe1-1]). En 1899, *La Nouvelle Monadologie* dit des grands systèmes qu'ils « faisaient cercle » et qu'il restait à savoir si principes et conclusions, « formant corps, étaient satisfaisants pour la raison » ([p. 147][nm-68]).

La logique nomme *pétition de principe* le défaut d'une démonstration qui suppose ce qu'elle conclut. Renouvier évite ce défaut parce qu'il donne ses principes pour des affirmations. Il demande seulement que principes et conclusions s'accordent. La logique vérifie cet accord, lien par lien, et laisse la décision à celui qui affirme.

### Le tableau des appuis

Le tableau réunit les conclusions établies dans les leçons, avec les propositions dont chacune dépend. Cinq appuis reviennent.

- **Représentation** : le sens que Renouvier donne à ce mot (leçon 6). C'est une définition.
- **Relativité** : connaître, c'est rapporter (leçon 7). Le *Formulaire* la présente comme une conclusion, introduite par « Ainsi » ; les *Dilemmes* en font, en 1901, le principe que les cinq thèses affirment et que les antithèses rejettent.
- **Conformité** : une chose en soi aurait les caractères de ce que nous nous représentons (leçon 4). Renouvier l'accorde à l'adversaire.
- **Nombre** : toute collection réelle de choses distinctes forme un nombre fini (leçons 4 et 5). Ce principe suppose que le principe de contradiction vaut pour les choses.
- **Phénomènes** : les phénomènes sont réels, distincts et successifs (leçon 7).

<div class="lg-appuis" markdown="1">

| Conclusion | Statut | Appuis | Leçon |
|:---|:---|:---|:---:|
| Pour la connaissance, les choses sont des phénomènes | <span class="lg-st lg-st--deduit">déduit</span> | représentation | 6 |
| L'espace, le temps, la matière et le mouvement en soi sont contradictoires | <span class="lg-st lg-st--deduit">déduit</span> | conformité, nombre | 4 |
| Le monde, tout des phénomènes, n'est pas assignable par la science | <span class="lg-st lg-st--deduit">déduit</span> | relativité | 7 |
| Le monde a commencé | <span class="lg-st lg-st--deduit">déduit</span> | nombre, phénomènes | 7 |
| Il existe une ou plusieurs causes premières | <span class="lg-st lg-st--deduit">déduit</span> | nombre, phénomènes | 7 |
| Le déterminisme absolu est faux | <span class="lg-st lg-st--deduit">déduit</span> | nombre, phénomènes | 10 |
| Ni la liberté ni la nécessité ne se démontrent à l'adversaire | <span class="lg-st lg-st--deduit">déduit</span> | aucun des cinq ; ses prémisses lui sont propres | 9 |
| La liberté | <span class="lg-st lg-st--choisi">choisi</span> | l'acte qui l'affirme | 9 |
| Les principes de relativité, de contradiction et du nombre | <span class="lg-st lg-st--choisi">choisi</span> | le même acte | 10 |

</div>

L'outil suivant reprend ce tableau et permet de retirer un appui, comme le ferait un adversaire, pour lire ce qui cesse alors d'être démontré.

<div class="lg-outil" id="lg-appuis">
<p class="lg-outil__titre">Retirer un appui</p>
<div class="lg-groupes">
<fieldset class="lg-bascules">
<legend>Appuis accordés</legend>
<label class="lg-bascule"><input type="checkbox" checked data-appui="relativite"> Relativité</label>
<label class="lg-bascule"><input type="checkbox" checked data-appui="conformite"> Conformité</label>
<label class="lg-bascule"><input type="checkbox" checked data-appui="nombre"> Nombre</label>
<label class="lg-bascule"><input type="checkbox" checked data-appui="phenomenes"> Phénomènes</label>
</fieldset>
<fieldset class="lg-bascules">
<legend>Acte qui affirme</legend>
<label class="lg-bascule"><input type="checkbox" checked data-appui="liberte"> Liberté affirmée</label>
</fieldset>
</div>
<p class="lg-verdict" role="status" aria-live="polite"></p>
<ul class="lg-etats">
<li data-req=""><span class="lg-quoi">Pour la connaissance, les choses sont des phénomènes</span><span class="lg-etat"></span><span class="lg-sur">repose sur la définition de la représentation</span></li>
<li data-req="conformite nombre"><span class="lg-quoi">L'espace, le temps, la matière et le mouvement en soi sont contradictoires</span><span class="lg-etat"></span><span class="lg-sur">repose sur la conformité et le nombre</span></li>
<li data-req="relativite"><span class="lg-quoi">Le monde, tout des phénomènes, n'est pas assignable par la science</span><span class="lg-etat"></span><span class="lg-sur">repose sur la relativité</span></li>
<li data-req="nombre phenomenes"><span class="lg-quoi">Le monde a commencé</span><span class="lg-etat"></span><span class="lg-sur">repose sur le nombre et les phénomènes</span></li>
<li data-req="nombre phenomenes"><span class="lg-quoi">Il existe une ou plusieurs causes premières</span><span class="lg-etat"></span><span class="lg-sur">repose sur le nombre et les phénomènes</span></li>
<li data-req="nombre phenomenes"><span class="lg-quoi">Le déterminisme absolu est faux</span><span class="lg-etat"></span><span class="lg-sur">repose sur le nombre et les phénomènes</span></li>
<li data-req=""><span class="lg-quoi">Ni la liberté ni la nécessité ne se démontrent à l'adversaire</span><span class="lg-etat"></span><span class="lg-sur">repose sur ses propres prémisses, sans aucun de ces appuis</span></li>
</ul>
<p><button type="button" class="lg-bouton" data-retablir="1">Tout rétablir</button></p>
</div>
<script>
(function () {
  var racine = document.getElementById('lg-appuis');
  if (!racine || racine.getAttribute('data-pret')) return;
  racine.setAttribute('data-pret', '1');
  var NOMS = { relativite: 'la relativité', conformite: 'la conformité', nombre: 'le nombre', phenomenes: 'les phénomènes' };
  var cases = Array.prototype.slice.call(racine.querySelectorAll('input[data-appui]'));
  var lignes = Array.prototype.slice.call(racine.querySelectorAll('.lg-etats > li'));
  var verdict = racine.querySelector('.lg-verdict');
  function etat() {
    var accorde = {};
    cases.forEach(function (c) { accorde[c.getAttribute('data-appui')] = c.checked; });
    var tombees = 0;
    lignes.forEach(function (li) {
      var req = li.getAttribute('data-req').split(' ').filter(Boolean);
      var manque = req.filter(function (r) { return !accorde[r]; });
      var e = li.querySelector('.lg-etat');
      var sur = li.querySelector('.lg-sur');
      if (!sur.getAttribute('data-base')) sur.setAttribute('data-base', sur.textContent);
      sur.textContent = sur.getAttribute('data-base');
      li.classList.remove('lg-tombe', 'lg-suspendu');
      if (!accorde.liberte) { li.classList.add('lg-suspendu'); e.textContent = 'suspendue'; }
      else if (manque.length) { li.classList.add('lg-tombe'); tombees++; e.textContent = 'n\'est plus démontrée'; sur.textContent = sur.getAttribute('data-base') + ' ; il lui manque ' + manque.map(function (m) { return NOMS[m]; }).join(' et '); }
      else { e.textContent = 'démontrée'; }
    });
    if (!accorde.liberte) verdict.textContent = 'Sans l\'acte qui affirme, les sept conclusions sont suspendues.';
    else if (!tombees) verdict.textContent = 'Les sept conclusions sont démontrées.';
    else verdict.textContent = tombees === 1 ? 'Une conclusion n\'est plus démontrée.' : ['', '', 'Deux', 'Trois', 'Quatre', 'Cinq', 'Six', 'Sept'][tombees] + ' conclusions ne sont plus démontrées.';
  }
  racine.addEventListener('change', etat);
  racine.querySelector('[data-retablir]').addEventListener('click', function () { cases.forEach(function (c) { c.checked = true; }); etat(); });
  etat();
})();
</script>

Trois essais sont instructifs.

Retirer le **nombre** met à l'épreuve le mot du finitiste de Couturat, pour qui cette métaphysique « repose uniquement » sur l'impossibilité du nombre infini. Quatre conclusions tombent, le caractère contradictoire du continu en soi, le commencement, les causes premières et la réfutation du déterminisme. Trois restent debout, qui forment la critique de la connaissance et la doctrine de la croyance. Le principe du nombre est donc nécessaire à la part finitiste du système. Il n'y suffit pas, puisque ces quatre conclusions demandent encore la conformité ou la réalité des phénomènes.

Retirer les **phénomènes**, c'est-à-dire leur réalité, leur distinction ou leur succession, fait tomber le commencement et ce qui le suit, sans toucher au reste. C'est l'issue que Renouvier attribue à Spinoza.

Retirer la **liberté affirmée** suspend toutes les lignes à la fois. Aucune ne devient fausse ; toutes perdent celui qui les affirme. C'est ce que signifie la « clef de voûte ».

### Ce que la mise en formules établit

1. Les résultats négatifs du *Premier Essai* sont des réductions à l'absurde. Une réduction établit que des propositions ne peuvent être vraies ensemble et laisse à choisir celle que l'on abandonne. Renouvier abandonne la chose en soi, après avoir examiné lui-même les autres issues.
2. Le principe du nombre porte la part finitiste du système, et elle seule. Renouvier le rattache à la catégorie du nombre, et il dit fixer les catégories « par hypothèse ». Il demande en 1875 qu'on lui accorde comme un « postulat » l'usage du principe de contradiction, et il fait du nombre fini, en 1901, la thèse d'un dilemme.
3. La formule « une ou plusieurs causes premières » a l'exacte portée d'un \(\exists\). Le *Formulaire* affirme une existence et se tait sur le nombre, comme la formule.
4. La liberté est déduite à l'intérieur du système, par la thèse du fini, et choisie à son principe. Elle n'est démontrée à aucun adversaire. Ces trois énoncés sont compatibles, et Renouvier les soutient ensemble.
5. Le système forme un cercle que son auteur déclare. La logique en vérifie les liens, dont Renouvier distingue lui-même ceux qui sont des déductions et ceux qui n'en sont pas. Elle est, selon son mot, « le lien nécessaire de ses parties », et la décision appartient à la liberté.

## Sources

Les citations suivent les éditions transcrites sur ce site, aux pages indiquées.

- Charles Renouvier, *Essais de critique générale. Premier Essai. Traité de logique générale et de logique formelle*, 2e édition, Paris, Au Bureau de la *Critique philosophique*, 1875, [tome I][pe1], [tome II][pe2] et [tome III][pe3]. La [première édition][pe1854] (Paris, Ladrange, 1854) est citée une fois, pour la notation.
- Charles Renouvier, *Essais de critique générale. Deuxième Essai. Traité de psychologie rationnelle d'après les principes du criticisme*, 2e édition, Paris, Au Bureau de la *Critique philosophique*, 1875, [tome I][de1] et [tome II][de2]. La [première édition][de1859] (Paris, Ladrange, 1859) est citée une fois, pour une variante du *Formulaire*.
- Charles Renouvier et Louis Prat, [*La Nouvelle Monadologie*][nm], Paris, Armand Colin, 1899.
- Charles Renouvier, [*Les Dilemmes de la métaphysique pure*][dil], Paris, Félix Alcan, 1901.
- Louis Couturat, [*De l'infini mathématique*][cout-0], Paris, Félix Alcan, 1896.

Le site donne aussi à lire [*L'Algèbre de la logique*][algebre] de Louis Couturat (1905), qui expose le calcul logique de son temps. Les pages [Compliquer les Essais pour les expliquer][essais] et [La physique du personnalisme][physique] présentent le contenu des *Essais* et le dernier état du système.


[pe1]: ../../oeuvres/essais/premier/tome-1.md
[pe2]: ../../oeuvres/essais/premier/tome-2.md
[pe3]: ../../oeuvres/essais/premier/tome-3.md
[pe1-1]: ../../oeuvres/essais/premier/tome-1.md#i-apercu-du-plan-de-ce-traite
[pe1-6]: ../../oeuvres/essais/premier/tome-1.md#vi-quil-nexiste-pas-de-chose-en-soi-pour-la-connaissance-sens-de-cette-proposition
[pe1-7]: ../../oeuvres/essais/premier/tome-1.md#vii-suite-principes-invoques-pour-le-developpement-de-la-demonstration
[pe1-8]: ../../oeuvres/essais/premier/tome-1.md#viii-suite-preuve-quant-a-lespace
[pe1-10]: ../../oeuvres/essais/premier/tome-1.md#x-suite-preuve-quant-a-la-matiere
[pe1-11]: ../../oeuvres/essais/premier/tome-1.md#xi-suite-preuve-quant-au-mouvement
[pe1-15]: ../../oeuvres/essais/premier/tome-1.md#xv-recapitulation-le-fetichisme-en-philosophie
[pe1-17]: ../../oeuvres/essais/premier/tome-1.md#xvii-composition-des-phenomenes-principe-du-relatif
[pe1-27]: ../../oeuvres/essais/premier/tome-1.md#xxvii-loi-generale-de-relation-distinction-identification-determination-de-la-proposition-categorique-et-de-ses-deux-especes
[pe1-28]: ../../oeuvres/essais/premier/tome-1.md#xxviii-loi-regulatrice-des-relations-constantes-principe-didentite-ou-de-contradiction-principe-de-lalternative
[pe1-29]: ../../oeuvres/essais/premier/tome-1.md#xxix-loi-de-nombre-unite-pluralite-totalite-rapports-de-grandeur-et-de-quantite-mesure-principes-de-larithmetique
[pe2-33]: ../../oeuvres/essais/premier/tome-2.md#modes-dattribution-de-la-qualite-ou-theorie-de-la-proposition
[pe2-34]: ../../oeuvres/essais/premier/tome-2.md#xxxiv-theorie-du-syllogisme-syllogisme-du-nombre-syllogisme-de-la-qualite
[pe2-35]: ../../oeuvres/essais/premier/tome-2.md#xxxv-reduction-a-labsurde-procede-de-disjonction-dilemme-exemple-induction-hypothese-de-la-demonstration-en-general
[pe2-38]: ../../oeuvres/essais/premier/tome-2.md#xxxviii-du-necessaire-du-possible-du-probable-mesure-de-la-probabilite-propositions-modales
[pe3-form]: ../../oeuvres/essais/premier/tome-3.md#formulaire-du-traite-de-logique-generale
[pe1854]: ../../oeuvres/essais-1re-edition/premier.md#xxxiii-loi-de-qualite-difference-genre-espece-theorie-de-la-proposition
[de1859]: ../../oeuvres/essais-1re-edition/deuxieme.md
[de1859-form]: ../../oeuvres/essais-1re-edition/deuxieme.md#formulaire-du-premier-essai-observations-servant-de-preface-au-deuxieme
[de1]: ../../oeuvres/essais/deuxieme/tome-1.md
[de1-1]: ../../oeuvres/essais/deuxieme/tome-1.md#i-de-la-nature-humaine-relativement-aux-categories
[de2]: ../../oeuvres/essais/deuxieme/tome-2.md
[de2-13]: ../../oeuvres/essais/deuxieme/tome-2.md#xiii-la-liberte-etat-de-la-question-solution-provisoire
[de2-17]: ../../oeuvres/essais/deuxieme/tome-2.md#xvii-du-second-ordre-de-la-certitude-la-liberte-eu-egard-a-lerreur-et-a-la-verite-la-raison-pratique
[de2-lequier]: ../../oeuvres/essais/deuxieme/tome-2.md#le-dilemme-de-lequier
[dil]: ../../oeuvres/autres/dilemmes.md
[dil-1]: ../../oeuvres/autres/dilemmes.md#i
[dil-5]: ../../oeuvres/autres/dilemmes.md#v
[dil-6]: ../../oeuvres/autres/dilemmes.md#vi
[dil-56]: ../../oeuvres/autres/dilemmes.md#lvi
[dil-72]: ../../oeuvres/autres/dilemmes.md#lxxii
[dil-73]: ../../oeuvres/autres/dilemmes.md#lxxiii
[dil-74]: ../../oeuvres/autres/dilemmes.md#lxxiv
[dil-75]: ../../oeuvres/autres/dilemmes.md#lxxv
[dil-76]: ../../oeuvres/autres/dilemmes.md#lxxvi
[nm]: ../../oeuvres/autres/nouvelle-monadologie.md
[nm-68]: ../../oeuvres/autres/nouvelle-monadologie.md#lxviii
[nm-69]: ../../oeuvres/autres/nouvelle-monadologie.md#lxix
[nm-notes]: ../../oeuvres/autres/nouvelle-monadologie.md#notes-de-la-troisieme-partie
[cout-0]: ../../autres-auteurs/couturat/infini-mathematique.md
[cout]: ../../autres-auteurs/couturat/infini-mathematique.md#chapitre-ii-du-nombre-infini-concret
[cout-note]: ../../autres-auteurs/couturat/infini-mathematique.md#sur-la-theorie-des-ensembles-et-des-nombres-infinis
[algebre]: ../../autres-auteurs/couturat/algebre-de-la-logique.md
[essais]: ../complications/essais.md
[evolution]: ../complications/evolution.md#dates
[physique]: ../complications/physique-tardive.md
