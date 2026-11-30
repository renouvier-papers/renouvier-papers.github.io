---
title: "Lexicométrie"
description: "Huit leçons de lexicométrie sur les livres de Renouvier, de 1842 à 1906. Chaque opération est montrée sur le corpus et dit ce qu'elle apprend de l'auteur."
---

# Lexicométrie

<style>
/* ====== Linguistique informatique : styles propres à la page ======
   Tout vient des jetons du site (rp.css) : couleurs, polices, rayons. Les quatre thèmes suivent d'eux-mêmes.
   Une couleur par rôle : --li-c1, les ouvrages de Renouvier ; --li-doux, ce qui est tenu à part ;
   --li-c2 et --li-c3, deux séries à comparer (toujours nommées par une légende ou un intitulé). */
.md-typeset { --li-c1: var(--nav-active); --li-c2: var(--accent2); --li-c3: var(--accent3); --li-doux: color-mix(in srgb, var(--text-muted) 42%, var(--bg)); }
.theme-dark .md-typeset, .theme-cb-dark .md-typeset { --li-doux: color-mix(in srgb, var(--text-muted) 64%, var(--bg)); }

/* référence d'une citation en retrait */
.md-typeset .li-ref { font-family: var(--police-interface); font-size: .72rem; line-height: 1.5; color: var(--text-muted); margin: .55rem 0 0; }
.md-typeset .li-ref a { color: inherit; text-decoration: none; }
.md-typeset .li-ref a:hover, .md-typeset .li-ref a:focus-visible { color: var(--link); }
.md-typeset .li-ref em { color: inherit; }

/* le texte tel que le programme le lit : formes en minuscules, sans ponctuation */
.md-typeset .li-brut { font-family: var(--police-titres); font-size: .72rem; letter-spacing: -.01em; line-height: 1.7; background: var(--bg-sidebar); border-radius: var(--rayon); padding: .7rem .9rem; margin: 1rem 0 1.2rem; overflow-wrap: anywhere; }
.md-typeset .li-brut b { font-weight: 700; color: var(--strong-color); }

/* figures */
.md-typeset figure.li-fig { display: block; margin: 1.4rem 0 .4rem; text-align: left; width: 100%; max-width: none; }
.md-typeset figure.li-fig figcaption { font-family: var(--police-interface); font-style: normal; font-size: .74rem; line-height: 1.45; color: var(--text); max-width: none; margin: 0 0 .5rem; text-align: left; }
.md-typeset figure.li-fig figcaption strong { font-family: var(--police-titres); font-weight: 700; letter-spacing: -.02em; color: var(--text); }
.md-typeset figure.li-fig figcaption span { color: var(--text-muted); }
.li-cols { display: flex; align-items: flex-end; gap: 2px; height: 6.2rem; padding-top: 1rem; }
.li-c { position: relative; flex: 1 1 0; min-width: 0; height: 100%; display: flex; align-items: flex-end; justify-content: center; }
.li-c i { display: block; width: 72%; max-width: 15px; height: var(--h); min-height: 0; border-radius: 4px 4px 0 0; background: var(--li-c1); }
.li-c--p i { min-height: 2px; }
.li-c--r i, .li-c--h i { background: var(--li-doux); }
.li-c--coupe i { -webkit-mask: linear-gradient(#000 0 0) top / 100% calc(100% - 13px) no-repeat, linear-gradient(#000 0 0) bottom / 100% 9px no-repeat; mask: linear-gradient(#000 0 0) bottom / 100% calc(100% - 13px) no-repeat, linear-gradient(#000 0 0) top / 100% 9px no-repeat; }
.li-c b { position: absolute; left: 50%; bottom: calc(var(--h) + 2px); transform: translateX(-50%); font-family: var(--police-interface); font-size: .6rem; font-weight: 600; line-height: 1; color: var(--text); white-space: nowrap; pointer-events: none; }
.li-c--g b { left: 0; transform: none; }
.li-c--d b { left: auto; right: 0; transform: none; }
.li-c:hover i { filter: brightness(1.15) saturate(1.1); }
.li-ans { display: flex; gap: 2px; margin-top: .25rem; font-family: var(--police-interface); font-size: .56rem; line-height: 1; color: var(--text-muted); }
.li-ans span { flex: 1 1 0; min-width: 0; display: flex; justify-content: center; }
.li-ans span span { writing-mode: vertical-rl; transform: rotate(180deg); white-space: nowrap; }
.li-multiples { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: .2rem 1.6rem; }
.li-multiples figure.li-fig { margin-top: 1rem; min-width: 0; }
@media screen and (max-width: 44.9375em) { .li-multiples { grid-template-columns: 1fr; } }
.md-typeset p.li-legende { font-family: var(--police-interface); font-size: .7rem; line-height: 1.5; color: var(--text-muted); margin: .8rem 0 1rem; display: flex; flex-wrap: wrap; gap: .2rem 1.1rem; }
.li-legende span { display: inline-flex; align-items: center; gap: .4em; }
.li-legende i { display: inline-block; width: .7em; height: .7em; border-radius: .15em; background: var(--li-c1); }
.li-legende i.li-l2 { background: var(--li-doux); }
.li-legende i.li-s1 { background: var(--li-c1); } .li-legende i.li-s2 { background: var(--li-c2); } .li-legende i.li-s3 { background: var(--li-c3); }
.li-bulle { position: fixed; z-index: 20; max-width: 17rem; padding: .35rem .6rem; border-radius: .5rem; background: var(--panel-bg, var(--bg)); color: var(--text); box-shadow: var(--ombre); font-family: var(--police-interface); font-size: .68rem; line-height: 1.4; pointer-events: none; }
.li-bulle[hidden] { display: none; }

/* partage d'un tout : barre mince, les chiffres sont à côté */
.li-seg { display: flex; gap: 2px; width: 100%; min-width: 7rem; height: 8px; }
.li-seg i { display: block; height: 100%; border-radius: 4px; flex: 0 0 auto; width: var(--w); }
.li-seg .li-s1 { background: var(--li-c1); } .li-seg .li-s2 { background: var(--li-c2); } .li-seg .li-s3 { background: var(--li-c3); }

.li-partage { margin: 1.2rem 0 1.4rem; display: grid; gap: 1rem; }
.md-typeset .li-partage__nom { font-family: var(--police-interface); font-size: .78rem; font-weight: 600; margin: 0 0 .35rem; }
.md-typeset .li-partage__nom em { color: inherit; }
.md-typeset .li-partage__nom span { font-weight: 400; color: var(--text-muted); margin-left: .5em; }
.md-typeset .li-partage p.li-legende { margin: .35rem 0 0; color: var(--text); }

/* courbes et cartes (SVG) */
.li-svg { display: block; width: 100%; height: auto; overflow: visible; }
.li-svg text { font-family: var(--police-interface); font-size: 12px; fill: var(--text-muted); }
.li-svg .li-nom { fill: var(--text); font-weight: 600; }
.li-svg .li-trait { fill: none; stroke: var(--li-c1); stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.li-svg .li-point { fill: var(--li-c1); stroke: var(--bg); stroke-width: 2; }
.li-svg .li-point--doux { fill: var(--li-doux); }
.li-svg .li-point--3 { fill: var(--li-c3); }
.li-svg .li-fleche { fill: none; stroke: var(--li-c3); stroke-width: 2; stroke-linecap: round; }
.li-svg .li-rappel { stroke: var(--rail); stroke-width: 1.5; stroke-linecap: round; }
.li-defile { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.li-defile > .li-svg { min-width: 27rem; }

/* tableaux de chiffres */
.md-typeset .li-chiffres table:not([class]) td:not(:first-child), .md-typeset .li-chiffres table:not([class]) th:not(:first-child) { text-align: right; font-variant-numeric: tabular-nums; }
.md-typeset .li-chiffres table:not([class]) td:first-child { font-family: var(--police-interface); font-size: .76rem; }
.md-typeset .li-chiffres .md-typeset__table { display: block; }
.md-typeset .li-chiffres table:not([class]) { display: table; width: 100%; }
.md-typeset .li-chiffres td.li-barre { text-align: left; width: 28%; vertical-align: middle; }
.md-typeset .li-chiffres table:not([class]) th { min-width: 0; }
.md-typeset .li-etiquettes table:not([class]) td:nth-child(2), .md-typeset .li-etiquettes table:not([class]) th:nth-child(2), .md-typeset .li-etiquettes table:not([class]) td:nth-child(3), .md-typeset .li-etiquettes table:not([class]) th:nth-child(3) { text-align: left; }
.md-typeset .li-corpus table:not([class]) td:nth-child(2), .md-typeset .li-corpus table:not([class]) th:nth-child(2) { text-align: left; width: 50%; }
.md-typeset .li-corpus table:not([class]) th:nth-child(2) { min-width: 10.5rem; }
.md-typeset .li-corpus table:not([class]) td:first-child { font-family: inherit; font-size: inherit; font-variant-numeric: tabular-nums; }
.md-typeset .li-partages table:not([class]) td:last-child, .md-typeset .li-partages table:not([class]) th:last-child { text-align: left; padding-left: 1.2rem; }
.md-typeset .li-textes table:not([class]) td:nth-child(3), .md-typeset .li-textes table:not([class]) th:nth-child(3) { text-align: left; width: 46%; }
.md-typeset .li-textes table:not([class]) td:first-child { white-space: nowrap; }
.md-typeset .li-textes table:not([class]) th { min-width: 0; }
.md-typeset .li-textes table:not([class]) td, .md-typeset .li-textes table:not([class]) th { padding-left: .5rem; padding-right: .5rem; }
.md-typeset .li-chiffres .li-statut { font-family: var(--police-interface); font-size: .68rem; color: var(--text-muted); background: var(--hover-bg); border-radius: 999px; padding: .08rem .5rem; margin-left: .3rem; white-space: nowrap; }
.md-typeset .li-textes table:not([class]) th:nth-child(3) { min-width: 10.5rem; }
.md-typeset details.li-valeurs { margin: .2rem 0 1.4rem; font-size: .74rem; }
.md-typeset details.li-valeurs > summary { cursor: pointer; font-family: var(--police-interface); font-size: .72rem; }
.md-typeset details.li-valeurs > summary:focus-visible, .md-typeset details.li-reponse > summary:focus-visible { outline: 2px solid var(--nav-active); outline-offset: -2px; border-radius: var(--rayon); }
.md-typeset .li-mots { font-family: var(--police-interface); font-size: .76rem; line-height: 1.75; }
.md-typeset .li-mots span { white-space: nowrap; }
.md-typeset .li-mots small { color: var(--text-muted); font-size: .86em; }

/* exercices */
.md-typeset .li-exo { font-family: var(--police-titres); font-size: .7rem; font-weight: 700; letter-spacing: -.01em; color: var(--text-muted); margin: 1.8rem 0 -.5rem; }
.md-typeset details.li-reponse { margin: .6rem 0 1.6rem; }
.md-typeset details.li-reponse > summary { cursor: pointer; }

/* outils */
.li-outil { background: var(--quote-bg); border-radius: var(--rayon); padding: 1rem 1.1rem 1.15rem; margin: 1.3rem 0 1.6rem; font-family: var(--police-interface); font-size: .76rem; line-height: 1.5; color: var(--text); }
html:not(.rp-js) .li-outil { display: none; }
.md-typeset .li-outil p { margin: .5rem 0; }
.md-typeset .li-outil__titre { font-family: var(--police-titres); font-weight: 700; font-size: .8rem; letter-spacing: -.02em; margin: 0 0 .55rem; }
.li-outil label.li-champ { display: block; font-weight: 600; margin: .7rem 0 .25rem; }
.li-outil select, .li-outil input[type="text"] { width: 100%; font: inherit; font-size: .8rem; padding: .5rem .65rem; border: 0; border-radius: .5rem; background: var(--bg); color: var(--text); }
.li-outil input[type="text"] { font-family: var(--police-titres); letter-spacing: -.01em; }
.li-outil select:focus-visible, .li-outil input:focus-visible, .li-outil button:focus-visible { outline: 2px solid var(--nav-active); outline-offset: 2px; }
.md-typeset .li-aide { color: var(--text-muted); font-size: .7rem; }
.md-typeset .li-verdict { font-weight: 600; margin: .9rem 0 .5rem; min-height: 1.2rem; }
.li-bouton { font: inherit; font-weight: 600; border: 0; border-radius: .5rem; padding: .38rem .75rem; background: var(--bg); color: var(--text); cursor: pointer; }
.li-bouton:hover { background: var(--hover-bg); }
.li-bouton[aria-pressed="true"] { background: var(--nav-active); color: var(--bg); }
.li-rangee { display: flex; flex-wrap: wrap; gap: .35rem; align-items: center; margin: .6rem 0; }
.li-outil .li-cols { height: 6.6rem; }
.li-outil .li-sortie table { font-size: .72rem; }
.li-listes { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .4rem 1rem; }
@media screen and (max-width: 44.9375em) { .li-listes { grid-template-columns: minmax(0, 1fr); } }
.md-typeset .li-listes h4 { font-family: var(--police-titres); font-size: .7rem; font-weight: 700; margin: .8rem 0 .3rem; color: var(--text); }
[dir] .md-typeset ol.li-liste { list-style: none; margin: 0; padding: 0; display: grid; gap: .16rem; }
[dir] .md-typeset ol.li-liste > li { margin: 0; padding: .28rem .6rem; border-radius: .45rem; background: var(--bg); display: grid; grid-template-columns: minmax(0, 1fr) auto 2.5rem; gap: .5rem; align-items: baseline; font-variant-numeric: tabular-nums; }
.md-typeset p.li-liste__tete { display: grid; grid-template-columns: minmax(0, 1fr) 2.5rem; gap: .5rem; margin: 0 0 .2rem; padding: 0 .6rem; font-family: var(--police-interface); font-size: .6rem; color: var(--text-muted); text-align: right; }
.md-typeset ol.li-liste > li::before { display: none; }
.li-liste .li-f { font-family: var(--police-titres); letter-spacing: -.01em; font-weight: 600; }
.li-liste .li-f { overflow-wrap: anywhere; }
.li-liste .li-n { color: var(--text-muted); font-size: .68rem; white-space: nowrap; text-align: right; }
.li-liste .li-i { color: var(--text); font-weight: 600; }

/* une phrase étiquetée : la forme, et dessous son étiquette */
.li-phrase { display: flex; flex-wrap: wrap; gap: .5rem .18rem; margin: .9rem 0 1.1rem; line-height: 1.2; }
.li-m { display: inline-flex; flex-direction: column; align-items: center; padding: .22rem .34rem .26rem; border-radius: .4rem; background: var(--bg-sidebar); }
.li-outil .li-m { background: var(--bg); }
.li-m span { font-family: var(--police-texte); font-size: .86rem; color: var(--text); }
.li-m small { font-family: var(--police-titres); font-size: .56rem; letter-spacing: -.02em; color: var(--text-muted); margin-top: .12rem; min-height: .7rem; }
.li-m--v small { color: var(--strong-color); font-weight: 700; }
.li-m--0 { background: transparent; }
.li-outil .li-m--0 { background: transparent; }
.li-m--x { background: var(--alerte-bg); }
.li-outil .li-m--x { background: var(--alerte-bg); }
@media print { .li-outil { display: none; } .md-typeset details.li-reponse > :not(summary), .md-typeset details.li-valeurs > :not(summary) { display: block; } }
</style>

En 1875, Renouvier réédite son *Premier Essai* et en change le vocabulaire. Il rend aux mots *objectif* et *subjectif* le sens que leur donnait l'École, « littéralement l'inverse de l'usage actuel » ([*Premier Essai*, 1875, t. I, p. 20][e1b1-9]), et présente ce choix comme « une réforme aussi scabreuse en elle-même, mais qui me permet d'introduire dans cette seconde édition des mots très-utiles dont j'avais évité systématiquement l'emploi dans la première » ([p. 22][e1b1-9]). La phrase énonce un fait de vocabulaire, et un fait de vocabulaire se compte. Les deux adjectifs, avec leurs féminins, leurs pluriels et leurs adverbes, se lisent 8 fois dans l'édition de 1854 et 168 fois dans celle de 1875. Renouvier ajoute aussitôt « je conserve mon ancienne nomenclature à côté de la nouvelle ». L'adjectif *représentatif*, l'un des termes de cette ancienne nomenclature, se lisait 86 fois en 1854 ; il se lit encore 76 fois en 1875, dans un texte deux fois plus long.

Compter les mots d'un texte pour le comparer à d'autres est l'objet de la lexicométrie. Cette page en présente les opérations une à une sur les livres de Renouvier transcrits sur ce site, vingt-six ouvrages parus de 1842 à 1906. Chaque leçon définit une opération, la montre sur un exemple et dit ce que le résultat apprend de Renouvier. La lecture ne suppose aucune connaissance de la statistique.

Tous les chiffres sortent d'un programme publié avec la page, que chacun peut relancer sur les transcriptions du site. La page [Méthode et reproductibilité](methode.md) en décrit les règles une à une. La page [Étiquetage morpho-syntaxique](etiquetage-morphosyntaxique.md) prolonge celle-ci, de l'étude des mots à celle de la grammaire.

## 1. Le corpus

Un corpus est l'ensemble des textes que l'on a décidé de compter. Le nôtre réunit les livres de Renouvier, soit 5 327 950 mots répartis sur 16 885 pages imprimées. Un mot est ici une *occurrence*, chaque apparition d'une forme dans le texte suivi. Les titres, les tables, les index, les tableaux, les vers cités, les formules et les nombres restent hors du compte.

<div class="li-chiffres li-corpus" markdown="1">

| Année | Ouvrage | Mots | dont notes | dont citations |
|---|---|---|---|---|
| 1842 | [*Manuel de philosophie moderne*](../../oeuvres/manuels/philosophie-moderne.md) | 183 797 | 9,5 % | 1,5 % |
| 1844 | *Manuel de philosophie ancienne*, [t. I](../../oeuvres/manuels/philosophie-ancienne/tome-1.md), [t. II](../../oeuvres/manuels/philosophie-ancienne/tome-2.md) | 295 018 | 15,8 % | 4,6 % |
| 1848 | [*Manuel républicain de l'homme et du citoyen*](../../oeuvres/manuels/republicain.md) | 9 762 | 0,0 % | 0,4 % |
| 1851 | [*Gouvernement direct*](../../oeuvres/manuels/gouvernement-direct.md) <span class="li-statut">à part</span> | 127 077 | 10,5 % | 1,0 % |
| 1854 | [*Premier Essai, 1re édition*](../../oeuvres/essais-1re-edition/premier.md) | 148 430 | 0,5 % | 1,0 % |
| 1859 | [*Deuxième Essai, 1re édition*](../../oeuvres/essais-1re-edition/deuxieme.md) | 189 239 | 1,1 % | 0,8 % |
| 1864 | [*Troisième Essai, 1re édition*](../../oeuvres/essais-1re-edition/troisieme.md) | 73 828 | 1,9 % | 0,1 % |
| 1864 | [*Quatrième Essai*](../../oeuvres/essais/quatrieme.md) | 215 903 | 2,2 % | 0,9 % |
| 1869 | *Science de la morale*, [t. I](../../oeuvres/autres/science-morale/tome-1.md), [t. II](../../oeuvres/autres/science-morale/tome-2.md) | 284 800 | 1,0 % | 0,1 % |
| 1875 | *Premier Essai, 2e édition*, [t. I](../../oeuvres/essais/premier/tome-1.md), [t. II](../../oeuvres/essais/premier/tome-2.md), [t. III](../../oeuvres/essais/premier/tome-3.md) <span class="li-statut">réédition</span> | 296 401 | 0,8 % | 7,8 % |
| 1875 | *Deuxième Essai, 2e édition*, [t. I](../../oeuvres/essais/deuxieme/tome-1.md), [t. II](../../oeuvres/essais/deuxieme/tome-2.md), [t. III](../../oeuvres/essais/deuxieme/tome-3.md) <span class="li-statut">réédition</span> | 272 893 | 0,7 % | 13,2 % |
| 1876 | [*Uchronie*](../../oeuvres/autres/uchronie.md) | 147 546 | 7,5 % | 10,0 % |
| 1878 | [*Hume, Traité de la nature humaine (traduction)*](../../oeuvres/traductions/psychologie-hume.md) <span class="li-statut">à part</span> | 190 381 | 4,6 % | 1,5 % |
| 1885 | *Esquisse d'une classification systématique*, [t. I](../../oeuvres/autres/esquisse/tome-1.md), [t. II](../../oeuvres/autres/esquisse/tome-2.md) | 397 776 | 3,5 % | 14,2 % |
| 1889 | [*Berkeley, Principes de la connaissance humaine (traduction)*](../../oeuvres/traductions/principes-berkeley.md) <span class="li-statut">à part</span> | 44 496 | 6,2 % | 4,2 % |
| 1892 | *Troisième Essai, 2e édition*, [t. I](../../oeuvres/essais/troisieme/tome-1.md), [t. II](../../oeuvres/essais/troisieme/tome-2.md) <span class="li-statut">réédition</span> | 181 354 | 2,6 % | 7,9 % |
| 1893 | [*Victor Hugo, le poète*](../../oeuvres/autres/victor-hugo-poete.md) | 69 865 | 4,1 % | 16,3 % |
| 1896 | [*Introduction à la philosophie analytique de l'histoire*](../../oeuvres/philosophie-analytique/introduction.md) <span class="li-statut">réédition</span> | 282 510 | 3,0 % | 4,1 % |
| 1896 | *Philosophie analytique de l'histoire*, [t. I](../../oeuvres/philosophie-analytique/tome-1.md), [t. II](../../oeuvres/philosophie-analytique/tome-2.md), [t. III](../../oeuvres/philosophie-analytique/tome-3.md), [t. IV](../../oeuvres/philosophie-analytique/tome-4.md) | 1 118 061 | 3,1 % | 12,1 % |
| 1899 | [*La Nouvelle Monadologie*](../../oeuvres/autres/nouvelle-monadologie.md) | 190 037 | 0,0 % | 4,2 % |
| 1900 | [*Victor Hugo, le philosophe*](../../oeuvres/autres/victor-hugo.md) | 66 831 | 5,9 % | 25,7 % |
| 1901 | [*Les Dilemmes de la métaphysique pure*](../../oeuvres/autres/dilemmes.md) | 78 522 | 0,6 % | 2,4 % |
| 1901 | [*Histoire et solution des problèmes métaphysiques*](../../oeuvres/autres/histoire-solution.md) | 143 510 | 0,2 % | 6,9 % |
| 1903 | [*Le Personnalisme*](../../oeuvres/autres/personnalisme.md) | 173 023 | 2,6 % | 10,4 % |
| 1904 | [*Les Derniers Entretiens*](../../oeuvres/autres/derniers-entretiens.md) | 13 678 | 0,0 % | 24,7 % |
| 1906 | [*Critique de la doctrine de Kant*](../../oeuvres/autres/critique-kant.md) | 133 212 | 1,8 % | 21,8 % |

</div>

Les ouvrages se rangent en trois groupes. Dix-neuf forment la référence de tous les calculs, avec 3 932 838 mots, et les figures de cette page leur donnent une couleur qui les distingue des sept autres. Quatre sont des rééditions remaniées, qui répètent en partie un texte déjà compté et que la [sixième leçon](#6-comparer-deux-editions) étudie pour elles-mêmes. Trois sont tenus à part, le *Gouvernement direct* de 1851, qui est un ouvrage collectif, et les deux traductions, celle de Hume faite avec François Pillon et celle de Berkeley.

Renouvier cite beaucoup. Les passages entre guillemets font 26 % de *Victor Hugo, le philosophe*, 22 % de la *Critique de la doctrine de Kant* et 14 % de l'*Esquisse d'une classification systématique*. Compter ces passages avec le reste prêterait à Renouvier le vocabulaire de Hugo ou de Kant. Les mesures qui suivent portent donc sur la *voix de l'auteur*, le texte et les notes moins les citations, soit 4 910 273 mots, dont 3 606 190 dans les dix-neuf ouvrages de référence.

Les articles que Renouvier a donnés à *La Critique philosophique*, à *La Critique religieuse* et à *L'Année philosophique* restent hors de ce dépouillement. Les livraisons de ces revues mêlent plusieurs plumes, et leur attribution article par article demande un travail distinct. Tout ce qui est dit ici de la première apparition d'un mot vaut donc pour les livres.

## 2. Occurrences et formes

Le texte « la loi de la loi » compte cinq occurrences et trois *formes*, qui sont *la*, *loi* et *de*. La forme est le mot tel qu'il est imprimé, de sorte que *loi* et *lois* font deux formes, comme *est* et *était*. Dans la voix de l'auteur, les dix-neuf ouvrages de référence comptent 3 606 190 occurrences pour 51 029 formes.

Ces formes sont inégalement employées. La première, *de*, revient 184 424 fois, soit une fois tous les vingt mots. Les 56 formes les plus fréquentes font à elles seules la moitié du texte, et 3 373 en font les neuf dixièmes. À l'autre bout, 20 566 formes ne se lisent qu'une fois. On les nomme *hapax*, et elles font 40 % du vocabulaire.

<figure class="li-fig"><figcaption><strong>Rang et fréquence des formes</strong> <span>voix de l'auteur, dix-neuf ouvrages ; échelles logarithmiques</span></figcaption><svg class="li-svg" viewBox="0 0 600 330" role="img" aria-label="Fréquence des formes selon leur rang, en échelles logarithmiques : la courbe descend presque en ligne droite de la première forme, « de », à la longue file des formes lues une seule fois."><text x="54" y="290.0" text-anchor="end">1</text><text x="54" y="239.4" text-anchor="end">10</text><text x="54" y="188.9" text-anchor="end">100</text><text x="54" y="138.3" text-anchor="end">1 000</text><text x="54" y="87.8" text-anchor="end">10 000</text><text x="54" y="37.2" text-anchor="end">100 000</text><text x="64.0" y="306" text-anchor="middle">1</text><text x="174.0" y="306" text-anchor="middle">10</text><text x="283.9" y="306" text-anchor="middle">100</text><text x="393.9" y="306" text-anchor="middle">1 000</text><text x="503.8" y="306" text-anchor="middle">10 000</text><text x="324.0" y="326" text-anchor="middle">rang de la forme</text><text x="14" y="150.0" transform="rotate(-90 14 150.0)" text-anchor="middle">occurrences</text><path class="li-trait" d="M64.0,19.8 L97.1,26.0 L116.5,30.6 L130.2,30.8 L140.9,39.3 L149.6,41.0 L156.9,41.3 L163.3,42.0 L168.9,47.4 L174.0,47.6 L178.5,49.0 L182.7,49.5 L186.5,52.2 L193.3,55.2 L199.3,57.2 L204.6,57.8 L209.4,63.5 L215.8,65.7 L221.4,67.8 L226.4,70.1 L232.4,74.1 L237.7,80.8 L243.6,83.6 L248.9,86.1 L254.5,89.8 L259.5,91.6 L264.8,96.3 L270.2,99.4 L275.6,101.1 L281.0,103.2 L286.2,107.1 L291.8,109.7 L297.2,112.7 L302.6,114.7 L308.1,117.3 L313.6,119.6 L318.9,121.8 L324.3,124.4 L329.7,126.6 L335.1,129.1 L340.5,131.3 L345.9,133.9 L351.3,136.7 L356.7,139.9 L362.1,142.4 L367.5,145.1 L372.9,147.4 L378.3,149.7 L383.8,152.4 L389.2,155.3 L394.6,157.6 L400.0,160.8 L405.4,163.6 L410.8,166.5 L416.2,169.0 L421.7,172.0 L427.1,175.3 L432.5,178.0 L437.9,181.2 L443.3,184.2 L448.7,187.4 L454.1,190.6 L459.5,194.0 L465.0,197.6 L470.4,201.5 L475.8,205.0 L481.2,209.2 L486.6,212.8 L492.0,217.2 L497.4,221.3 L502.8,225.1 L508.3,229.7 L513.7,233.3 L519.1,240.3 L524.5,243.3 L529.9,250.7 L535.3,255.6 L540.7,261.9 L546.1,261.9 L551.5,270.8 L557.0,270.8 L562.4,286.0 L567.8,286.0 L573.2,286.0 L578.6,286.0"/><circle class="li-point" cx="64.0" cy="19.8" r="5"/><text class="li-nom" x="76.0" y="11.8" text-anchor="start">« de », 184 424 fois</text><circle class="li-point" cx="256.2" cy="89.8" r="5"/><text class="li-nom" x="266.2" y="81.8" text-anchor="start">les 56 premières formes : la moitié du texte</text><circle class="li-point" cx="557.0" cy="286.0" r="5"/><text class="li-nom" x="549.0" y="274.0" text-anchor="end">20 566 formes lues une seule fois</text></svg></figure>

La figure range les formes de la plus fréquente à la plus rare et porte en hauteur le nombre de leurs occurrences. Les deux échelles sont logarithmiques, chaque graduation valant dix fois la précédente. La courbe descend presque en ligne droite, ce qui veut dire que la fréquence d'une forme est à peu près inversement proportionnelle à son rang. Cette régularité porte le nom de George Kingsley Zipf, qui l'a décrite en 1935, et elle se retrouve dans tous les textes de quelque étendue. Elle a une conséquence pratique. Un texte, si long soit-il, est fait pour moitié de quelques dizaines de mots et laisse la plupart des autres trop rares pour être comparés d'un ouvrage à l'autre.

Les formes du haut de la liste sont des mots grammaticaux, articles, prépositions, pronoms, conjonctions, formes des verbes *être* et *avoir*. Ils font 61 % des occurrences et servent à l'étude de la grammaire. Le vocabulaire d'un auteur se lit plus bas, dans les mots pleins. Voici les premiers de Renouvier, avec le nombre de leurs occurrences.

<p class="li-mots"><span>fait <small>7 468</small></span> · <span>monde <small>6 443</small></span> · <span>nature <small>5 898</small></span> · <span>idée <small>5 379</small></span> · <span>dieu <small>5 003</small></span> · <span>raison <small>4 957</small></span> · <span>homme <small>4 903</small></span> · <span>esprit <small>4 730</small></span> · <span>temps <small>4 729</small></span> · <span>principe <small>4 602</small></span> · <span>phénomènes <small>4 555</small></span> · <span>loi <small>4 368</small></span> · <span>idées <small>4 223</small></span> · <span>vie <small>4 211</small></span> · <span>morale <small>3 951</small></span> · <span>doctrine <small>3 886</small></span> · <span>ordre <small>3 830</small></span> · <span>sens <small>3 694</small></span> · <span>état <small>3 657</small></span> · <span>choses <small>3 494</small></span> · <span>faire <small>3 472</small></span> · <span>corps <small>3 281</small></span> · <span>conscience <small>3 265</small></span> · <span>philosophie <small>3 264</small></span></p>

Le nom de Dieu vient au cinquième rang, devant *raison* et *homme*. Ce rang étonne chez l'auteur de la *Science de la morale*, et il trompe. Il additionne des ouvrages où le mot est partout et d'autres d'où il est presque absent, ce que les leçons suivantes font voir.

<p class="li-exo">Exercice 1</p>

Le *Manuel de philosophie moderne* contient 635 fois la forme *dieu* et la *Science de la morale* 22 fois. Peut-on dire que le premier emploie le mot 29 fois plus que la seconde ?

<details class="li-reponse" markdown="1">
<summary>Réponse</summary>

Le rapport est plus grand encore. Le *Manuel* compte 181 090 mots et la *Science de la morale* 284 587. À longueur égale, le *Manuel* emploie le mot 45 fois plus. La leçon suivante donne la mesure qui permet cette comparaison.

</details>

## 3. La fréquence relative

Un nombre d'occurrences ne se compare pas d'un ouvrage à l'autre, puisque les ouvrages sont de longueurs inégales. On le rapporte donc à la longueur du texte. La *fréquence relative* d'une forme est le nombre de ses occurrences pour 10 000 mots, ce qui fait une quarantaine de pages d'un volume des *Essais*.

La forme *liberté* se lit 6 fois dans le *Premier Essai* de 1854, qui compte 146 918 mots, et 334 fois dans le *Deuxième Essai* de 1859, qui en compte 187 746. Les fréquences relatives sont de 0,4 et de 17,8 pour 10 000 mots. Le traité de logique ne prononce presque jamais le mot, et le traité de psychologie, où Renouvier discute la liberté et la nécessité, l'emploie quarante fois plus.

La mesure a une limite. Six occurrences dans un volume peuvent tenir à une seule page, et l'écart entre une fréquence de 0,4 et une fréquence de 0,8 ne prouve rien. Une fréquence relative vaut par le nombre d'occurrences qu'elle résume. Les figures de cette page donnent les deux quand on survole ou qu'on touche une colonne, et l'outil de la leçon suivante les écrit côte à côte.

<p class="li-exo">Exercice 2</p>

Le *Manuel républicain de l'homme et du citoyen*, en 1848, emploie 44 fois la forme *liberté* dans 9 723 mots. Quelle est sa fréquence relative, et que vaut la comparaison avec le *Deuxième Essai* ?

<details class="li-reponse" markdown="1">
<summary>Réponse</summary>

44 divisé par 9 723, multiplié par 10 000, donne 45,3. La fréquence est deux fois et demie celle du *Deuxième Essai*, mais elle repose sur un opuscule de trente-quatre pages, dialogue d'un instituteur et de son élève sur la République. Le chiffre est sûr et sa portée étroite. La figure de la leçon suivante, qui compte aussi le pluriel *libertés*, donne 52,5.

</details>

## 4. Suivre un mot

Rangées dans l'ordre des dates, les fréquences relatives d'un mot dessinent sa *trajectoire* dans l'œuvre. Chaque colonne des figures ci-dessous est un ouvrage, de 1842 à gauche à 1906 à droite, et sa hauteur donne la fréquence du mot pour 10 000 mots de la voix de l'auteur. Une figure réunit les formes d'un même mot, *infini* et *infinie*, *phénomène* et *phénomènes*. Seule celle de *Dieu* s'en tient au singulier.

<div class="li-multiples"><figure class="li-fig"><figcaption><strong>« infini »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« infini », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 21,5 (Les Dilemmes, 1901)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:71.6%" data-t="1842 · Manuel de philosophie moderne · 279 occurrences, 15,4 pour 10 000 mots"><i></i><b>15,4</b></span><span class="li-c li-c--a li-c--p" style="--h:38.9%" data-t="1844 · Manuel de philosophie ancienne · 236 occurrences, 8,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1848 · Manuel républicain · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:1.5%" data-t="1851 · Gouvernement direct · 4 occurrences, 0,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:26.9%" data-t="1854 · Premier Essai · 85 occurrences, 5,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:10.9%" data-t="1859 · Deuxième Essai · 44 occurrences, 2,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:20.2%" data-t="1864 · Troisième Essai · 32 occurrences, 4,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:2.6%" data-t="1864 · Quatrième Essai · 12 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:1.3%" data-t="1869 · Science de la morale · 8 occurrences, 0,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:34.0%" data-t="1875 · Premier Essai, 2e éd. · 200 occurrences, 7,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:10.8%" data-t="1875 · Deuxième Essai, 2e éd. · 55 occurrences, 2,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:9.8%" data-t="1876 · Uchronie · 28 occurrences, 2,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:16.6%" data-t="1878 · Psychologie de Hume (trad.) · 67 occurrences, 3,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:75.9%" data-t="1885 · Esquisse d&#x27;une classification · 558 occurrences, 16,4 pour 10 000 mots"><i></i><b>16,4</b></span><span class="li-c li-c--h li-c--p" style="--h:27.2%" data-t="1889 · Principes de Berkeley (trad.) · 25 occurrences, 5,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:34.0%" data-t="1892 · Troisième Essai, 2e éd. · 122 occurrences, 7,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:2.4%" data-t="1893 · Victor Hugo, le poète · 3 occurrences, 0,5 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:4.8%" data-t="1896 · Introduction à la philosophie analytique · 28 occurrences, 1,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:14.8%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 314 occurrences, 3,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:18.6%" data-t="1899 · La Nouvelle Monadologie · 73 occurrences, 4,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:19.6%" data-t="1900 · Victor Hugo, le philosophe · 21 occurrences, 4,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1901 · Les Dilemmes · 165 occurrences, 21,5 pour 10 000 mots"><i></i><b>21,5</b></span><span class="li-c li-c--a li-c--p" style="--h:52.8%" data-t="1901 · Histoire et solution · 152 occurrences, 11,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:40.2%" data-t="1903 · Le Personnalisme · 134 occurrences, 8,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:31.6%" data-t="1904 · Les Derniers Entretiens · 7 occurrences, 6,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:45.9%" data-t="1906 · Critique de la doctrine de Kant · 103 occurrences, 9,9 pour 10 000 mots"><i></i></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure><figure class="li-fig"><figcaption><strong>« Dieu »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« Dieu », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 35,1 (Manuel de philosophie moderne, 1842)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:100.0%" data-t="1842 · Manuel de philosophie moderne · 635 occurrences, 35,1 pour 10 000 mots"><i></i><b>35,1</b></span><span class="li-c li-c--a li-c--p" style="--h:26.2%" data-t="1844 · Manuel de philosophie ancienne · 259 occurrences, 9,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:38.1%" data-t="1848 · Manuel républicain · 13 occurrences, 13,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:1.6%" data-t="1851 · Gouvernement direct · 7 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:1.0%" data-t="1854 · Premier Essai · 5 occurrences, 0,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:9.6%" data-t="1859 · Deuxième Essai · 63 occurrences, 3,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:14.3%" data-t="1864 · Troisième Essai · 37 occurrences, 5,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:41.0%" data-t="1864 · Quatrième Essai · 308 occurrences, 14,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:2.2%" data-t="1869 · Science de la morale · 22 occurrences, 0,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:2.4%" data-t="1875 · Premier Essai, 2e éd. · 23 occurrences, 0,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:9.2%" data-t="1875 · Deuxième Essai, 2e éd. · 76 occurrences, 3,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:40.8%" data-t="1876 · Uchronie · 190 occurrences, 14,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:4.9%" data-t="1878 · Psychologie de Hume (trad.) · 32 occurrences, 1,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:23.4%" data-t="1885 · Esquisse d&#x27;une classification · 280 occurrences, 8,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:36.1%" data-t="1889 · Principes de Berkeley (trad.) · 54 occurrences, 12,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:23.2%" data-t="1892 · Troisième Essai, 2e éd. · 136 occurrences, 8,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:5.8%" data-t="1893 · Victor Hugo, le poète · 12 occurrences, 2,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:42.7%" data-t="1896 · Introduction à la philosophie analytique · 406 occurrences, 15,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:61.5%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 2 119 occurrences, 21,6 pour 10 000 mots"><i></i><b>21,6</b></span><span class="li-c li-c--a li-c--p" style="--h:28.2%" data-t="1899 · La Nouvelle Monadologie · 180 occurrences, 9,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:70.7%" data-t="1900 · Victor Hugo, le philosophe · 123 occurrences, 24,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:59.9%" data-t="1901 · Les Dilemmes · 161 occurrences, 21,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:74.9%" data-t="1901 · Histoire et solution · 351 occurrences, 26,3 pour 10 000 mots"><i></i><b>26,3</b></span><span class="li-c li-c--a li-c--p" style="--h:19.3%" data-t="1903 · Le Personnalisme · 105 occurrences, 6,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:33.2%" data-t="1904 · Les Derniers Entretiens · 12 occurrences, 11,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:35.0%" data-t="1906 · Critique de la doctrine de Kant · 128 occurrences, 12,3 pour 10 000 mots"><i></i></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure><figure class="li-fig"><figcaption><strong>« création »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« création », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 8,9 (Victor Hugo, le philosophe, 1900)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:26.2%" data-t="1842 · Manuel de philosophie moderne · 42 occurrences, 2,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:15.2%" data-t="1844 · Manuel de philosophie ancienne · 38 occurrences, 1,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1848 · Manuel républicain · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:19.8%" data-t="1851 · Gouvernement direct · 22 occurrences, 1,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.6%" data-t="1854 · Premier Essai · 6 occurrences, 0,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:7.2%" data-t="1859 · Deuxième Essai · 12 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:22.9%" data-t="1864 · Troisième Essai · 15 occurrences, 2,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:24.8%" data-t="1864 · Quatrième Essai · 47 occurrences, 2,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:1.2%" data-t="1869 · Science de la morale · 3 occurrences, 0,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:8.2%" data-t="1875 · Premier Essai, 2e éd. · 20 occurrences, 0,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:6.7%" data-t="1875 · Deuxième Essai, 2e éd. · 14 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:10.2%" data-t="1876 · Uchronie · 12 occurrences, 0,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:4.9%" data-t="1878 · Psychologie de Hume (trad.) · 8 occurrences, 0,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:76.4%" data-t="1885 · Esquisse d&#x27;une classification · 231 occurrences, 6,8 pour 10 000 mots"><i></i><b>6,8</b></span><span class="li-c li-c--h li-c--p" style="--h:15.9%" data-t="1889 · Principes de Berkeley (trad.) · 6 occurrences, 1,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:96.6%" data-t="1892 · Troisième Essai, 2e éd. · 143 occurrences, 8,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:30.9%" data-t="1893 · Victor Hugo, le poète · 16 occurrences, 2,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:20.0%" data-t="1896 · Introduction à la philosophie analytique · 48 occurrences, 1,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:59.3%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 516 occurrences, 5,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:61.4%" data-t="1899 · La Nouvelle Monadologie · 99 occurrences, 5,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1900 · Victor Hugo, le philosophe · 44 occurrences, 8,9 pour 10 000 mots"><i></i><b>8,9</b></span><span class="li-c li-c--a li-c--p" style="--h:70.7%" data-t="1901 · Les Dilemmes · 48 occurrences, 6,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:80.2%" data-t="1901 · Histoire et solution · 95 occurrences, 7,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:80.1%" data-t="1903 · Le Personnalisme · 110 occurrences, 7,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1904 · Les Derniers Entretiens · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:29.2%" data-t="1906 · Critique de la doctrine de Kant · 27 occurrences, 2,6 pour 10 000 mots"><i></i><b>2,6</b></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure><figure class="li-fig"><figcaption><strong>« phénomène »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« phénomène », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 43,8 (Premier Essai, 1854)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:14.6%" data-t="1842 · Manuel de philosophie moderne · 116 occurrences, 6,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:8.9%" data-t="1844 · Manuel de philosophie ancienne · 110 occurrences, 3,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1848 · Manuel républicain · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:1.3%" data-t="1851 · Gouvernement direct · 7 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1854 · Premier Essai · 644 occurrences, 43,8 pour 10 000 mots"><i></i><b>43,8</b></span><span class="li-c li-c--a li-c--p" style="--h:74.7%" data-t="1859 · Deuxième Essai · 615 occurrences, 32,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:72.7%" data-t="1864 · Troisième Essai · 235 occurrences, 31,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:22.0%" data-t="1864 · Quatrième Essai · 206 occurrences, 9,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:9.1%" data-t="1869 · Science de la morale · 114 occurrences, 4,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:83.7%" data-t="1875 · Premier Essai, 2e éd. · 1 002 occurrences, 36,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:70.4%" data-t="1875 · Deuxième Essai, 2e éd. · 731 occurrences, 30,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:0.9%" data-t="1876 · Uchronie · 5 occurrences, 0,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:10.7%" data-t="1878 · Psychologie de Hume (trad.) · 88 occurrences, 4,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:43.5%" data-t="1885 · Esquisse d&#x27;une classification · 651 occurrences, 19,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:11.8%" data-t="1889 · Principes de Berkeley (trad.) · 22 occurrences, 5,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:58.3%" data-t="1892 · Troisième Essai, 2e éd. · 427 occurrences, 25,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:5.1%" data-t="1893 · Victor Hugo, le poète · 13 occurrences, 2,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:21.9%" data-t="1896 · Introduction à la philosophie analytique · 260 occurrences, 9,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:20.2%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 869 occurrences, 8,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:37.7%" data-t="1899 · La Nouvelle Monadologie · 301 occurrences, 16,5 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:7.3%" data-t="1900 · Victor Hugo, le philosophe · 16 occurrences, 3,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:89.0%" data-t="1901 · Les Dilemmes · 299 occurrences, 39,0 pour 10 000 mots"><i></i><b>39,0</b></span><span class="li-c li-c--a li-c--p" style="--h:57.5%" data-t="1901 · Histoire et solution · 337 occurrences, 25,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:58.2%" data-t="1903 · Le Personnalisme · 395 occurrences, 25,5 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1904 · Les Derniers Entretiens · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:90.9%" data-t="1906 · Critique de la doctrine de Kant · 415 occurrences, 39,8 pour 10 000 mots"><i></i><b>39,8</b></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure><figure class="li-fig"><figcaption><strong>« liberté »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« liberté », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 52,5 (Manuel républicain, 1848)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:9.1%" data-t="1842 · Manuel de philosophie moderne · 86 occurrences, 4,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:5.4%" data-t="1844 · Manuel de philosophie ancienne · 80 occurrences, 2,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1848 · Manuel républicain · 51 occurrences, 52,5 pour 10 000 mots"><i></i><b>52,5</b></span><span class="li-c li-c--h li-c--p" style="--h:20.6%" data-t="1851 · Gouvernement direct · 136 occurrences, 10,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:0.8%" data-t="1854 · Premier Essai · 6 occurrences, 0,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:34.0%" data-t="1859 · Deuxième Essai · 335 occurrences, 17,8 pour 10 000 mots"><i></i><b>17,8</b></span><span class="li-c li-c--a li-c--p" style="--h:21.7%" data-t="1864 · Troisième Essai · 84 occurrences, 11,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:20.4%" data-t="1864 · Quatrième Essai · 229 occurrences, 10,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:36.3%" data-t="1869 · Science de la morale · 542 occurrences, 19,1 pour 10 000 mots"><i></i><b>19,1</b></span><span class="li-c li-c--r li-c--p" style="--h:1.3%" data-t="1875 · Premier Essai, 2e éd. · 18 occurrences, 0,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:34.7%" data-t="1875 · Deuxième Essai, 2e éd. · 431 occurrences, 18,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:20.5%" data-t="1876 · Uchronie · 143 occurrences, 10,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:3.5%" data-t="1878 · Psychologie de Hume (trad.) · 34 occurrences, 1,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:22.6%" data-t="1885 · Esquisse d&#x27;une classification · 405 occurrences, 11,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:1.3%" data-t="1889 · Principes de Berkeley (trad.) · 3 occurrences, 0,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:14.9%" data-t="1892 · Troisième Essai, 2e éd. · 131 occurrences, 7,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:12.1%" data-t="1893 · Victor Hugo, le poète · 37 occurrences, 6,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:17.8%" data-t="1896 · Introduction à la philosophie analytique · 253 occurrences, 9,3 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:13.7%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 704 occurrences, 7,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:15.5%" data-t="1899 · La Nouvelle Monadologie · 148 occurrences, 8,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:8.8%" data-t="1900 · Victor Hugo, le philosophe · 23 occurrences, 4,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:21.9%" data-t="1901 · Les Dilemmes · 88 occurrences, 11,5 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:12.3%" data-t="1901 · Histoire et solution · 86 occurrences, 6,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:7.4%" data-t="1903 · Le Personnalisme · 60 occurrences, 3,9 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:14.8%" data-t="1904 · Les Derniers Entretiens · 8 occurrences, 7,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:14.5%" data-t="1906 · Critique de la doctrine de Kant · 79 occurrences, 7,6 pour 10 000 mots"><i></i></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure><figure class="li-fig"><figcaption><strong>« monade »</strong> <span>pour 10 000 mots</span></figcaption><div class="li-cols" role="img" aria-label="« monade », pour 10 000 mots, par ouvrage de 1842 à 1906. Maximum : 15,4 (La Nouvelle Monadologie, 1899)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:42.3%" data-t="1842 · Manuel de philosophie moderne · 118 occurrences, 6,5 pour 10 000 mots"><i></i><b>6,5</b></span><span class="li-c li-c--a li-c--p" style="--h:5.1%" data-t="1844 · Manuel de philosophie ancienne · 22 occurrences, 0,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1848 · Manuel républicain · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--h" style="--h:0.0%" data-t="1851 · Gouvernement direct · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.4%" data-t="1854 · Premier Essai · 10 occurrences, 0,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:9.7%" data-t="1859 · Deuxième Essai · 28 occurrences, 1,5 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:7.1%" data-t="1864 · Troisième Essai · 8 occurrences, 1,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:0.3%" data-t="1864 · Quatrième Essai · 1 occurrence, 0,1 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1869 · Science de la morale · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:3.6%" data-t="1875 · Premier Essai, 2e éd. · 15 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:7.6%" data-t="1875 · Deuxième Essai, 2e éd. · 28 occurrences, 1,2 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1876 · Uchronie · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--h" style="--h:0.0%" data-t="1878 · Psychologie de Hume (trad.) · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.9%" data-t="1885 · Esquisse d&#x27;une classification · 26 occurrences, 0,8 pour 10 000 mots"><i></i></span><span class="li-c li-c--h" style="--h:0.0%" data-t="1889 · Principes de Berkeley (trad.) · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:21.7%" data-t="1892 · Troisième Essai, 2e éd. · 56 occurrences, 3,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1893 · Victor Hugo, le poète · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:0.3%" data-t="1896 · Introduction à la philosophie analytique · 1 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.0%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 61 occurrences, 0,6 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1899 · La Nouvelle Monadologie · 281 occurrences, 15,4 pour 10 000 mots"><i></i><b>15,4</b></span><span class="li-c li-c--a li-c--p" style="--h:2.6%" data-t="1900 · Victor Hugo, le philosophe · 2 occurrences, 0,4 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:19.4%" data-t="1901 · Les Dilemmes · 23 occurrences, 3,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:11.1%" data-t="1901 · Histoire et solution · 23 occurrences, 1,7 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:64.0%" data-t="1903 · Le Personnalisme · 153 occurrences, 9,9 pour 10 000 mots"><i></i><b>9,9</b></span><span class="li-c li-c--a" style="--h:0.0%" data-t="1904 · Les Derniers Entretiens · 0 occurrence, 0,0 pour 10 000 mots"><i></i></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:20.5%" data-t="1906 · Critique de la doctrine de Kant · 33 occurrences, 3,2 pour 10 000 mots"><i></i></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure></div>
<p class="li-legende"><span><i></i> ouvrages de Renouvier</span><span><i class="li-l2"></i> rééditions, traductions, ouvrage collectif</span></p>
<details class="li-valeurs li-chiffres"><summary>Lire les valeurs</summary><table><thead><tr><th>Ouvrage</th><th>« infini »</th><th>« Dieu »</th><th>« création »</th><th>« phénomène »</th><th>« liberté »</th><th>« monade »</th></tr></thead><tbody><tr><td>1842 · Manuel de philosophie moderne</td><td>15,4</td><td>35,1</td><td>2,3</td><td>6,4</td><td>4,8</td><td>6,5</td></tr><tr><td>1844 · Manuel de philosophie ancienne</td><td>8,4</td><td>9,2</td><td>1,4</td><td>3,9</td><td>2,8</td><td>0,8</td></tr><tr><td>1848 · Manuel républicain</td><td>0,0</td><td>13,4</td><td>0,0</td><td>0,0</td><td>52,5</td><td>0,0</td></tr><tr><td>1851 · Gouvernement direct</td><td>0,3</td><td>0,6</td><td>1,8</td><td>0,6</td><td>10,8</td><td>0,0</td></tr><tr><td>1854 · Premier Essai</td><td>5,8</td><td>0,3</td><td>0,4</td><td>43,8</td><td>0,4</td><td>0,7</td></tr><tr><td>1859 · Deuxième Essai</td><td>2,3</td><td>3,4</td><td>0,6</td><td>32,8</td><td>17,8</td><td>1,5</td></tr><tr><td>1864 · Troisième Essai</td><td>4,3</td><td>5,0</td><td>2,0</td><td>31,9</td><td>11,4</td><td>1,1</td></tr><tr><td>1864 · Quatrième Essai</td><td>0,6</td><td>14,4</td><td>2,2</td><td>9,6</td><td>10,7</td><td>0,1</td></tr><tr><td>1869 · Science de la morale</td><td>0,3</td><td>0,8</td><td>0,1</td><td>4,0</td><td>19,1</td><td>0,0</td></tr><tr><td>1875 · Premier Essai, 2e éd.</td><td>7,3</td><td>0,8</td><td>0,7</td><td>36,7</td><td>0,7</td><td>0,6</td></tr><tr><td>1875 · Deuxième Essai, 2e éd.</td><td>2,3</td><td>3,2</td><td>0,6</td><td>30,9</td><td>18,2</td><td>1,2</td></tr><tr><td>1876 · Uchronie</td><td>2,1</td><td>14,3</td><td>0,9</td><td>0,4</td><td>10,8</td><td>0,0</td></tr><tr><td>1878 · Psychologie de Hume (trad.)</td><td>3,6</td><td>1,7</td><td>0,4</td><td>4,7</td><td>1,8</td><td>0,0</td></tr><tr><td>1885 · Esquisse d'une classification</td><td>16,4</td><td>8,2</td><td>6,8</td><td>19,1</td><td>11,9</td><td>0,8</td></tr><tr><td>1889 · Principes de Berkeley (trad.)</td><td>5,9</td><td>12,7</td><td>1,4</td><td>5,2</td><td>0,7</td><td>0,0</td></tr><tr><td>1892 · Troisième Essai, 2e éd.</td><td>7,3</td><td>8,1</td><td>8,6</td><td>25,6</td><td>7,8</td><td>3,4</td></tr><tr><td>1893 · Victor Hugo, le poète</td><td>0,5</td><td>2,0</td><td>2,7</td><td>2,2</td><td>6,3</td><td>0,0</td></tr><tr><td>1896 · Introduction à la philosophie analytique</td><td>1,0</td><td>15,0</td><td>1,8</td><td>9,6</td><td>9,3</td><td>0,0</td></tr><tr><td>1896 · Philosophie analytique de l'histoire</td><td>3,2</td><td>21,6</td><td>5,2</td><td>8,8</td><td>7,2</td><td>0,6</td></tr><tr><td>1899 · La Nouvelle Monadologie</td><td>4,0</td><td>9,9</td><td>5,4</td><td>16,5</td><td>8,1</td><td>15,4</td></tr><tr><td>1900 · Victor Hugo, le philosophe</td><td>4,2</td><td>24,8</td><td>8,9</td><td>3,2</td><td>4,6</td><td>0,4</td></tr><tr><td>1901 · Les Dilemmes</td><td>21,5</td><td>21,0</td><td>6,3</td><td>39,0</td><td>11,5</td><td>3,0</td></tr><tr><td>1901 · Histoire et solution</td><td>11,4</td><td>26,3</td><td>7,1</td><td>25,2</td><td>6,4</td><td>1,7</td></tr><tr><td>1903 · Le Personnalisme</td><td>8,7</td><td>6,8</td><td>7,1</td><td>25,5</td><td>3,9</td><td>9,9</td></tr><tr><td>1904 · Les Derniers Entretiens</td><td>6,8</td><td>11,7</td><td>0,0</td><td>0,0</td><td>7,8</td><td>0,0</td></tr><tr><td>1906 · Critique de la doctrine de Kant</td><td>9,9</td><td>12,3</td><td>2,6</td><td>39,8</td><td>7,6</td><td>3,2</td></tr></tbody></table></details>

Trois trajectoires se ressemblent. Les mots *infini* et *Dieu* sont denses dans le *Manuel de philosophie moderne* de 1842. Ils se raréfient dans les trois premiers *Essais*, et la *Science de la morale* les emploie l'un et l'autre moins d'une fois pour 10 000 mots. Ils remontent à partir de l'*Esquisse* de 1885, *infini* aussitôt, *Dieu* par degrés jusqu'aux deux livres de métaphysique de 1901. Le mot *création* monte avec eux. Le nom de Dieu ne quitte jamais les ouvrages d'histoire, le *Quatrième Essai*, l'*Uchronie*, la *Philosophie analytique de l'histoire*, où il désigne l'objet des religions ; ce sont les traités de doctrine qui l'évitent de 1854 à 1869.

Renouvier a raconté lui-même le moment de 1842. Dans l'*Esquisse*, il écrit de sa jeunesse « j'adoptai cette doctrine des antinomies et ce panthéisme fondamental », et il ajoute « De là, le nom bizarre de Manuel de philosophie moderne, que je crus pouvoir donner au petit ouvrage où je consignai le résultat de mes études sur le cartésianisme » ([*Esquisse d'une classification systématique*, t. II, p. 368][esq2-5]). Le comptage donne à ce récit sa mesure. Le *Manuel* emploie *Dieu* 35,1 fois pour 10 000 mots et le *Premier Essai*, douze ans plus tard, 0,3 fois. La page [Comment je suis arrivé à cette conclusion](../complications/evolution.md) suit ce récit de Renouvier.

Les mêmes mots reviennent après 1885 au service d'une autre doctrine. La [septième leçon](#7-lire-le-mot-dans-son-contexte) montre que le mot *infini* a changé de voisins.

Le mot *phénomène* a la trajectoire inverse. Il est le mot des trois premiers *Essais*, où il passe 30 occurrences pour 10 000 mots. Il s'efface des ouvrages d'histoire et de morale, et il retrouve cette hauteur dans les livres de métaphysique des dernières années, les *Dilemmes* et la *Critique de la doctrine de Kant*. Le mot *monade* suit un chemin à part. Il vient en 1842 avec l'exposé de Leibniz, reste rare pendant un demi-siècle et donne son titre à *La Nouvelle Monadologie* de 1899.

<div class="li-outil" id="li-mot">
<p class="li-outil__titre">Suivre un mot</p>
<label class="li-champ" for="li-mot-champ">Un mot, ou un début de mot suivi d'un astérisque</label>
<input type="text" id="li-mot-champ" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="certitude, évolution*, kant…">
<p class="li-aide">L'outil connaît les 21 433 formes lues au moins cinq fois dans la voix de l'auteur. Il compte les formes telles qu'elles sont imprimées. Ainsi <em>loi</em> ne compte pas <em>lois</em>, tandis que <em>loi*</em> compte les deux, et aussi <em>loisir</em>.</p>
<p class="li-verdict" role="status" aria-live="polite"></p>
<div class="li-sortie"></div>
</div>

Le nom même de la doctrine a une trajectoire. Le mot *néocriticisme* se lit d'abord dans les revues, où un compte rendu de 1877 parle de « l'école néocriticiste française » ([*La Critique philosophique*, 24 mai 1877, p. 271][cp1877-4]). Il entre tard dans les livres. Une note du *Troisième Essai* de 1892 l'emploie une fois ([*Troisième Essai*, 1892, t. II, p. 270-271][e3b2-18]), le dernier tome de la *Philosophie analytique de l'histoire* 12 fois en 1897, et *Histoire et solution des problèmes métaphysiques* 33 fois en 1901, où un chapitre le prend pour titre et le définit par ses adversaires : « Le néocriticisme s'opposait premièrement à l'éclectisme, alors régnant dans l'enseignement public » ([*Histoire et solution des problèmes métaphysiques*, p. 436][hs-66]). Deux ans plus tard, Renouvier le remplace, en tête du livre qui porte le nouveau nom.

> Le personnalisme est le vrai nom qui convient à la doctrine désignée jusqu'ici sous le titre de néocriticisme.
>
> [*Le Personnalisme*, p. IV][per-2]
> {: .li-ref }

Le nouveau nom est un mot ancien sous sa plume, et il a changé de sens. Avant 1901, il désigne la croyance qui donne aux dieux la forme de personnes, et l'*Introduction* de 1896 compte, parmi les anciennes manières de définir Dieu, le « personnalisme physique ou spiritualiste » ([*Introduction à la philosophie analytique de l'histoire*, 1896, p. 586][e4b-45]). En 1901, les *Dilemmes* en font le nom d'une thèse, opposée au réalisme, et l'une de leurs sections s'intitule « La thèse du personnalisme » ([*Les Dilemmes de la métaphysique pure*, p. 233][dil-77]). Le mot reste rare. Titres à part, il se lit 6 fois dans les *Dilemmes* et 10 fois dans le livre qui le porte en titre. Sa fréquence la plus haute est celle des *Derniers Entretiens*, les paroles de Renouvier mourant recueillies par Louis Prat, où il dit « Le Personnalisme est la vérité. J'y suis venu tard, mais tout ce que j'ai écrit, directement ou indirectement, m'y a conduit pas à pas » ([*Les Derniers Entretiens*, p. 62][de-11]).

## 5. Mesurer ce qui est propre à un ouvrage

La forme *droit* se lit 1 200 fois dans la *Science de la morale*. Pour savoir si c'est beaucoup, on compare ce nombre à celui que le hasard donnerait. Les dix-neuf ouvrages de référence comptent 3 606 190 mots, dont 2 526 sont la forme *droit*. La *Science de la morale* fait 284 587 de ces mots, soit 7,9 %. Si la forme était répandue également partout, l'ouvrage en contiendrait la même part, c'est-à-dire 199. Il en contient six fois plus.

Le calcul des *spécificités*, que Pierre Lafon a proposé en 1980, donne à cet écart une mesure. On imagine une urne qui contient tous les mots du corpus, on en tire au hasard autant qu'en compte l'ouvrage, et l'on calcule la probabilité d'y trouver la forme aussi souvent qu'on l'observe, ou plus souvent. Pour *droit*, cette probabilité s'écrit avec un zéro, une virgule et plus de six cents zéros avant le premier chiffre. L'*indice de spécificité* est, à peu près, ce nombre de zéros, ici 614. Un indice de 3 répond à une chance sur mille. L'indice est négatif quand la forme est plus rare qu'attendu, et il mesure alors son déficit.

Voici le vocabulaire propre de la *Science de la morale*, chaque forme suivie de son indice.

<p class="li-mots"><span>droit <small>614</small></span> · <span>devoirs <small>257</small></span> · <span>agent <small>198</small></span> · <span>défense <small>179</small></span> · <span>société <small>177</small></span> · <span>morale <small>174</small></span> · <span>justice <small>157</small></span> · <span>guerre <small>152</small></span> · <span>droits <small>147</small></span> · <span>travail <small>131</small></span> · <span>propriété <small>121</small></span> · <span>personnes <small>116</small></span> · <span>passions <small>106</small></span> · <span>moyens <small>85</small></span> · <span>biens <small>85</small></span> · <span>respect <small>79</small></span> · <span>fins <small>78</small></span> · <span>raisonnables <small>72</small></span></p>

Les déficits disent autant que les excès. Voici les formes que l'ouvrage évite.

<p class="li-mots"><span>dieu <small>−142</small></span> · <span>monde <small>−86</small></span> · <span>philosophie <small>−84</small></span> · <span>doctrine <small>−72</small></span> · <span>esprit <small>−61</small></span> · <span>corps <small>−61</small></span> · <span>phénomènes <small>−61</small></span> · <span>infini <small>−55</small></span> · <span>idées <small>−49</small></span> · <span>descartes <small>−47</small></span> · <span>substance <small>−46</small></span> · <span>méthode <small>−46</small></span></p>

La forme *dieu* y vient en tête. La *Science de la morale* l'emploie 22 fois quand la répartition égale en ferait attendre 395. Le livre l'annonçait.

> Ainsi la morale suppose la philosophie critique. Nulle autre philosophie ne peut légitimement la constituer dans l'indépendance des religions et de leurs croyances particulières, des doctrines transcendantes, des systèmes et des hypothèses.
>
> [*Science de la morale*, t. I, p. 15][sm1-7]
> {: .li-ref }

Le comptage donne à cette indépendance son chiffre et montre que les mots *monde*, *philosophie* et *doctrine* sont évités avec le nom de Dieu.

Le *Premier Essai* de 1854 a pour vocabulaire propre celui de l'analyse de la connaissance.

<p class="li-mots"><span>représentation <small>164</small></span> · <span>synthèse <small>151</small></span> · <span>limite <small>149</small></span> · <span>quantité <small>144</small></span> · <span>nombre <small>140</small></span> · <span>quantités <small>136</small></span> · <span>indéfiniment <small>130</small></span> · <span>rapport <small>126</small></span> · <span>fonction <small>122</small></span> · <span>rapports <small>116</small></span> · <span>catégories <small>103</small></span> · <span>proposition <small>90</small></span> · <span>phénomènes <small>88</small></span> · <span>quelconque <small>83</small></span> · <span>équation <small>80</small></span> · <span>valeurs <small>80</small></span></p>

*Le Personnalisme* de 1903 surprend davantage. Son vocabulaire propre est celui d'une physique.

<p class="li-mots"><span>forces <small>100</small></span> · <span>perception <small>76</small></span> · <span>boscovich <small>74</small></span> · <span>corps <small>64</small></span> · <span>force <small>63</small></span> · <span>espace <small>56</small></span> · <span>chaleur <small>50</small></span> · <span>distances <small>50</small></span> · <span>mouvement <small>47</small></span> · <span>molécules <small>46</small></span> · <span>sensations <small>42</small></span> · <span>externe <small>40</small></span> · <span>reid <small>38</small></span> · <span>mouvements <small>37</small></span> · <span>gravitation <small>36</small></span> · <span>monades <small>34</small></span></p>

Le titre annonce une doctrine de la personne. Le livre est suivi d'une étude sur la perception externe et sur la force qui en occupe plus de la moitié, et c'est elle que le calcul fait ressortir, avec le nom de Boscovich. La page [La physique du personnalisme](../complications/physique-tardive.md) expose cette partie.

Le calcul relève tout écart, celui de l'imprimeur comme celui de l'auteur. Parmi les formes propres au *Deuxième Essai* de 1859 figurent *reconnaitre* et *connaitre*, que cette édition écrit sans accent circonflexe, et *dès-lors*, qu'elle écrit avec un trait d'union. Une liste de spécificités se lit donc toujours avec le texte.

<div class="li-outil" id="li-spec">
<p class="li-outil__titre">Le vocabulaire propre d'un ouvrage</p>
<label class="li-champ" for="li-spec-choix">Un ouvrage</label>
<select id="li-spec-choix"><option value="">Choisir…</option><option value="mpm">1842 · Manuel de philosophie moderne</option><option value="mpa">1844 · Manuel de philosophie ancienne</option><option value="mr">1848 · Manuel républicain</option><option value="e1a">1854 · Premier Essai</option><option value="e2a">1859 · Deuxième Essai</option><option value="e3a">1864 · Troisième Essai</option><option value="e4a">1864 · Quatrième Essai</option><option value="sm">1869 · Science de la morale</option><option value="uch">1876 · Uchronie</option><option value="esq">1885 · Esquisse d'une classification</option><option value="vhp">1893 · Victor Hugo, le poète</option><option value="pah">1896 · Philosophie analytique de l'histoire</option><option value="nm">1899 · La Nouvelle Monadologie</option><option value="vhf">1900 · Victor Hugo, le philosophe</option><option value="dil">1901 · Les Dilemmes</option><option value="hs">1901 · Histoire et solution</option><option value="per">1903 · Le Personnalisme</option><option value="de">1904 · Les Derniers Entretiens</option><option value="cdk">1906 · Critique de la doctrine de Kant</option></select>
<p class="li-verdict" role="status" aria-live="polite"></p>
<div class="li-sortie"></div>
</div>

<p class="li-exo">Exercice 3</p>

Dans le *Manuel de philosophie ancienne* de 1844, la forme *conscience* se lit 15 fois pour 255 attendues, et son indice est de −91. Que dit ce chiffre, et que ne dit-il pas ?

<details class="li-reponse" markdown="1">
<summary>Réponse</summary>

Il dit que le hasard n'a aucune part à cette rareté. Il laisse la cause à chercher dans le texte. Le *Manuel* expose les doctrines des Anciens dans leurs termes, où le mot *conscience* a peu d'emploi ; le *Deuxième Essai*, en 1859, l'emploiera près de quarante fois pour 10 000 mots. L'indice mesure un écart ; la lecture en donne la raison.

</details>

## 6. Comparer deux éditions

Renouvier a refait ses quatre *Essais*. Le premier et le deuxième reparaissent en 1875, le troisième en 1892, le quatrième en 1896, sous son seul sous-titre d'*Introduction à la philosophie analytique de l'histoire*. Les deux états de chaque texte sont transcrits sur ce site, ce qui permet de mesurer ce que la réédition garde, ce qu'elle retranche et ce qu'elle ajoute.

L'opération s'appelle une *collation*. Deux états d'un même texte ont en commun de longues suites de mots. Le programme relève dans la réédition toutes les suites de huit mots qui se lisent aussi dans la première édition, les raccorde par-dessus les retouches de quatre mots au plus, et tient pour *repris* tout passage ainsi formé qui compte au moins vingt mots. Le reste est *ajouté*. Entre deux ouvrages sans rapport, la même mesure ne trouve presque rien, au plus 0,1 % du texte neuf fois sur dix.

<div class="li-partage">
<div class="li-partage__ligne"><p class="li-partage__nom"><em>Premier Essai</em>, 1875 <span>296 401 mots</span></p><div class="li-seg" aria-hidden="true"><i class="li-s1" style="--w:43.8%"></i><i class="li-s2" style="--w:1.3%"></i><i class="li-s3" style="--w:54.9%"></i></div><p class="li-legende"><span><i class="li-s1"></i> 43,8 % repris de la première édition</span><span><i class="li-s2"></i> 1,3 % repris d'un autre <em>Essai</em></span><span><i class="li-s3"></i> 54,9 % ajoutés</span></p></div>
<div class="li-partage__ligne"><p class="li-partage__nom"><em>Deuxième Essai</em>, 1875 <span>272 893 mots</span></p><div class="li-seg" aria-hidden="true"><i class="li-s1" style="--w:65.4%"></i><i class="li-s2" style="--w:6.2%"></i><i class="li-s3" style="--w:28.4%"></i></div><p class="li-legende"><span><i class="li-s1"></i> 65,4 % repris de la première édition</span><span><i class="li-s2"></i> 6,2 % repris d'un autre <em>Essai</em></span><span><i class="li-s3"></i> 28,4 % ajoutés</span></p></div>
<div class="li-partage__ligne"><p class="li-partage__nom"><em>Troisième Essai</em>, 1892 <span>181 354 mots</span></p><div class="li-seg" aria-hidden="true"><i class="li-s1" style="--w:38.0%"></i><i class="li-s3" style="--w:62.0%"></i></div><p class="li-legende"><span><i class="li-s1"></i> 38,0 % repris de la première édition</span><span><i class="li-s3"></i> 62,0 % ajoutés</span></p></div>
<div class="li-partage__ligne"><p class="li-partage__nom"><em>Introduction à la philosophie analytique de l'histoire</em>, 1896 <span>282 510 mots</span></p><div class="li-seg" aria-hidden="true"><i class="li-s1" style="--w:56.6%"></i><i class="li-s3" style="--w:43.4%"></i></div><p class="li-legende"><span><i class="li-s1"></i> 56,6 % repris de la première édition</span><span><i class="li-s3"></i> 43,4 % ajoutés</span></p></div>
</div>

Les quatre rééditions sont des textes refaits. Le *Premier Essai* de 1875 a doublé de longueur, et plus de la moitié de son texte est neuve. Le *Troisième Essai* de 1892 est neuf pour plus de six dixièmes. Dans le même temps, Renouvier garde presque tout ce qu'il avait écrit. Le texte de 1854 se retrouve à 88 % dans l'édition de 1875, celui de 1859 à 94 %, celui du *Troisième Essai* de 1864 à 93 % dans l'édition de 1892. Le *Quatrième Essai* est le plus remanié, et un quart de son texte de 1864 est récrit ou retranché en 1896. Renouvier ajoute beaucoup et retranche peu, ce que l'avant-propos de 1875 annonçait.

> Je n'introduis aucun changement de quelque importance dans l'esprit ni dans les preuves ou les conclusions de l'un ni de l'autre. Mais je les reproduis corrigés, autant qu'il est en moi, quant à l'expression claire et correcte de ma pensée. J'y joins des éclaircissements, des développements de plusieurs sortes, et j'ajoute, à la fin d'un grand nombre de chapitres, des explications et des critiques relatives pour la plupart à l'état actuel de la philosophie ou des systèmes.
>
> [*Premier Essai*, 1875, t. I, p. VI][e1b1-1]
> {: .li-ref }

La collation retrouve ces ajouts où l'avant-propos les place. Les trois plus longs passages neufs du *Premier Essai* sont des *Observations et développements* placées après des chapitres de logique. Elles traitent du syllogisme, de l'induction selon Stuart Mill, et des propositions axiomatiques, avec une section sur la géométrie non-euclidéenne. Ce que Renouvier retranche vient de l'appendice qui suivait le *Premier Essai* en 1854. Il en garde une part, répartie entre le texte et les *Observations*, et il écrit de l'autre « J'ai retranché le reste, et principalement celles des formules d'analyse mathématique qui prennent un caractère déductif et ne sont pas absolument indispensables pour l'intelligence des principes » ([*Premier Essai*, 1875, t. I, p. VII][e1b1-1]).

La collation fait voir aussi un déplacement que les titres laissent deviner. En 1859, le *Deuxième Essai* s'ouvrait sur un formulaire du premier, et le *Troisième*, en 1864, sur un formulaire du deuxième. En 1875, chaque formulaire rejoint la fin de l'*Essai* qu'il résume. C'est pourquoi 1,3 % du *Premier Essai* de 1875 vient du *Deuxième* de 1859, et 6,2 % du *Deuxième Essai* de 1875 vient du *Troisième* de 1864.

Reste à savoir de quoi parlent les ajouts. Le calcul des spécificités s'applique à une réédition comme à un corpus, et l'on y compare le texte ajouté au texte repris. Voici les formes propres aux ajouts du *Premier Essai* de 1875.

<p class="li-mots"><span>mill <small>72</small></span> · <span>spencer <small>28</small></span> · <span>induction <small>23</small></span> · <span>association <small>20</small></span> · <span>stuart <small>19</small></span> · <span>idée <small>19</small></span> · <span>hamilton <small>18</small></span> · <span>inconcevable <small>14</small></span> · <span>concept <small>13</small></span> · <span>école <small>12</small></span> · <span>sensations <small>12</small></span> · <span>esprit <small>12</small></span> · <span>opinion <small>12</small></span> · <span>comte <small>11</small></span> · <span>bain <small>11</small></span> · <span>logique <small>10</small></span></p>

Les 251 occurrences du nom de Mill sont toutes dans le texte ajouté, comme celles de Spencer, de Hamilton et de Bain. L'avant-propos le disait en termes généraux, quand il invoquait « les travaux des philosophes anglais nos contemporains, qui retentissent aujourd'hui chez nous » ([*Premier Essai*, 1875, t. I, p. VI][e1b1-1]). La liste donne les noms et, avec *induction*, *association* et *inconcevable*, les questions débattues.

Les ajouts du *Troisième Essai* de 1892 ont un autre vocabulaire.

<p class="li-mots"><span>création <small>21</small></span> · <span>chute <small>14</small></span> · <span>évolution <small>13</small></span> · <span>kant <small>12</small></span> · <span>idée <small>11</small></span> · <span>monde <small>9</small></span> · <span>matière <small>8</small></span> · <span>spencer <small>8</small></span> · <span>substance <small>8</small></span> · <span>germes <small>7</small></span> · <span>agassiz <small>7</small></span> · <span>péché <small>7</small></span> · <span>créateur <small>6</small></span> · <span>chaos <small>6</small></span> · <span>idées <small>5</small></span> · <span>vie <small>5</small></span></p>

Sur les 131 occurrences du mot *création* dans la voix de l'auteur, 125 sont dans le texte ajouté, et il en va de même du mot *chute*. Le *Troisième Essai* de 1864 se passait presque de ces deux mots. L'édition de 1892 leur donne ses deux derniers chapitres, sur l'origine de l'homme et sur les origines premières et morales, et un appendice, à côté de la discussion de l'évolution, de Spencer et de Darwin. La trajectoire du mot *création*, à la quatrième leçon, montait en 1885 ; la collation montre qu'en 1892 il entre dans les *Essais*.

La page [Compliquer les Essais pour les expliquer](../complications/essais.md) résume les *Essais* chapitre par chapitre, d'après leur seconde édition.

## 7. Lire le mot dans son contexte

Un mot compté est un mot sorti de sa phrase. La *concordance* l'y remet. Elle aligne toutes les occurrences d'une forme, chacune au milieu de quelques mots de son contexte, et le lecteur parcourt ainsi en une page ce que l'auteur a fait d'un mot. Voici quatre des 279 lignes de la concordance du mot *infini* dans le *Manuel* de 1842, données comme le programme lit le texte, en minuscules et sans ponctuation.

<p class="li-brut"><span class="li-n">Manuel moderne, p. 63</span> … dieu en comprenant par là un être éternel <b>infini</b> immuable et parfait souverain et indépendant tout connaissant …<br><span class="li-n">Manuel moderne, p. 234</span> … deux ordres de phénomènes un progrès à l&#x27; <b>infini</b> dont la cause la substance et la fin …<br><span class="li-n">Manuel moderne, p. 389</span> … autre que lui cependant parce que l&#x27; auteur <b>infini</b> d&#x27; une infinité nouvelle a jeté le temps …<br><span class="li-n">Manuel moderne, p. 396</span> … lui que parce qu&#x27; elle est dans l&#x27; <b>infini</b> mais ce principe des contraires n&#x27; est pas …</p>

Et quatre des 317 lignes des deux ouvrages de 1901, les *Dilemmes* et *Histoire et solution*.

<p class="li-brut"><span class="li-n">Dilemmes, p. 49</span> … point le reculement de l&#x27; origine à l&#x27; <b>infini</b> du temps est pour eux la source d&#x27; …<br><span class="li-n">Dilemmes, p. 155</span> … implique pas les partisans du procès à l&#x27; <b>infini</b> des phénomènes pouvaient regretter qu&#x27; il eût manqué …<br><span class="li-n">Histoire et solution, p. 192</span> … des contradictions que recèle le concept de l&#x27; <b>infini</b> actuel il serait difficile d&#x27; en trouver un …<br><span class="li-n">Histoire et solution, p. 274</span> … infini c&#x27; est dans la théorie de l&#x27; <b>infini</b> qu&#x27; il faut chercher le nœud de la …</p>

Une concordance demande à être lue ligne à ligne. Le calcul des *cooccurrents* en tire pourtant un indice. On relève toutes les formes qui se trouvent à cinq mots au plus du mot étudié, et l'on demande au calcul des spécificités lesquelles s'y pressent plus que leur fréquence dans l'ouvrage ne le ferait attendre. Voici les voisins du mot *infini* en 1842, chacun suivi de son indice.

<p class="li-mots"><span>fini <small>34</small></span> · <span>éternel <small>13</small></span> · <span>finie <small>9</small></span> · <span>progrès <small>7</small></span> · <span>espace <small>6</small></span> · <span>dieu <small>6</small></span> · <span>immuable <small>5</small></span> · <span>universel <small>5</small></span> · <span>étendue <small>5</small></span> · <span>infiniment <small>4</small></span> · <span>puissance <small>4</small></span> · <span>conçu <small>4</small></span></p>

Voici ses voisins dans les trois premiers *Essais*, de 1854 à 1864.

<p class="li-mots"><span>progrès <small>13</small></span> · <span>actuel <small>12</small></span> · <span>nombre <small>11</small></span> · <span>absolu <small>11</small></span> · <span>substance <small>9</small></span> · <span>contradiction <small>9</small></span> · <span>éternelle <small>8</small></span> · <span>contradictoire <small>7</small></span> · <span>vicieux <small>6</small></span> · <span>idoles <small>6</small></span></p>

Et ses voisins en 1901.

<p class="li-mots"><span>procès <small>33</small></span> · <span>actuel <small>27</small></span> · <span>fini <small>26</small></span> · <span>nombre <small>12</small></span> · <span>actuellement <small>9</small></span> · <span>quantité <small>6</small></span> · <span>temps <small>6</small></span> · <span>attributs <small>5</small></span> · <span>concept <small>4</small></span> · <span>multiplicité <small>4</small></span></p>

En 1842, l'infini voisine avec *éternel*, *immuable*, *universel* et avec le nom de Dieu. Il est un attribut, et le *Manuel* peut écrire que « l'auteur infini d'une infinité nouvelle a jeté le temps par-dessus l'éternité, l'espace par-dessus le point, et la vie par-dessus l'être » ([*Manuel de philosophie moderne*, p. 389][mpm-36]). Dès 1854, ses voisins sont *actuel*, *nombre*, *contradiction*, *contradictoire*. Le mot désigne désormais l'infini actuel, celui d'un nombre achevé, que les *Essais* tiennent pour contradictoire. En 1901, le voisin le plus marqué est *procès*, celui du procès à l'infini, et *Histoire et solution* parle des « contradictions que recèle le concept de l'infini actuel » ([*Histoire et solution des problèmes métaphysiques*, p. 192][hs-32]). Le mot est aussi fréquent en 1901 qu'en 1842, et il a changé de camp. La doctrine que le jeune auteur adoptait est celle que l'auteur des *Dilemmes* combat. Une fréquence indique où lire, et c'est la lecture qui apprend ce changement.

## 8. Ce que le comptage établit

Le comptage a confirmé trois choses que Renouvier dit de ses propres livres, et il les a mesurées. Il évitait en 1854 les mots *objectif* et *subjectif* et les emploie en 1875. Il tenait en 1842 pour une doctrine dont les mots, *Dieu* et *infini*, quittent presque ses livres de 1854 à 1869. Il a refait ses *Essais* en ajoutant sans défaire, et ce qu'il ajoute en 1875 répond aux philosophes anglais.

Il a aussi montré ce que les préfaces ne disent pas. La *Science de la morale* évite le nom de Dieu plus qu'aucun autre mot plein. *Le Personnalisme* a le vocabulaire d'une physique, et le mot qui lui donne son titre, d'abord employé pour les dieux des mythologies, ne s'y lit que 10 fois dans le texte courant. Les mots de la théologie, *Dieu*, *création*, *chute*, reviennent à partir de 1885 et entrent en 1892 dans le *Troisième Essai*. Le mot *infini* revient avec eux, pour désigner cette fois la thèse adverse.

Ces résultats ont trois limites. Ils portent sur les livres, sans les articles des revues. Ils portent sur des formes, de sorte que *loi* et *lois* sont comptées à part et que *être* confond le verbe et le nom. Ils dépendent enfin de l'état des transcriptions, dont la relecture se poursuit ; un mot lu une ou deux fois dans un ouvrage peut être une faute de lecture, et cette page ne conclut que sur des nombres qui supportent quelques fautes. La page [Méthode et reproductibilité](methode.md) détaille ces limites et donne le moyen de refaire chaque calcul.

## Sources

Les citations suivent les éditions transcrites sur ce site, aux pages indiquées. La liste complète des vingt-six ouvrages dépouillés figure à la [première leçon](#1-le-corpus).

- Charles Renouvier, [*Manuel de philosophie moderne*][s-mpm], Paris, Paulin, 1842.
- Charles Renouvier, *Essais de critique générale. Premier Essai*, [première édition][s-e1a], Paris, Ladrange, 1854 ; 2e édition, Paris, Au Bureau de la *Critique philosophique*, 1875, [tome I][s-e1b1], [tome II][s-e1b2] et [tome III][s-e1b3].
- Charles Renouvier, [*Science de la morale*][s-sm], Paris, Ladrange, 1869.
- Charles Renouvier, *Esquisse d'une classification systématique des doctrines philosophiques*, Paris, Au Bureau de la *Critique philosophique*, 1885-1886, [tome I][s-esq1] et [tome II][s-esq2].
- Charles Renouvier, *Essais de critique générale. Troisième Essai. Les Principes de la nature*, 2e édition, Paris, 1892, [tome I][s-e3b1] et [tome II][s-e3b2].
- Charles Renouvier, [*Introduction à la philosophie analytique de l'histoire*][s-e4b], nouvelle édition, Paris, Ernest Leroux, 1896.
- Charles Renouvier, [*Les Dilemmes de la métaphysique pure*][s-dil], Paris, Félix Alcan, 1901.
- Charles Renouvier, [*Histoire et solution des problèmes métaphysiques*][s-hs], Paris, Félix Alcan, 1901.
- Charles Renouvier, [*Le Personnalisme, suivi d'une étude sur la perception externe et sur la force*][s-per], Paris, Félix Alcan, 1903.
- Charles Renouvier, [*Les Derniers Entretiens*][s-de], recueillis par Louis Prat, 1904 ; réimpression, Paris, Vrin, 1930.
- [*La Critique philosophique*][s-cp1877], sixième année, tome I, n° 17, 24 mai 1877.

Sur les méthodes :

- Pierre Lafon, « Sur la variabilité de la fréquence des formes dans un corpus », *Mots*, n° 1, octobre 1980, p. 127-165.
- George Kingsley Zipf, *The Psycho-Biology of Language*, Boston, Houghton Mifflin, 1935.

Le programme, ses résultats et ses fichiers de contrôle sont décrits à la page [Méthode et reproductibilité](methode.md).

<script>
(function () {
  /* la valeur d'une colonne au survol : une seule bulle pour toute la page */
  if (document.documentElement.getAttribute('data-li-bulle')) return;
  document.documentElement.setAttribute('data-li-bulle', '1');
  var bulle = document.createElement('div');
  bulle.className = 'li-bulle'; bulle.hidden = true; bulle.setAttribute('role', 'tooltip');
  document.body.appendChild(bulle);
  function place(cible) {
    var r = cible.getBoundingClientRect(), l = bulle.offsetWidth, h = bulle.offsetHeight;
    var x = Math.min(Math.max(8, r.left + r.width / 2 - l / 2), window.innerWidth - l - 8);
    var y = r.top - h - 8; if (y < 8) y = r.bottom + 8;
    bulle.style.left = x + 'px'; bulle.style.top = y + 'px';
  }
  function montre(e) {
    var c = e.target.closest ? e.target.closest('[data-t]') : null;
    if (!c) { bulle.hidden = true; return; }
    bulle.textContent = c.getAttribute('data-t'); bulle.hidden = false; place(c);
  }
  document.addEventListener('pointerover', montre);
  document.addEventListener('pointerdown', montre);
  document.addEventListener('scroll', function () { bulle.hidden = true; }, true);
})();
</script>
<script>
(function () {
  var racine = document.getElementById('li-mot');
  if (!racine || racine.getAttribute('data-pret')) return;
  racine.setAttribute('data-pret', '1');
  var champ = racine.querySelector('#li-mot-champ'), verdict = racine.querySelector('.li-verdict'), sortie = racine.querySelector('.li-sortie');
  var donnees = null, attente = null, minuterie = null;
  function nombre(x, d) {
    var s = d ? x.toFixed(d) : String(Math.round(x)), p = s.split('.');
    p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0');
    return p[0] + (p[1] ? ',' + p[1] : '');
  }
  function echappe(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  function charge(suite) {
    if (donnees) { suite(); return; }
    if (!attente) {
      verdict.textContent = 'Chargement du tableau des fréquences…';
      attente = fetch(new URL('../frequences.json', location.href)).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
        .then(function (j) { donnees = j; });
    }
    attente.then(suite).catch(function () { attente = null; verdict.textContent = 'Le tableau des fréquences n\'a pas pu être chargé.'; });
  }
  function cherche() {
    var q = champ.value.toLowerCase().replace(/[’]/g, "'").replace(/^\s+|\s+$/g, '');
    sortie.innerHTML = '';
    if (!q) { verdict.textContent = ''; return; }
    var F = donnees.formes, O = donnees.ouvrages, formes = [], k;
    if (q.charAt(q.length - 1) === '*') {
      var debut = q.slice(0, -1);
      if (debut.length < 2) { verdict.textContent = 'Deux lettres au moins avant l\'astérisque.'; return; }
      for (k in F) if (k.lastIndexOf(debut, 0) === 0) formes.push(k);
    } else if (F[q]) formes.push(q);
    if (!formes.length) {
      var voisines = [], tete = q.replace(/\*$/, '').slice(0, 4);
      for (k in F) if (tete.length >= 3 && k.lastIndexOf(tete, 0) === 0 && voisines.length < 10) voisines.push(k);
      verdict.textContent = 'Cette forme ne se lit pas cinq fois dans la voix de l\'auteur.' + (voisines.length ? ' Formes voisines\u00a0: ' + voisines.join(', ') + '.' : '');
      return;
    }
    formes.sort();
    var comptes = O.map(function () { return 0; }), total = 0;
    formes.forEach(function (f) { var v = F[f]; for (var i = 0; i < v.length; i += 2) { comptes[v[i]] += v[i + 1]; total += v[i + 1]; } });
    var taux = comptes.map(function (c, i) { return 1e4 * c / O[i][4]; }), max = Math.max.apply(null, taux) || 1;
    var tries = taux.map(function (t, i) { return i; }).filter(function (i) { return O[i][3] === 'A' && comptes[i]; }).sort(function (a, b) { return taux[b] - taux[a]; }), rangs = [];
    // La plus haute colonne donne l'échelle et porte toujours sa valeur ; les suivantes la portent si elles atteignent
    // le quart de l'échelle et ne touchent ni une autre valeur écrite ni une colonne voisine plus haute.
    rangs = [taux.indexOf(max)];
    tries.forEach(function (i) {
      if (rangs.length < 3 && taux[i] >= 0.25 * max && rangs.every(function (j) { return Math.abs(i - j) >= 3; }) &&
          (i === 0 || taux[i - 1] <= taux[i]) && (i === O.length - 1 || taux[i + 1] <= taux[i])) rangs.push(i);
    });
    var cols = '', ans = '';
    O.forEach(function (o, i) {
      var cl = 'li-c li-c--' + o[3].toLowerCase() + (comptes[i] ? ' li-c--p' : '') + (i === 0 ? ' li-c--g' : i === O.length - 1 ? ' li-c--d' : '');
      var et = rangs.indexOf(i) >= 0 && comptes[i] ? '<b>' + nombre(taux[i], 1) + '</b>' : '';
      cols += '<span class="' + cl + '" style="--h:' + (100 * taux[i] / max).toFixed(1) + '%" data-t="' + echappe(o[2] + ' · ' + o[1] + ' · ' + nombre(comptes[i]) + ' occurrences, ' + nombre(taux[i], 1) + ' pour 10\u00a0000 mots') + '"><i></i>' + et + '</span>';
      ans += '<span><span>' + o[2] + '</span></span>';
    });
    var premier = -1;
    for (k = 0; k < O.length; k++) if (comptes[k] && O[k][3] !== 'H') { premier = k; break; }
    var haut = tries.length ? tries[0] : rangs[0];
    verdict.textContent = (formes.length > 1 ? formes.length + ' formes, ' : '«\u00a0' + formes[0] + '\u00a0»\u00a0: ') + nombre(total) + ' occurrences dans la voix de l\'auteur. Fréquence la plus haute' + (tries.length ? ', parmi les ouvrages de Renouvier' : '') + '\u00a0: ' + O[haut][1] + ' (' + O[haut][2] + '), ' + nombre(taux[haut], 1) + ' pour 10\u00a0000 mots.';
    var h = '<div class="li-cols" role="img" aria-label="Fréquence pour 10\u00a0000 mots, par ouvrage, de 1842 à 1906">' + cols + '</div><div class="li-ans" aria-hidden="true">' + ans + '</div>' +
      '<p class="li-legende"><span><i></i> ouvrages de Renouvier</span><span><i class="li-l2"></i> rééditions, traductions, ouvrage collectif</span></p>';
    if (formes.length > 1) h += '<p class="li-aide">Formes comptées\u00a0: ' + formes.slice(0, 40).map(echappe).join(', ') + (formes.length > 40 ? '…' : '') + '.</p>';
    if (premier >= 0) {
      // Une ou deux occurrences dans le premier ouvrage : la date tient à la lecture d'un mot, et se vérifie dans le texte.
      var seul = comptes[premier] <= 2;
      h += '<p class="li-aide">Premier ouvrage où ' + (formes.length > 1 ? 'l\'une de ces formes' : 'la forme') + ' se lit\u00a0: <a href="' + new URL('../../../' + O[premier][5], location.href).pathname + '">' +
        echappe(O[premier][1]) + '</a> (' + O[premier][2] + '), ' + nombre(comptes[premier]) + (comptes[premier] > 1 ? ' occurrences' : ' occurrence') + '.' +
        (seul ? ' Un compte aussi bas peut tenir à une faute de transcription et se vérifie dans le texte.' : '') + '</p>';
    }
    h += '<details class="li-valeurs li-chiffres"><summary>Lire les valeurs</summary><table><thead><tr><th>Ouvrage</th><th>Occurrences</th><th>Pour 10 000 mots</th></tr></thead><tbody>';
    O.forEach(function (o, i) { h += '<tr><td>' + o[2] + ' · ' + echappe(o[1]) + '</td><td>' + nombre(comptes[i]) + '</td><td>' + nombre(taux[i], 1) + '</td></tr>'; });
    sortie.innerHTML = h + '</tbody></table></details>';
  }
  champ.addEventListener('input', function () {
    clearTimeout(minuterie);
    minuterie = setTimeout(function () { charge(cherche); }, 220);
  });
  champ.addEventListener('keydown', function (e) { if (e.key === 'Enter') { clearTimeout(minuterie); charge(cherche); } });
})();
</script>
<script>
(function () {
  var racine = document.getElementById('li-spec');
  if (!racine || racine.getAttribute('data-pret')) return;
  racine.setAttribute('data-pret', '1');
  var choix = racine.querySelector('#li-spec-choix'), verdict = racine.querySelector('.li-verdict'), sortie = racine.querySelector('.li-sortie');
  var donnees = null, attente = null;
  function nombre(x, d) {
    var s = d ? Math.abs(x).toFixed(d) : String(Math.round(Math.abs(x))), p = s.split('.');
    p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, '\u00a0');
    return (x < 0 ? '−' : '') + p[0] + (p[1] ? ',' + p[1] : '');
  }
  function echappe(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  function liste(titre, L, n) {
    var h = '<div><h4>' + titre + '</h4><p class="li-liste__tete" aria-hidden="true"><span>lues / attendues</span><span>indice</span></p><ol class="li-liste">';
    L.slice(0, n).forEach(function (x) {
      h += '<li aria-label="' + echappe(x[0]) + '\u00a0: ' + nombre(x[1]) + ' occurrences pour ' + nombre(x[2]) + ' attendues, indice ' + nombre(x[3]) + '"><span class="li-f">' + echappe(x[0]) +
        '</span><span class="li-n">' + nombre(x[1]) + ' / ' + nombre(x[2]) + '</span><span class="li-n li-i">' + nombre(x[3]) + '</span></li>';
    });
    return h + '</ol></div>';
  }
  function montre() {
    var d = donnees.specificites.ouvrages[choix.value];
    if (!d) { sortie.innerHTML = ''; verdict.textContent = ''; return; }
    verdict.textContent = 'Chaque ligne donne la forme, ses occurrences dans l\'ouvrage, le nombre qu\'une répartition égale ferait attendre, et l\'indice.';
    sortie.innerHTML = '<div class="li-listes">' + liste('Mots pleins en excès', d.plus, 24) + liste('Mots pleins en déficit', d.moins, 24) +
      liste('Mots grammaticaux en excès', d.plus_grammaticaux, 10) + liste('Mots grammaticaux en déficit', d.moins_grammaticaux, 10) + '</div>';
  }
  choix.addEventListener('change', function () {
    if (!choix.value) { sortie.innerHTML = ''; verdict.textContent = ''; return; }
    if (donnees) { montre(); return; }
    if (!attente) {
      verdict.textContent = 'Chargement des résultats…';
      attente = fetch(new URL('../resultats.json', location.href)).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) { donnees = j; });
    }
    attente.then(montre).catch(function () { attente = null; verdict.textContent = 'Les résultats n\'ont pas pu être chargés.'; });
  });
})();
</script>

[s-mpm]: ../../oeuvres/manuels/philosophie-moderne.md
[s-e1a]: ../../oeuvres/essais-1re-edition/premier.md
[s-e1b1]: ../../oeuvres/essais/premier/tome-1.md
[s-e1b2]: ../../oeuvres/essais/premier/tome-2.md
[s-e1b3]: ../../oeuvres/essais/premier/tome-3.md
[s-sm]: ../../oeuvres/autres/science-morale/tome-1.md
[s-esq1]: ../../oeuvres/autres/esquisse/tome-1.md
[s-esq2]: ../../oeuvres/autres/esquisse/tome-2.md
[s-e3b1]: ../../oeuvres/essais/troisieme/tome-1.md
[s-e3b2]: ../../oeuvres/essais/troisieme/tome-2.md
[s-e4b]: ../../oeuvres/philosophie-analytique/introduction.md
[s-dil]: ../../oeuvres/autres/dilemmes.md
[s-hs]: ../../oeuvres/autres/histoire-solution.md
[s-per]: ../../oeuvres/autres/personnalisme.md
[s-de]: ../../oeuvres/autres/derniers-entretiens.md
[s-cp1877]: ../../revues/critique-philosophique/serie-1/1877/tome-1/numero-17.md

[cp1877-4]: ../../revues/critique-philosophique/serie-1/1877/tome-1/numero-17.md#manuel-de-la-philosophie-de-l-etre-catechisme-de-la-religion
[de-11]: ../../oeuvres/autres/derniers-entretiens.md#le-moi-la-personne
[dil-77]: ../../oeuvres/autres/dilemmes.md#lxx
[e1b1-1]: ../../oeuvres/essais/premier/tome-1.md#avant-propos
[e1b1-9]: ../../oeuvres/essais/premier/tome-1.md#observations-et-developpements_1
[e3b2-18]: ../../oeuvres/essais/troisieme/tome-2.md#appendice
[e4b-45]: ../../oeuvres/philosophie-analytique/introduction.md#chapitre-xxx
[esq2-5]: ../../oeuvres/autres/esquisse/tome-2.md#comment-je-suis-arrive-a-cette-conclusion
[hs-32]: ../../oeuvres/autres/histoire-solution.md#xxv-lanarchie-intellectuelle-de-la-renaissance-le-scepticisme-pascal-et-descartes
[hs-66]: ../../oeuvres/autres/histoire-solution.md#le-neocriticisme
[mpm-36]: ../../oeuvres/manuels/philosophie-moderne.md#ii-du-principe-de-la-contradiction
[per-2]: ../../oeuvres/autres/personnalisme.md#le-personnalisme_1
[sm1-7]: ../../oeuvres/autres/science-morale/tome-1.md#chapitre-iii-digression-sur-la-morale-en-tant-que-science
