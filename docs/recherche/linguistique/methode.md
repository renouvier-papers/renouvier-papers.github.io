---
title: "Méthode et reproductibilité"
description: "Comment sont obtenus les chiffres des pages de lexicométrie et d'étiquetage. Les textes, les règles de découpage, les mesures, l'étiqueteur, les fichiers qui permettent de tout refaire et les limites de l'ensemble."
---

# Méthode et reproductibilité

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

Les pages [Lexicométrie](lexicometrie.md) et [Étiquetage morpho-syntaxique](etiquetage-morphosyntaxique.md) avancent des chiffres. Celle-ci dit comment chacun est obtenu, avec quoi on peut le refaire, et à partir d'où il cesse d'être sûr. Un résultat de comptage vaut ce que valent trois choses, les textes comptés, les règles du comptage et le contrôle qu'un autre peut en faire. La première section donne le moyen de ce contrôle, les suivantes décrivent les textes puis les règles, et la huitième rassemble les limites.

Cinq fichiers accompagnent la page.

- [depouillement.py](depouillement.py), le programme, écrit en Python sans aucune bibliothèque à installer ;
- [resultats.json](resultats.json), tous les tableaux et toutes les mesures dont les deux pages tirent leurs chiffres ;
- [frequences.json](frequences.json), les occurrences de chaque forme dans chaque ouvrage, que lit l'outil « Suivre un mot » ;
- [echantillon-reference.tsv](echantillon-reference.tsv), les cent trente passages et leur annotation de référence, qui servent à juger l'étiqueteur ;
- [controle-etiquettes.tsv](controle-etiquettes.tsv), les mille occurrences relues une à une pour le contrôle par étiquette.

## 1. Refaire les calculs

Le programme lit les transcriptions telles qu'elles sont publiées, dans le dossier `docs/oeuvres` du [dépôt du site](https://github.com/renouvier-papers/renouvier-papers.github.io). Il suffit d'une copie de ce dépôt et de Python, version 3.8 ou plus récente. Depuis le dossier du dépôt, la commande suivante refait tout en une minute environ et écrit ses résultats dans un dossier `sortie`.

```
python3 docs/recherche/linguistique/depouillement.py
```

Trois variantes servent au contrôle et à l'exploration.

```
python3 docs/recherche/linguistique/depouillement.py --temoins
python3 docs/recherche/linguistique/depouillement.py --mot "infini*"
python3 docs/recherche/linguistique/depouillement.py --phrase "Si l'on entend par matière une chose en soi, la matière n'existe pas."
```

La première compare le calcul aux résultats publiés et signale tout écart. La deuxième donne la trajectoire d'un mot, ou de toutes les formes qui commencent comme lui, avec quelques contextes. La troisième étiquette une phrase.

Le calcul est déterministe, et deux exécutions sur les mêmes fichiers donnent les mêmes nombres. Les tirages au hasard, ceux des échantillons et des lignes de concordance, partent d'une graine fixe. Voici quelques *valeurs-témoins*. Qui les retrouve a reproduit le calcul.

<div class="li-chiffres" markdown="1">

| Valeur-témoin | |
|---|---|
| mots du corpus | 5 327 950 |
| mots du Premier Essai de 1854 | 148 430 |
| formes différentes (voix de l'auteur, ouvrages de référence) | 51 029 |
| occurrences de « infini » dans le Manuel de 1842 | 279 |
| spécificité de « droit » dans la Science de la morale | 614,3 |
| part du Premier Essai de 1875 reprise de 1854 | 43,8 % |
| mots étiquetés | 65,3 % |
| infinitifs attestés | 1 538 |
| « je » pour 10 000 mots dans le Premier Essai de 1854 | 41,11 |
| part de « ne … point » dans l'Uchronie | 31,4 % |
| « lorsque » pour 10 000 mots dans le Personnalisme | 0,45 |

</div>

Les transcriptions du site continuent d'être relues, et chaque correction déplace légèrement les comptes. Les résultats publiés portent donc l'empreinte des fichiers lus, `fd198ae6d7a5a82c`, qui répond à l'état du dépôt à la fin de novembre 2026. Quand les transcriptions ont changé depuis, l'option `--temoins` le dit et donne la liste des écarts.

## 2. Les textes

Le corpus réunit les vingt-six ouvrages de la rubrique [Œuvres](../../oeuvres/index.md), en 37 fichiers. Le tableau donne l'identifiant que chaque ouvrage porte dans les fichiers de résultats, son statut et ses dimensions.

<div class="li-chiffres li-textes" markdown="1">

| | Année | Ouvrage | Mots | Voix de l'auteur | Phrases |
|---|---|---|---|---|---|
| `mpm` | 1842 | [*Manuel de philosophie moderne*](../../oeuvres/manuels/philosophie-moderne.md) | 183 797 | 181 090 | 5 172 |
| `mpa` | 1844 | *Manuel de philosophie ancienne*, [t. I](../../oeuvres/manuels/philosophie-ancienne/tome-1.md), [t. II](../../oeuvres/manuels/philosophie-ancienne/tome-2.md) | 295 018 | 281 502 | 10 724 |
| `mr` | 1848 | [*Manuel républicain de l'homme et du citoyen*](../../oeuvres/manuels/republicain.md) | 9 762 | 9 723 | 569 |
| `gd` | 1851 | [*Gouvernement direct*](../../oeuvres/manuels/gouvernement-direct.md) <span class="li-statut">à part</span> | 127 077 | 125 821 | 4 422 |
| `e1a` | 1854 | [*Premier Essai, 1re édition*](../../oeuvres/essais-1re-edition/premier.md) | 148 430 | 146 918 | 4 886 |
| `e2a` | 1859 | [*Deuxième Essai, 1re édition*](../../oeuvres/essais-1re-edition/deuxieme.md) | 189 239 | 187 746 | 5 369 |
| `e3a` | 1864 | [*Troisième Essai, 1re édition*](../../oeuvres/essais-1re-edition/troisieme.md) | 73 828 | 73 728 | 2 103 |
| `e4a` | 1864 | [*Quatrième Essai*](../../oeuvres/essais/quatrieme.md) | 215 903 | 213 996 | 5 929 |
| `sm` | 1869 | *Science de la morale*, [t. I](../../oeuvres/autres/science-morale/tome-1.md), [t. II](../../oeuvres/autres/science-morale/tome-2.md) | 284 800 | 284 587 | 6 745 |
| `e1b` | 1875 | *Premier Essai, 2e édition*, [t. I](../../oeuvres/essais/premier/tome-1.md), [t. II](../../oeuvres/essais/premier/tome-2.md), [t. III](../../oeuvres/essais/premier/tome-3.md) <span class="li-statut">réédition</span> | 296 401 | 273 208 | 8 632 |
| `e2b` | 1875 | *Deuxième Essai, 2e édition*, [t. I](../../oeuvres/essais/deuxieme/tome-1.md), [t. II](../../oeuvres/essais/deuxieme/tome-2.md), [t. III](../../oeuvres/essais/deuxieme/tome-3.md) <span class="li-statut">réédition</span> | 272 893 | 236 910 | 7 740 |
| `uch` | 1876 | [*Uchronie*](../../oeuvres/autres/uchronie.md) | 147 546 | 132 852 | 3 852 |
| `hum` | 1878 | [*Hume, Traité de la nature humaine (traduction)*](../../oeuvres/traductions/psychologie-hume.md) <span class="li-statut">à part</span> | 190 381 | 187 456 | 5 211 |
| `esq` | 1885 | *Esquisse d'une classification systématique*, [t. I](../../oeuvres/autres/esquisse/tome-1.md), [t. II](../../oeuvres/autres/esquisse/tome-2.md) | 397 776 | 341 184 | 8 764 |
| `ber` | 1889 | [*Berkeley, Principes de la connaissance humaine (traduction)*](../../oeuvres/traductions/principes-berkeley.md) <span class="li-statut">à part</span> | 44 496 | 42 631 | 1 199 |
| `e3b` | 1892 | *Troisième Essai, 2e édition*, [t. I](../../oeuvres/essais/troisieme/tome-1.md), [t. II](../../oeuvres/essais/troisieme/tome-2.md) <span class="li-statut">réédition</span> | 181 354 | 167 004 | 4 612 |
| `vhp` | 1893 | [*Victor Hugo, le poète*](../../oeuvres/autres/victor-hugo-poete.md) | 69 865 | 58 461 | 2 074 |
| `e4b` | 1896 | [*Introduction à la philosophie analytique de l'histoire*](../../oeuvres/philosophie-analytique/introduction.md) <span class="li-statut">réédition</span> | 282 510 | 271 053 | 7 416 |
| `pah` | 1896 | *Philosophie analytique de l'histoire*, [t. I](../../oeuvres/philosophie-analytique/tome-1.md), [t. II](../../oeuvres/philosophie-analytique/tome-2.md), [t. III](../../oeuvres/philosophie-analytique/tome-3.md), [t. IV](../../oeuvres/philosophie-analytique/tome-4.md) | 1 118 061 | 982 934 | 30 174 |
| `nm` | 1899 | [*La Nouvelle Monadologie*](../../oeuvres/autres/nouvelle-monadologie.md) | 190 037 | 182 103 | 4 791 |
| `vhf` | 1900 | [*Victor Hugo, le philosophe*](../../oeuvres/autres/victor-hugo.md) | 66 831 | 49 636 | 2 474 |
| `dil` | 1901 | [*Les Dilemmes de la métaphysique pure*](../../oeuvres/autres/dilemmes.md) | 78 522 | 76 634 | 2 080 |
| `hs` | 1901 | [*Histoire et solution des problèmes métaphysiques*](../../oeuvres/autres/histoire-solution.md) | 143 510 | 133 651 | 3 526 |
| `per` | 1903 | [*Le Personnalisme*](../../oeuvres/autres/personnalisme.md) | 173 023 | 154 945 | 3 994 |
| `de` | 1904 | [*Les Derniers Entretiens*](../../oeuvres/autres/derniers-entretiens.md) | 13 678 | 10 293 | 609 |
| `cdk` | 1906 | [*Critique de la doctrine de Kant*](../../oeuvres/autres/critique-kant.md) | 133 212 | 104 207 | 3 106 |

</div>

Le statut règle l'emploi de chaque ouvrage. Les dix-neuf ouvrages sans mention forment la *référence*, sur laquelle se calculent les fréquences d'ensemble, les spécificités et les profils de mots grammaticaux. Les quatre *rééditions* reprennent en partie un texte déjà compté ; elles figurent dans les trajectoires et font l'objet de la collation. Trois ouvrages sont tenus *à part*. Le *Gouvernement direct* est un ouvrage collectif. La *Psychologie de Hume* joint à la traduction de Renouvier et de Pillon une introduction de Pillon et la traduction des *Essais* par Mérian. Les *Principes* de Berkeley sont une traduction.

Quatre éditions appellent une précision. *Victor Hugo, le poète* est transcrit d'après la deuxième édition, de 1897, et rangé à la date de la première, 1893. *Les Derniers Entretiens* suivent la réimpression de 1930 ; les notes, qui sont de Louis Prat, sont écartées. La *Critique de la doctrine de Kant*, posthume, est comptée sans l'avant-propos de Prat. La traduction de Berkeley, parue dans *La Critique philosophique* en 1889, est lue dans l'édition de 1920.

## 3. Du fichier au texte

Une transcription contient plus que le texte de Renouvier. Le programme écarte ce qui n'en est pas et répare ce que la mise en page a coupé. Les nombres entre parenthèses sont ceux du corpus entier.

**Ce qui est écarté.** L'en-tête technique de chaque fichier et la notice de source ; les titres (1 758), qui servent seulement de frontières ; les tables, les index et les errata (4 468 lignes) ; les tableaux (826 lignes) ; les vers et les lignes brisées (3 806 lignes), qui sont presque toujours des citations ; les formules mathématiques (1 832) ; les appels de note.

**Ce qui est gardé.** Le texte courant et les notes de l'auteur (6 891 notes), où qu'elles soient placées dans le fichier. Les 16 885 débuts de page sont retenus comme des repères, ce qui permet de donner le lieu de chaque mot.

**Ce qui est recollé.** Un mot coupé en fin de ligne ou par un changement de page est rétabli (5 873 cas). *Probable-*, suivi du repère de la page 71 puis de *ment*, redevient *probablement*.

## 4. Le mot et la phrase

Le texte est découpé en *formes*. Une forme est une suite de lettres, écrite en minuscules, avec ses traits d'union et son apostrophe. *L'*, *qu'*, *c'est-à-dire*, *aujourd'hui* et *quelques-uns* sont chacun une forme. Trois réglages tiennent à l'orthographe du temps et à la grammaire.

- Le pronom attaché au verbe en est détaché, de sorte que *est-il* donne *est* et *il*, et *dira-t-on* donne *dira* et *on*.
- *Très-grand*, que les éditions anciennes impriment avec un trait d'union, donne *très* et *grand*.
- Les capitales imprimées sans accent sont rétablies quand la forme accentuée existe et que la forme nue ne se lit presque jamais en minuscules. *Etat* est ainsi compté avec *état*, *Eglise* avec *église* (106 formes, 665 occurrences).

Ne sont pas des mots les nombres et les symboles des formules (18 387), les chiffres romains (4 865), les mots grecs (2 938) et les lettres isolées (11 797), qui sont des abréviations ou des symboles, à l'exception de *a*, *à*, *y* et *ô*.

Aucun mot n'est ramené à son entrée de dictionnaire. *Loi* et *lois*, *est* et *était* sont des formes distinctes, et *être* réunit le verbe et le nom. Ce choix garde le compte fidèle à ce qui est imprimé. Il oblige à nommer les formes que l'on additionne, ce que fait le fichier de résultats pour chaque trajectoire.

Une *phrase* finit au point, au point d'interrogation, au point d'exclamation ou aux points de suspension que suit une majuscule. Le point des abréviations courantes, *M.*, *chap.*, *etc.*, *ibid.*, ne finit rien. Le corpus compte 146 173 phrases.

## 5. La voix de l'auteur

Les mesures portent sur le texte de Renouvier, citations écartées. Le programme suit les guillemets. Un passage ouvert par « et fermé par » est une citation s'il compte au moins six mots ; plus court, il est tenu pour un mot ou une expression que l'auteur mentionne, et il reste dans sa voix. Les imprimeurs du dix-neuvième siècle répètent le guillemet fermant en tête de chaque ligne ou de chaque alinéa d'une longue citation. Le programme reconnaît ces guillemets de suite à leur répétition, deux guillemets fermants à moins de seize mots l'un de l'autre, et ne les prend pas pour des fins de citation (518 cas).

La règle a ses ratés. On compte 254 guillemets fermants sans ouverture et 218 citations que rien ne referme, par la faute de l'imprimeur ou de la transcription ; le programme referme alors la citation à la fin de l'alinéa. Un passage cité sans guillemets, en retrait ou en italique, lui échappe, et il est compté dans la voix de l'auteur. Les vers, écartés d'avance, ne posent pas cette difficulté.

## 6. Les mesures

**La fréquence relative** d'une forme dans un ouvrage est le nombre de ses occurrences divisé par le nombre de mots de la voix de l'auteur dans cet ouvrage, multiplié par 10 000.

**L'indice de spécificité** suit le modèle de Pierre Lafon. Soit un ensemble de \(N\) mots où une forme revient \(K\) fois, et une partie de \(n\) mots où on l'observe \(k\) fois. Si les \(n\) mots étaient tirés au hasard parmi les \(N\), la probabilité d'y trouver la forme exactement \(j\) fois serait celle de la loi hypergéométrique.

\[ P(j) = \frac{\binom{K}{j}\binom{N-K}{n-j}}{\binom{N}{n}} \]

Quand la forme est plus fréquente qu'attendu, c'est-à-dire quand \(k\) dépasse \(nK/N\), l'indice est l'opposé du logarithme décimal de la probabilité d'en trouver \(k\) ou davantage. Quand elle est plus rare, il est le logarithme décimal de la probabilité d'en trouver \(k\) ou moins, et il est négatif. Le calcul est exact, sans approximation par une loi normale. L'ensemble est la voix de l'auteur dans les dix-neuf ouvrages de référence, et seules les formes qui y reviennent au moins dix fois sont examinées.

**Les cooccurrents** d'un mot sont les formes qui se lisent à cinq mots au plus de l'une de ses occurrences. Leur indice est une spécificité, où la partie est l'ensemble de ces voisinages et le tout l'ouvrage ou le groupe d'ouvrages étudié.

**La collation** de deux textes ramène d'abord chaque forme à ses lettres nues, sans accent ni trait d'union, pour qu'une différence d'orthographe n'arrête rien. Elle marque ensuite, dans le second texte, toute suite de 8 mots qui se lit aussi dans le premier, raccorde les suites que séparent 4 mots au plus, et retient les passages d'au moins 20 mots. Ces trois seuils ont été choisis pour qu'une retouche de quelques mots ne coupe pas un passage repris et pour que deux textes sans rapport ne se rencontrent pas. Entre deux ouvrages quelconques du corpus, la part commune est au plus de 0,1 % neuf fois sur dix, et elle ne passe 1 % que là où Renouvier se reprend ou se cite.

**Le Delta** de John Burrows compare des profils. Le programme coupe la voix de l'auteur de chaque ouvrage en tranches de 10 000 mots, y compte les cent mots grammaticaux les plus fréquents du corpus de référence, et exprime chaque compte en écarts-types autour de la moyenne des tranches. Le profil d'un ouvrage est la moyenne de ses tranches, et le Delta de deux ouvrages la moyenne des différences absolues entre leurs profils. La carte des ouvrages retient les deux premiers axes principaux des profils des ouvrages de référence qui comptent au moins quatre tranches.

Les articles de Pierre Lafon et de John Burrows sont cités aux sources des pages de [lexicométrie](lexicometrie.md#sources) et d'[étiquetage](etiquetage-morphosyntaxique.md#sources).

## 7. L'étiqueteur

Le jeu d'étiquettes et le principe des règles sont exposés à la [page d'étiquetage](etiquetage-morphosyntaxique.md#3-des-regles). Le détail est dans le programme, section 6, où les règles sont commentées par des exemples. Trois points de méthode méritent d'être dits ici.

L'inventaire des infinitifs est tiré du corpus à chaque exécution. Une forme en *-er*, en *-ir* ou en *-re* y entre si elle se lit au moins deux fois après *se*, après une forme de *pouvoir*, de *devoir*, de *falloir*, de *vouloir*, de *savoir* ou d'un verbe du même emploi, ou après *ne pas* ; ou si le corpus contient à la fois son participe et l'une de ses formes conjuguées. Une courte liste écarte les noms et les adjectifs qui passeraient ce filtre, comme *désir* ou *entier*.

L'évaluation s'est faite en trois temps, que le fichier de l'échantillon distingue. Soixante-dix-huit passages ont servi à mettre les règles au point. Les règles ont alors été arrêtées, et cinquante-deux passages nouveaux ont été tirés et annotés, ce qui fait l'épreuve. Les erreurs de l'épreuve ont conduit à ajouter des règles, que le programme tient à part. Elles se débranchent, et il retrouve alors l'état exact qui a passé l'épreuve et les chiffres qui s'y rapportent. Le fichier de résultats donne les deux séries.

Le tirage des passages est fixé par une graine. Il prend trois passages par ouvrage pour la mise au point et deux pour l'épreuve, longs de 18 à 55 mots, dans le texte courant et hors des citations. L'annotation de référence part de la sortie du programme, relue mot à mot, corrigée là où elle se trompait et complétée là où elle se taisait. Cette manière de faire a un biais connu, qui est de laisser passer une erreur du programme quand elle a l'air juste, et nul second annotateur n'a contrôlé le résultat. Les fichiers sont publiés pour que chacun puisse reprendre cette lecture.

## 8. Les limites

**L'état des transcriptions.** Les textes du site ne sont pas tous au même degré de relecture, et une faute de lecture fabrique une forme qui n'existe pas. Le nombre de formes lues une seule fois dans tout le corpus, en minuscules et en romain, en donne un indice, que la figure rapporte à 10 000 mots.

<figure class="li-fig"><figcaption><strong>Formes lues une seule fois dans tout le corpus</strong> <span>pour 10 000 mots, hors noms propres et italiques</span></figcaption><div class="li-cols" role="img" aria-label="Formes lues une seule fois dans tout le corpus, pour 10 000 mots, hors noms propres et italiques, par ouvrage de 1842 à 1906. Maximum : 76 (Uchronie, 1876)."><span class="li-c li-c--a li-c--p li-c--g" style="--h:44.8%" data-t="1842 · Manuel de philosophie moderne · 34"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:38.8%" data-t="1844 · Manuel de philosophie ancienne · 29"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:49.0%" data-t="1848 · Manuel républicain · 37"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:69.1%" data-t="1851 · Gouvernement direct · 52"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.2%" data-t="1854 · Premier Essai · 3"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:8.8%" data-t="1859 · Deuxième Essai · 7"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:4.3%" data-t="1864 · Troisième Essai · 3"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:24.3%" data-t="1864 · Quatrième Essai · 18"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:25.0%" data-t="1869 · Science de la morale · 19"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:11.8%" data-t="1875 · Premier Essai, 2e éd. · 9"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:8.8%" data-t="1875 · Deuxième Essai, 2e éd. · 7"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:100.0%" data-t="1876 · Uchronie · 76"><i></i><b>76</b></span><span class="li-c li-c--h li-c--p" style="--h:33.6%" data-t="1878 · Psychologie de Hume (trad.) · 25"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:42.4%" data-t="1885 · Esquisse d&#x27;une classification · 32"><i></i></span><span class="li-c li-c--h li-c--p" style="--h:29.2%" data-t="1889 · Principes de Berkeley (trad.) · 22"><i></i></span><span class="li-c li-c--r li-c--p" style="--h:17.3%" data-t="1892 · Troisième Essai, 2e éd. · 13"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:64.3%" data-t="1893 · Victor Hugo, le poète · 49"><i></i><b>49</b></span><span class="li-c li-c--r li-c--p" style="--h:60.6%" data-t="1896 · Introduction à la philosophie analytique · 46"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:61.8%" data-t="1896 · Philosophie analytique de l&#x27;histoire · 47"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:21.0%" data-t="1899 · La Nouvelle Monadologie · 16"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:49.9%" data-t="1900 · Victor Hugo, le philosophe · 38"><i></i><b>38</b></span><span class="li-c li-c--a li-c--p" style="--h:16.6%" data-t="1901 · Les Dilemmes · 13"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:22.6%" data-t="1901 · Histoire et solution · 17"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:28.3%" data-t="1903 · Le Personnalisme · 21"><i></i></span><span class="li-c li-c--a li-c--p" style="--h:74.6%" data-t="1904 · Les Derniers Entretiens · 56"><i></i><b>56</b></span><span class="li-c li-c--a li-c--p li-c--d" style="--h:56.2%" data-t="1906 · Critique de la doctrine de Kant · 42"><i></i></span></div><div class="li-ans" aria-hidden="true"><span><span>1842</span></span><span><span>1844</span></span><span><span>1848</span></span><span><span>1851</span></span><span><span>1854</span></span><span><span>1859</span></span><span><span>1864</span></span><span><span>1864</span></span><span><span>1869</span></span><span><span>1875</span></span><span><span>1875</span></span><span><span>1876</span></span><span><span>1878</span></span><span><span>1885</span></span><span><span>1889</span></span><span><span>1892</span></span><span><span>1893</span></span><span><span>1896</span></span><span><span>1896</span></span><span><span>1899</span></span><span><span>1900</span></span><span><span>1901</span></span><span><span>1901</span></span><span><span>1903</span></span><span><span>1904</span></span><span><span>1906</span></span></div></figure>
<p class="li-legende"><span><i></i> ouvrages de Renouvier</span><span><i class="li-l2"></i> rééditions, traductions, ouvrage collectif</span></p>
<details class="li-valeurs li-chiffres"><summary>Lire les valeurs</summary><table><thead><tr><th>Ouvrage</th><th>Formes uniques pour 10 000 mots</th></tr></thead><tbody><tr><td>1842 · Manuel de philosophie moderne</td><td>33,8</td></tr><tr><td>1844 · Manuel de philosophie ancienne</td><td>29,3</td></tr><tr><td>1848 · Manuel républicain</td><td>37,0</td></tr><tr><td>1851 · Gouvernement direct</td><td>52,1</td></tr><tr><td>1854 · Premier Essai</td><td>3,2</td></tr><tr><td>1859 · Deuxième Essai</td><td>6,7</td></tr><tr><td>1864 · Troisième Essai</td><td>3,3</td></tr><tr><td>1864 · Quatrième Essai</td><td>18,4</td></tr><tr><td>1869 · Science de la morale</td><td>18,9</td></tr><tr><td>1875 · Premier Essai, 2e éd.</td><td>8,9</td></tr><tr><td>1875 · Deuxième Essai, 2e éd.</td><td>6,7</td></tr><tr><td>1876 · Uchronie</td><td>75,5</td></tr><tr><td>1878 · Psychologie de Hume (trad.)</td><td>25,4</td></tr><tr><td>1885 · Esquisse d'une classification</td><td>32,0</td></tr><tr><td>1889 · Principes de Berkeley (trad.)</td><td>22,1</td></tr><tr><td>1892 · Troisième Essai, 2e éd.</td><td>13,1</td></tr><tr><td>1893 · Victor Hugo, le poète</td><td>48,6</td></tr><tr><td>1896 · Introduction à la philosophie analytique</td><td>45,8</td></tr><tr><td>1896 · Philosophie analytique de l'histoire</td><td>46,7</td></tr><tr><td>1899 · La Nouvelle Monadologie</td><td>15,8</td></tr><tr><td>1900 · Victor Hugo, le philosophe</td><td>37,7</td></tr><tr><td>1901 · Les Dilemmes</td><td>12,5</td></tr><tr><td>1901 · Histoire et solution</td><td>17,1</td></tr><tr><td>1903 · Le Personnalisme</td><td>21,4</td></tr><tr><td>1904 · Les Derniers Entretiens</td><td>56,4</td></tr><tr><td>1906 · Critique de la doctrine de Kant</td><td>42,4</td></tr></tbody></table></details>

Les trois premiers *Essais*, dans leur édition de 1854 à 1864, en ont de 3 à 7. D'autres ouvrages en ont dix fois plus. Une part de cet écart est du vocabulaire rare, celui de l'histoire des religions ou de la poétique, et une autre des fautes. Deux conséquences en découlent. La richesse du vocabulaire n'est pas comparée d'un ouvrage à l'autre. Et aucune conclusion n'est tirée d'un mot lu une ou deux fois, parce qu'une faute joue dans les deux sens. Elle peut créer une occurrence. Elle peut aussi en cacher une, et la note du *Troisième Essai* de 1892 où se lit le mot *néocriticisme* échappe ainsi au compte, parce que la transcription en a versé la fin dans une citation. Les fréquences des mots courants et des mots grammaticaux, qui se comptent par milliers, supportent ces fautes.

**Les livres seuls.** Les articles de Renouvier dans les revues ne sont pas dépouillés. Une date de première apparition vaut pour les livres.

**La forme et le mot.** Faute de ramener les formes à leur entrée de dictionnaire, le programme compte à part le singulier et le pluriel, et il ne sépare pas les homographes que l'étiqueteur ne sait pas distinguer.

**Les citations.** Leur repérage dépend des guillemets. Un ouvrage où Renouvier cite sans guillemets prête à l'auteur des mots qui ne sont pas de lui.

**L'étiqueteur.** Il étiquette deux mots sur trois. Il ne dit rien des noms, des adjectifs ni de la plupart des verbes au présent, et sa précision à l'épreuve est de 99,3 %.

**Le genre.** Un traité, une histoire et un dialogue n'ont pas la même grammaire. Les comparaisons de dates ne valent qu'entre ouvrages du même genre, ou à l'intérieur d'un même ouvrage.

## 9. Le fichier des résultats

`resultats.json` est rangé dans l'ordre du programme. Ses entrées principales sont les suivantes.

- `corpus` donne les ouvrages, leurs dimensions et le décompte de ce qui est écarté ;
- `lexique`, `trajectoires`, `attestations`, `specificites`, `cooccurrents` et `concordances` portent les mesures de la page de lexicométrie ;
- `collation` et `ajouts` décrivent le texte repris et le texte ajouté de chaque réédition, les plus longs passages de l'un et de l'autre avec leur lieu, et le vocabulaire propre aux ajouts ;
- `etiquetage`, `evaluation` et `controle` donnent la couverture, le compte de chaque étiquette, les résultats sur les deux échantillons avec la liste de chaque erreur, et le contrôle par étiquette ;
- `grammaire`, `couches` et `datation` rangent les personnes, la négation, les temps et les mots de liaison par ouvrage et par couche des rééditions, puis les distances et la carte ;
- `temoins` reprend les valeurs-témoins données plus haut.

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


