#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dépouillement lexical et grammatical des livres de Charles Renouvier.

Programme de la rubrique « Linguistique informatique » du site renouvier-papers.fr. Il lit les transcriptions
du site (dossier docs/oeuvres), prépare le texte, compte, étiquette, compare, et écrit les deux fichiers d'où
sortent tous les chiffres des trois pages :

    resultats.json      les tableaux et les mesures
    frequences.json     les occurrences de chaque forme dans chaque ouvrage (outil « Suivre un mot »)

Python 3.8 ou plus récent suffit : aucune bibliothèque à installer.

    python3 depouillement.py                  tout calculer (une minute environ) et écrire dans le dossier ./sortie
    python3 depouillement.py --temoins        comparer le calcul aux résultats publiés à côté du programme
    python3 depouillement.py --mot infini     la trajectoire d'un mot et quelques contextes (infini* : toutes les formes qui commencent ainsi)
    python3 depouillement.py --phrase "…"     étiqueter une phrase
    options : --docs CHEMIN (le dossier docs du site), --sortie DOSSIER

Le programme est rangé dans l'ordre des pages :
     1. le corpus                         6. l'étiqueteur
     2. la lecture d'un fichier           7. l'évaluation de l'étiqueteur
     3. les phrases et les mots           8. la grammaire
     4. les mesures lexicales             9. la datation
     5. la collation des éditions        10. les sorties
"""
import json, os, random, re, sys, time, unicodedata
from array import array
from bisect import bisect_right
from collections import Counter
from hashlib import sha256
from math import exp, lgamma, log, sqrt

VERSION = '2026-11-29'

# =====================================================================================================
# 1. LE CORPUS
#    Un ouvrage par ligne : identifiant, titre, année, statut, fichiers (sous docs/).
#    Statut : A = ouvrage de Renouvier ; R = réédition remaniée d'un ouvrage déjà compté ;
#             H = à part (ouvrage collectif, traductions).
# =====================================================================================================
OUVRAGES = [
 ('mpm', 'Manuel de philosophie moderne', 1842, 'A', ['oeuvres/manuels/philosophie-moderne.md']),
 ('mpa', 'Manuel de philosophie ancienne', 1844, 'A', ['oeuvres/manuels/philosophie-ancienne/tome-1.md', 'oeuvres/manuels/philosophie-ancienne/tome-2.md']),
 ('mr',  'Manuel républicain de l\'homme et du citoyen', 1848, 'A', ['oeuvres/manuels/republicain.md']),
 ('gd',  'Gouvernement direct', 1851, 'H', ['oeuvres/manuels/gouvernement-direct.md']),
 ('e1a', 'Premier Essai, 1re édition', 1854, 'A', ['oeuvres/essais-1re-edition/premier.md']),
 ('e2a', 'Deuxième Essai, 1re édition', 1859, 'A', ['oeuvres/essais-1re-edition/deuxieme.md']),
 ('e3a', 'Troisième Essai, 1re édition', 1864, 'A', ['oeuvres/essais-1re-edition/troisieme.md']),
 ('e4a', 'Quatrième Essai', 1864, 'A', ['oeuvres/essais/quatrieme.md']),
 ('sm',  'Science de la morale', 1869, 'A', ['oeuvres/autres/science-morale/tome-1.md', 'oeuvres/autres/science-morale/tome-2.md']),
 ('e1b', 'Premier Essai, 2e édition', 1875, 'R', ['oeuvres/essais/premier/tome-1.md', 'oeuvres/essais/premier/tome-2.md', 'oeuvres/essais/premier/tome-3.md']),
 ('e2b', 'Deuxième Essai, 2e édition', 1875, 'R', ['oeuvres/essais/deuxieme/tome-1.md', 'oeuvres/essais/deuxieme/tome-2.md', 'oeuvres/essais/deuxieme/tome-3.md']),
 ('uch', 'Uchronie', 1876, 'A', ['oeuvres/autres/uchronie.md']),
 ('hum', 'Hume, Traité de la nature humaine (traduction)', 1878, 'H', ['oeuvres/traductions/psychologie-hume.md']),
 ('esq', 'Esquisse d\'une classification systématique', 1885, 'A', ['oeuvres/autres/esquisse/tome-1.md', 'oeuvres/autres/esquisse/tome-2.md']),
 ('ber', 'Berkeley, Principes de la connaissance humaine (traduction)', 1889, 'H', ['oeuvres/traductions/principes-berkeley.md']),
 ('e3b', 'Troisième Essai, 2e édition', 1892, 'R', ['oeuvres/essais/troisieme/tome-1.md', 'oeuvres/essais/troisieme/tome-2.md']),
 ('vhp', 'Victor Hugo, le poète', 1893, 'A', ['oeuvres/autres/victor-hugo-poete.md']),
 ('e4b', 'Introduction à la philosophie analytique de l\'histoire', 1896, 'R', ['oeuvres/philosophie-analytique/introduction.md']),
 ('pah', 'Philosophie analytique de l\'histoire', 1896, 'A', ['oeuvres/philosophie-analytique/tome-%d.md' % k for k in (1, 2, 3, 4)]),
 ('nm',  'La Nouvelle Monadologie', 1899, 'A', ['oeuvres/autres/nouvelle-monadologie.md']),
 ('vhf', 'Victor Hugo, le philosophe', 1900, 'A', ['oeuvres/autres/victor-hugo.md']),
 ('dil', 'Les Dilemmes de la métaphysique pure', 1901, 'A', ['oeuvres/autres/dilemmes.md']),
 ('hs',  'Histoire et solution des problèmes métaphysiques', 1901, 'A', ['oeuvres/autres/histoire-solution.md']),
 ('per', 'Le Personnalisme', 1903, 'A', ['oeuvres/autres/personnalisme.md']),
 ('de',  'Les Derniers Entretiens', 1904, 'A', ['oeuvres/autres/derniers-entretiens.md']),
 ('cdk', 'Critique de la doctrine de Kant', 1906, 'A', ['oeuvres/autres/critique-kant.md']),
]
ORDRE = [o[0] for o in OUVRAGES]
INFO = {o[0]: o for o in OUVRAGES}
PROPRES = [o[0] for o in OUVRAGES if o[3] == 'A']         # les ouvrages qui forment la population de référence
# rééditions : l'ouvrage remanié, puis ceux dont il reprend du texte (le premier est sa première édition)
REEDITIONS = {'e1b': ['e1a', 'e2a'], 'e2b': ['e2a', 'e3a'], 'e3b': ['e3a', 'e2b', 'e2a'], 'e4b': ['e4a']}

# =====================================================================================================
# 2. LA LECTURE D'UN FICHIER : des blocs de texte, et le décompte de ce qui est écarté
# =====================================================================================================
# sections d'appareil : tables, index, errata (le titre décide ; la section court jusqu'au titre suivant de même rang)
APPAREIL = re.compile(r"(?i)^(table\b|tables\b|index\b|errata\b|erratum\b)")
# sections qui ne sont pas de Renouvier, nommées une à une : (fin du chemin du fichier, titre exact)
AUTRE_MAIN = {('autres/critique-kant.md', 'Avant-propos')}          # avant-propos de Louis Prat
SANS_NOTES = {'oeuvres/autres/derniers-entretiens.md'}              # les notes y sont de l'éditeur
TITRE = re.compile(r'^(#{1,6}) +(.*?)\s*$')
NOTE_DEF = re.compile(r'^\[\^([^\]]+)\]:\s?(.*)$')
NOTE_PAGE = re.compile(r'^p?(\d+|[IVXLCDMivxlcdm]+)[-_.]')          # [^p102-1] : la note de la page 102
MARQUE = r'\[p\.\s*([^\]]{1,14})\]'                                 # [p. 71] : début de la page 71
LETTRE = 'A-Za-zÀ-ÖØ-öø-ÿŒœÆæ'
MIN = 'a-zà-öø-ÿœæ'

ATTRIBUTS = re.compile(r'\s*\{:[^{}\n]*\}\s*$')
def lire_fichier(chemin, compte):
    """Renvoie les blocs (genre, texte, page) du fichier ; genre : 'T' texte courant, 'N' note, '#' titre.
    La page n'est donnée que pour une note dont l'identifiant la porte. `compte` reçoit ce qui est écarté."""
    brut = open(chemin, encoding='utf-8').read()
    brut = re.sub(r'\A---\n.*?\n---\n', '', brut, flags=re.S)          # en-tête technique
    sans_notes = any(chemin.replace(os.sep, '/').endswith(s) for s in SANS_NOTES)
    blocs, courant, genre, page_note = [], [], 'T', ''
    appareil = None                # rang du titre d'appareil en cours, ou None
    en_note = False
    def clore():
        nonlocal courant
        if courant:
            if any(re.search(r'<br\s*/?>\s*$', l) for l in courant):
                compte['lignes de vers ou brisées'] += len(courant)
            elif genre == 'N' and sans_notes:
                compte['notes de l\'éditeur'] += 1
            else:
                blocs.append((genre, ' \n'.join(courant), page_note if genre == 'N' else ''))
            courant = []
    for l in brut.split('\n'):
        l = ATTRIBUTS.sub('', l)                                     # « {: #ancre } » : une ancre posée sur un alinéa, pas du texte
        m = TITRE.match(l)
        if m:
            clore(); en_note = False; genre = 'T'
            rang = len(m.group(1)); titre = re.sub(r'[*_]', '', m.group(2)).strip()
            if appareil is not None and rang <= appareil: appareil = None
            if appareil is None and (APPAREIL.match(titre) or any(chemin.replace(os.sep, '/').endswith(f) and titre == t for f, t in AUTRE_MAIN)):
                appareil = rang
            compte['titres'] += 1
            blocs.append(('#', '', ''))                               # frontière : un titre coupe les citations
            continue
        d = NOTE_DEF.match(l)
        if d:                                                        # une note : gardée où qu'elle soit placée
            clore(); en_note = True; genre = 'N'
            p = NOTE_PAGE.match(d.group(1)); page_note = p.group(1) if p else ''
            courant.append(d.group(2)); compte['notes'] += 1
            continue
        if en_note:
            if l.startswith(('    ', '\t')): courant.append(l.strip()); continue
            if not l.strip(): continue                                # ligne vide dans une note à plusieurs alinéas
            clore(); en_note = False; genre = 'T'
        if not l.strip(): clore(); continue
        if appareil is not None: compte['lignes d\'appareil'] += 1; continue
        if l.startswith('>'): compte['lignes de notice ou d\'épigraphe'] += 1; continue
        if l.lstrip().startswith('|'): compte['lignes de tableau'] += 1; continue
        if re.match(r'^\s*([-*_]\s*){3,}$', l): continue                # filet
        courant.append(l.strip())
    clore()
    return blocs

SUITE_DU_MOT = r"[%s](?:[%s'\-]*[%s'])?" % (MIN, LETTRE, LETTRE)     # la fin d'un mot coupé par un changement de page
FORMULE = re.compile(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', re.S)
def nettoie(t, compte):
    """Retire d'un bloc ce qui n'est pas du texte, recolle les mots coupés, garde les débuts de page (¶71¶)."""
    n = len(FORMULE.findall(t))
    if n: compte['formules'] += n; t = FORMULE.sub(' ¤ ', t)
    t = t.replace(' ', ' ').replace(' ', ' ').replace('’', "'").replace('›', '»').replace('‹', '«')
    t, k = re.subn('­\\s*', '', t); compte['césures e'] += k                  # trait d'union conditionnel
    #   a) trait d'union + marqueur de page :  « probable- [p. 71] ment »
    t, k = re.subn(r'([%s])-\s*%s\s*(%s)' % (LETTRE, MARQUE, SUITE_DU_MOT), r'\1\3 ¶\2¶ ', t); compte['césures a'] += k
    #   b) trait d'union en fin de ligne :      « déduc-\ntions »
    t, k = re.subn(r'([%s])-\s*\n\s*([%s])' % (LETTRE, MIN), r'\1\2', t); compte['césures b'] += k
    #   c) marqueur de page dans le mot :       « mouve[p. 218]ment »
    t, k = re.subn(r'([%s])%s(%s)' % (MIN, MARQUE, SUITE_DU_MOT), r'\1\3 ¶\2¶ ', t); compte['césures c'] += k
    #   d) guillemet de suite dans le mot :     « plu- » sieurs »
    t, k = re.subn(r'([%s])-\s*[«»]\s*([%s])' % (MIN, MIN), r'\1\2', t); compte['césures d'] += k
    t, k = re.subn(MARQUE, r' ¶\1¶ ', t); compte['marqueurs de page'] += k
    t, k = re.subn(r'\[\^[^\]]+\]', ' ', t); compte['appels de note'] += k
    t = re.sub(r'<sup>([^<]{1,4})</sup>', r'\1', t)                    # XVII<sup>e</sup> -> XVIIe ; M<sup>me</sup> -> Mme
    t = re.sub(r'<[^>]+>', ' ', t)
    return t

# =====================================================================================================
# 3. LES PHRASES ET LES MOTS
# =====================================================================================================
ABREV = set("""MM Mme Mmes Mlle Mgr Dr St Ste etc chap ch liv art sect vol tom fig pp sq sqq suiv cf Cf ibid Ibid id Id
 op cit loc trad éd édit Voy voy vs av apr ap not col fol ms part prop déf coroll schol ax lett hist phil philos
 Phil Hist Cie no nos Ch Th Ph Fr Aug Ed Jos Ant Fél""".split())
ENCLITIQUES = r"(?:je|tu|il|elle|on|nous|vous|ils|elles|ce|en|y|moi|toi|le|la|les|lui|leur)"
ROMAIN = re.compile(r'^(?=[IVXLCDM])M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$')
# un « jeton » : début de page, mot (avec ses traits d'union et son apostrophe), mot grec, signe, nombre
JETON = re.compile(r"¶[^¶]*¶|[Cc]'est-à-dire|[Aa]ujourd'hui|[Qq]uelqu'une?|[%s]+(?:-[%s]+)*'?|[Ͱ-Ͽἀ-῿]+|[.!?…]+|[;:]|[«»]|[,()\[\]]|—|¤|¦|\d+(?:[.,]\d+)*(?:ers?|res?|e|me|ème|o|os|°)?(?![%s])" % (LETTRE, LETTRE, LETTRE))
FRANCAIS_1 = set("a à y ô".split())          # mots français d'une lettre
MIN_CITATION = 6          # un passage entre guillemets compte pour une citation à partir de six mots
SUITE = 16                # deux guillemets fermants à moins de seize mots l'un de l'autre : le premier est une marque de suite

def prepare(t):
    t = re.sub(r"\b([Tt]rès)-(?=[%s])" % MIN, r'\1 ', t)                           # très-grand -> très grand
    t = re.sub(r"\b([Aa])-t-(%s)\b" % ENCLITIQUES, r'\1¦ \2', t)                   # a-t-on : « a » verbe, marqué
    t = re.sub(r"([%s])-t-(%s)\b" % (MIN, ENCLITIQUES), r'\1 \2', t)               # dira-t-on -> dira on
    t = re.sub(r"([%s])-(%s)\b(?![-'])" % (MIN, ENCLITIQUES), r'\1 \2', t)         # est-il -> est il
    return t

def est_romain(j):
    """Chiffre romain en capitales : deux lettres au moins (XVII), ou suivi d'une marque d'ordinal (XVIIe, Ier, Ve).
    Une seule lettre suivie de « e » n'est un ordinal que pour I, V et X : « Le », « De », « Ce » sont des mots."""
    if j == 'MM': return False
    if len(j) >= 2 and ROMAIN.match(j): return True
    if '-' in j and j.isupper() and all(ROMAIN.match(p) for p in j.split('-')): return True       # XIII-XV
    for suf in ('e', 'er', 're', 'me', 'ème'):
        if j.endswith(suf) and len(j) > len(suf):
            r = j[:-len(suf)]
            if r.isupper() and ROMAIN.match(r) and (len(r) >= 2 or r == 'I' or (r in 'VX' and suf in ('e', 'me', 'ème'))): return True
    return False

# marques d'un mot (un octet) : 1 = dans une note ; 2 = dans une citation ; 4 = en italique ; 8 = majuscule initiale ;
#                               16 = début de phrase ; 32 = précédé d'un signe de ponctuation
NOTE, CITE, ITAL, MAJ, DEBUT, SIGNE = 1, 2, 4, 8, 16, 32

class Texte:
    """Un ouvrage préparé : formes (en minuscules), marques parallèles, bornes des phrases, débuts de page."""
    def __init__(self, ident):
        self.ident = ident; self.formes = []; self.marques = bytearray(); self.phrases = []
        self.ponct = Counter(); self.compte = Counter()
        self.debuts = []           # rang du premier mot de chaque fichier
        self.pages = []            # (rang du premier mot, numéro de la page)
        self.notes = []            # (début, fin, page) des notes dont l'identifiant donne la page
        self.questions = []        # rang du mot qui précède chaque point d'interrogation
        self.douteux = []          # guillemets que l'analyse n'a pas su apparier (pour relecture)

def decoupe(texte, blocs):
    """Découpe les blocs d'un fichier en phrases et en mots, en suivant les guillemets."""
    F, M, compte = texte.formes, texte.marques, texte.compte
    texte.debuts.append(len(F))
    dedans = False                # dans une citation, d'un alinéa à l'autre
    for genre, t, page_note in blocs:
        if genre == '#': dedans = False; continue
        note = NOTE if genre == 'N' else 0
        t = prepare(nettoie(t, compte))
        # italiques : les passages entre astérisques
        segs, ital = [], False
        for mc in re.split(r'(\*+)', t):
            if mc.startswith('*'):
                if len(mc) % 2 == 1: ital = not ital
            elif mc: segs.append((mc, ital))
        debut_bloc = len(F)
        guil = []                      # (rang du mot, signe) des guillemets du bloc
        debut_phrase = len(F); fin_possible = True; precedent = ''; signe = False
        tete = True                    # avant le premier mot du bloc
        marque_de_tete = None
        for seg, it in segs:
            for m in JETON.finditer(seg):
                j = m.group(0); c = j[0]
                if c == '¶':
                    texte.pages.append((len(F), j[1:-1].strip())); continue
                if c in '«»':
                    if tete and marque_de_tete is None: marque_de_tete = c
                    else: guil.append((len(F), c))
                    precedent = c; signe = True; continue
                if c in ',()[]': signe = True; continue
                if c in '.!?…':
                    texte.ponct[c] += 1; signe = True
                    if c == '?': texte.questions.append(len(F) - 1)
                    if not (c == '.' and len(j) == 1 and (precedent in ABREV or len(precedent) == 1 and precedent.isalpha())): fin_possible = True
                    precedent = c; continue
                if c in ';:—': texte.ponct[c] += 1; precedent = c; signe = True; continue
                if c == '¦': continue
                if c == '¤' or c.isdigit():
                    compte['nombres et formules'] += 1; precedent = j; tete = False; continue
                if 'Ͱ' <= c <= '῿':
                    compte['mots grecs'] += 1; precedent = j; tete = False; continue
                nu = j.rstrip("'")
                if est_romain(nu):
                    compte['chiffres romains'] += 1; precedent = nu; tete = False; continue
                bas = j.lower()
                if len(bas) == 1 and bas not in FRANCAIS_1 or j == 'A':
                    # lettre isolée : un symbole, sauf « A » en tête de phrase (la préposition, imprimée sans accent)
                    verbe = seg[m.end():m.end() + 1] == '¦'
                    if j == 'A' and not it and (verbe or fin_possible or precedent in ('', ':', ';', '—', '«')):
                        bas = 'a' if verbe else 'à'
                    else:
                        compte['lettres isolées'] += 1; precedent = j; tete = False; continue
                debut = False
                if fin_possible and (j[0].isupper() or precedent == ''):
                    if len(F) > debut_phrase: texte.phrases.append((debut_phrase, len(F)))
                    debut_phrase = len(F); debut = True
                fin_possible = False; tete = False; precedent = nu
                F.append(sys.intern(bas))
                M.append(note | (ITAL if it else 0) | (MAJ if j[0].isupper() else 0) | (DEBUT if debut else 0) | (SIGNE if signe else 0)); signe = False
        if len(F) > debut_phrase: texte.phrases.append((debut_phrase, len(F)))
        fin_bloc = len(F)
        if note and page_note: texte.notes.append((debut_bloc, fin_bloc, page_note))
        # ---- citations : deux états (dedans, dehors) ; les marques de suite se reconnaissent à leur répétition
        etat = False if note else dedans
        venue = etat
        if marque_de_tete == '»': etat = True                               # alinéa de suite
        elif marque_de_tete == '«': etat = True                             # ouverture, ou suite à la manière moderne
        elif etat and fin_bloc > debut_bloc and not M[debut_bloc] & MAJ:
            compte['alinéas de citation coupés'] += 1                         # l'alinéa reprend en minuscule : la citation continue
        elif etat: etat = False; venue = False; compte['citations non refermées'] += 1
        depuis = debut_bloc; long_acquis = venue or marque_de_tete == '»'   # une citation venue de l'alinéa précédent est longue
        def marquer(a, b, acquis):
            if b - a >= MIN_CITATION or acquis:
                for k in range(a, b): M[k] |= CITE
        for i, (pos, c) in enumerate(guil):
            if c == '«':
                if not etat: etat = True; depuis = pos; long_acquis = False
            else:
                suivant = guil[i + 1] if i + 1 < len(guil) else None
                suite = suivant is not None and suivant[1] == '»' and suivant[0] - pos <= SUITE
                if etat:
                    if suite: compte['guillemets de suite'] += 1; continue
                    marquer(depuis, pos, long_acquis); etat = False
                elif suite:                      # deux fermants rapprochés hors citation : l'ouverture a manqué
                    etat = True; depuis = debut_bloc; long_acquis = True; compte['guillemets de suite'] += 1
                    texte.douteux.append(pos)
                else:
                    compte['guillemets fermants isolés'] += 1
                    texte.douteux.append(pos)
        if etat: marquer(depuis, fin_bloc, True)
        if not note: dedans = etat

ACCENTS = {'a': 'àâ', 'e': 'éèê', 'i': 'î', 'o': 'ô', 'u': 'û', 'c': 'ç'}
def capitales(T):
    """Capitales imprimées sans accent (« Etat », « Eglise », « Ame ») : la forme est ramenée à sa variante accentuée
    quand elle ne se rencontre presque jamais en minuscules (dix fois moins) et que la variante est attestée."""
    maj, mino = Counter(), Counter()
    for t in T.values():
        for f, m in zip(t.formes, t.marques):
            if m & MAJ: maj[f] += 1
            else: mino[f] += 1
    table = {}
    for f, n in maj.items():
        if len(f) > 2 and f[0] in ACCENTS and mino[f] * 10 <= n:
            v = [(maj[a + f[1:]] + mino[a + f[1:]], a + f[1:]) for a in ACCENTS[f[0]]]
            nb, g = max(v)
            if nb > 0: table[f] = sys.intern(g)
    k = 0
    for t in T.values():
        F, M = t.formes, t.marques
        for i, f in enumerate(F):
            if M[i] & MAJ and f in table: F[i] = table[f]; k += 1
    return len(table), k

def charge(docs, ouvrages=OUVRAGES):
    """Lit et prépare tous les ouvrages. Renvoie (textes, empreinte des fichiers lus, capitales rétablies)."""
    T = {}; h = sha256()
    for ident, titre, an, statut, fichiers in ouvrages:
        tx = Texte(ident)
        for f in fichiers:
            chemin = os.path.join(docs, *f.split('/'))
            h.update(f.encode('utf-8')); h.update(open(chemin, 'rb').read())
            decoupe(tx, lire_fichier(chemin, tx.compte))
        T[ident] = tx
    cap = capitales(T)
    for tx in T.values():
        tx.marques = bytes(tx.marques)
        tx.pages_rang = [p[0] for p in tx.pages]; tx.notes_rang = [n[0] for n in tx.notes]
    return T, h.hexdigest()[:16], cap

ROMAINS = ['I', 'II', 'III', 'IV', 'V', 'VI']
def lieu(tx, k):
    """Où se lit le mot de rang k : « t. II, p. 45 » (le tome n'est donné que pour un ouvrage en plusieurs fichiers)."""
    f = bisect_right(tx.debuts, k) - 1
    page = ''
    i = bisect_right(tx.notes_rang, k) - 1
    if i >= 0 and k < tx.notes[i][1]: page = tx.notes[i][2]
    else:
        j = bisect_right(tx.pages_rang, k) - 1
        if j >= 0 and tx.pages[j][0] >= tx.debuts[f]: page = tx.pages[j][1]
    s = ('t. %s, ' % ROMAINS[f] if len(tx.debuts) > 1 else '') + ('p. %s' % page if page else 'p. ?')
    return s

# =====================================================================================================
# 4. LES MESURES LEXICALES
# =====================================================================================================
def voix(tx):
    """Les mots de la « voix de l'auteur » : tout le texte, notes comprises, moins les citations."""
    return [f for f, m in zip(tx.formes, tx.marques) if not m & CITE]

def pour10k(k, n):
    """Fréquence relative : occurrences pour 10 000 mots."""
    return round(1e4 * k / n, 2) if n else 0.0

LN10 = log(10.0)
def _lcomb(n, k): return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
def _lpmf(k, N, K, n): return _lcomb(K, k) + _lcomb(N - K, n - k) - _lcomb(N, n)
def specificite(k, N, K, n):
    """Indice de spécificité d'une forme (modèle de Pierre Lafon, loi hypergéométrique).
    La forme a K occurrences dans un tout de N mots ; on en observe k dans une partie de n mots. Si les mots de la
    partie étaient tirés au hasard dans le tout, on en attendrait n·K/N. L'indice est positif quand la forme est en
    excès (c'est −log10 de la probabilité d'en tirer k ou davantage), négatif quand elle est en déficit (log10 de la
    probabilité d'en tirer k ou moins). Un indice de 3 : une chance sur mille."""
    haut, bas = min(K, n), max(0, n - (N - K))
    if k * N >= n * K:
        if k <= bas: return 0.0
        s = t = 1.0; j = k
        while j < haut:
            t *= (K - j) * (n - j) / ((j + 1.0) * (N - K - n + j + 1.0)); s += t; j += 1
            if t < s * 1e-17: break
        return max(0.0, -(_lpmf(k, N, K, n) + log(s)) / LN10)
    if k >= haut: return 0.0
    s = t = 1.0; j = k
    while j > bas:
        t *= j * (N - K - n + j) / ((K - j + 1.0) * (n - j + 1.0)); s += t; j -= 1
        if t < s * 1e-17: break
    return min(0.0, (_lpmf(k, N, K, n) + log(s)) / LN10)

# abréviations de renvoi, qui ne sont pas du vocabulaire (écartées des listes de spécificités)
RENVOIS = set("""id ibid loc cit cf op liv chap ch art sect vol trad éd édit pag voy etc suiv sq sqq not tom fig pp part prop
 lib cap ap adv lett hist phil ibidem idem vid sup infra supra seq""".split())

# les mots suivis d'ouvrage en ouvrage (page « Lexicométrie ») : un nom, les formes comptées ensemble
SUIVIS = {
 'objectif, subjectif': ['objectif', 'objectifs', 'objective', 'objectives', 'objectivement', 'subjectif', 'subjectifs', 'subjective', 'subjectives', 'subjectivement'],
 'représentatif': ['représentatif', 'représentatifs', 'représentative', 'représentatives'],
 'infini': ['infini', 'infinie', 'infinis', 'infinies'],
 'infinitisme': ['infinitisme', 'infinitiste', 'infinitistes'],
 'dieu': ['dieu'],
 'création': ['création', 'créations'],
 'créateur': ['créateur', 'créatrice', 'créateurs', 'créatrices'],
 'chute': ['chute'],
 'monade': ['monade', 'monades'],
 'phénomène': ['phénomène', 'phénomènes'],
 'représentation': ['représentation', 'représentations'],
 'loi': ['loi', 'lois'],
 'liberté': ['liberté', 'libertés'],
 'nécessité': ['nécessité'],
 'déterminisme': ['déterminisme', 'déterministe', 'déterministes'],
 'certitude': ['certitude'],
 'croyance': ['croyance', 'croyances'],
 'conscience': ['conscience', 'consciences'],
 'personnalité': ['personnalité', 'personnalités'],
 'personnalisme': ['personnalisme', 'personnaliste', 'personnalistes'],
 'criticisme': ['criticisme', 'criticiste', 'criticistes'],
 'néocriticisme': ['néocriticisme', 'néo-criticisme', 'néocriticiste', 'néo-criticiste', 'néocriticistes', 'néo-criticistes'],
 'évolution': ['évolution', 'évolutions'],
 'évolutionnisme': ['évolutionisme', 'évolutionnisme', 'évolutioniste', 'évolutionniste', 'évolutionistes', 'évolutionnistes'],
 'substance': ['substance', 'substances'],
 'relativité': ['relativité'],
 'contradiction': ['contradiction', 'contradictions'],
 'nombre': ['nombre', 'nombres'],
 'justice': ['justice'],
 'devoir (nom pluriel)': ['devoirs'],
 'droit': ['droit', 'droits'],
 'solidarité': ['solidarité'],
 'progrès': ['progrès'],
 'kant': ['kant'],
 'leibniz': ['leibniz', 'leibnitz'],
 'descartes': ['descartes'],
 'spencer': ['spencer'],
 'hume': ['hume'],
}

def lexique(S):
    """Formes, occurrences, hapax et courbe de Zipf, sur la voix de l'auteur dans la population de référence."""
    tot = Counter()
    for i in PROPRES: tot.update(S.V[i])
    N = sum(tot.values()); rangs = tot.most_common()
    cumul, seuils, c = [], [50, 75, 90], 0
    for r, (f, n) in enumerate(rangs, 1):
        c += n
        while seuils and c * 100 >= seuils[0] * N: cumul.append([seuils.pop(0), r])
    points, r = [], 1
    while r <= len(rangs):                       # une vingtaine de rangs par décade, pour tracer la courbe
        points.append([r, rangs[r - 1][1]]); r = max(r + 1, int(round(r * 1.12)))
    pleines = [[f, n] for f, n in rangs if f not in S.grammaticaux][:60]
    return {'occurrences': N, 'formes': len(rangs), 'hapax': sum(1 for f, n in rangs if n == 1),
            'formes_2_a_9': sum(1 for f, n in rangs if 2 <= n <= 9), 'formes_10_et_plus': sum(1 for f, n in rangs if n >= 10),
            'premieres': [[f, n] for f, n in rangs[:40]], 'pleines': pleines, 'moities': cumul, 'zipf': points,
            'part_grammaticaux': round(100 * sum(n for f, n in rangs if f in S.grammaticaux) / N, 2)}

def trajectoires(S):
    """Pour chaque mot suivi : occurrences et fréquence pour 10 000 mots dans chaque ouvrage (voix de l'auteur)."""
    out = {}
    for nom, formes in SUIVIS.items():
        out[nom] = {'formes': formes, 'ouvrages': {i: [sum(S.V[i][f] for f in formes), pour10k(sum(S.V[i][f] for f in formes), S.NV[i])] for i in ORDRE}}
    return out

def attestations(S, mots):
    """Premier ouvrage (dans l'ordre des dates, traductions et ouvrage collectif à part) où chaque forme se lit dans la
    voix de l'auteur, et total."""
    out = {}
    for w in mots:
        premier = next((i for i in ORDRE if INFO[i][3] != 'H' and S.V[i][w]), None)
        if premier:
            tx = S.T[premier]; k = next(k for k, f in enumerate(tx.formes) if f == w and not tx.marques[k] & CITE)
            out[w] = {'ouvrage': premier, 'annee': INFO[premier][2], 'lieu': lieu(tx, k), 'contexte': ' '.join(tx.formes[max(0, k - 8):k + 9]),
                      'total': sum(S.V[i][w] for i in ORDRE if INFO[i][3] != 'H'), 'ouvrages': {i: S.V[i][w] for i in ORDRE if INFO[i][3] != 'H' and S.V[i][w]}}
    return out

def specificites(S):
    """Vocabulaire propre à chaque ouvrage de la population de référence : excès et déficits les plus marqués."""
    tot = Counter()
    for i in PROPRES: tot.update(S.V[i])
    N = sum(tot.values())
    candidats = [(w, K) for w, K in tot.items() if K >= 10 and w not in RENVOIS and len(w) > 1]
    out = {}
    for i in PROPRES:
        c, n = S.V[i], S.NV[i]
        sp = [(specificite(c[w], N, K, n), w, K) for w, K in candidats]
        def lignes(L): return [[w, c[w], round(n * K / N, 1), round(s, 1)] for s, w, K in L]
        haut = sorted((x for x in sp if x[0] > 0), key=lambda x: (-x[0], x[1]))
        bas = sorted((x for x in sp if x[0] < 0), key=lambda x: (x[0], x[1]))
        out[i] = {'plus': lignes([x for x in haut if x[1] not in S.grammaticaux][:40]),
                  'plus_grammaticaux': lignes([x for x in haut if x[1] in S.grammaticaux][:15]),
                  'moins': lignes([x for x in bas if x[1] not in S.grammaticaux][:20]),
                  'moins_grammaticaux': lignes([x for x in bas if x[1] in S.grammaticaux][:12])}
    return {'population': N, 'ouvrages': out}

def cooccurrents(S, ids, pole, fenetre=5, combien=24):
    """Les formes qui se pressent autour d'un mot : celles que l'on trouve, à cinq mots au plus du pôle, plus souvent
    que leur fréquence dans les mêmes ouvrages ne le ferait attendre (indice de spécificité)."""
    pole = set(pole); pres, tout = Counter(), Counter(); n = N = 0; occ = 0
    for i in ids:
        F = voix(S.T[i]); N += len(F); tout.update(F)
        couvert = bytearray(len(F))
        for k, f in enumerate(F):
            if f in pole:
                occ += 1
                for j in range(max(0, k - fenetre), min(len(F), k + fenetre + 1)): couvert[j] = 1
        for k, v in enumerate(couvert):
            if v and F[k] not in pole: pres[F[k]] += 1; n += 1
    sp = sorted(((specificite(k, N, tout[w], n), w, k) for w, k in pres.items() if k >= 3 and w not in S.grammaticaux and w not in RENVOIS and len(w) > 1), key=lambda x: (-x[0], x[1]))
    return {'occurrences': occ, 'voisinage': n, 'mots': N, 'cooccurrents': [[w, k, tout[w], round(s, 1)] for s, w, k in sp[:combien]]}

def concordance(S, ids, pole, combien=12, large=9, graine='concordance'):
    """Quelques contextes d'un mot, tirés au hasard (tirage reproductible), avec leur lieu."""
    pole = set(pole); occ = []
    for i in ids:
        tx = S.T[i]
        occ += [(i, k) for k, f in enumerate(tx.formes) if f in pole and not tx.marques[k] & CITE]
    rnd = random.Random('%s %s %s' % (graine, ' '.join(ids), ' '.join(sorted(pole))))
    choix = sorted(rnd.sample(occ, min(combien, len(occ))), key=lambda x: (ORDRE.index(x[0]), x[1]))
    out = []
    for i, k in choix:
        F = S.T[i].formes
        out.append([i, lieu(S.T[i], k), ' '.join(F[max(0, k - large):k]), F[k], ' '.join(F[k + 1:k + 1 + large])])
    return {'occurrences': len(occ), 'lignes': out}

# =====================================================================================================
# 5. LA COLLATION DES ÉDITIONS
#    Deux états d'un texte ont en commun de longues suites de mots. Un passage de b est dit « repris » de a
#    quand il est fait de suites de HUIT mots qui se lisent aussi dans a, raccordées par-dessus des écarts de
#    QUATRE mots au plus (une correction, une coquille), et qu'il compte au moins VINGT mots.
# =====================================================================================================
SUITE_COMMUNE, ECART, PASSAGE = 8, 4, 20

_cles = {}
def cle(f):
    """La forme sans accent, sans ligature : la collation ne s'arrête pas à une différence d'orthographe."""
    v = _cles.get(f)
    if v is None:
        v = ''.join(c for c in unicodedata.normalize('NFD', f) if unicodedata.category(c) != 'Mn').replace('œ', 'oe').replace('æ', 'ae').rstrip("'")
        _cles[f] = v
    return v

class Collation:
    def __init__(self, T):
        self.T = T; voc = {}; self.rang = {}; self.empreintes = {}; self.longueur = {}
        n = SUITE_COMMUNE
        for i in ORDRE:
            ids, rang = [], array('l')
            for k, f in enumerate(T[i].formes):
                for p in cle(f).split('-'):                    # « non-seulement » et « non seulement » se valent
                    if p: ids.append(voc.setdefault(p, len(voc))); rang.append(k)
            self.rang[i] = rang; self.longueur[i] = len(ids)
            # l'empreinte d'une suite de huit mots : un entier (le même d'une exécution à l'autre)
            self.empreintes[i] = array('q', (hash(tuple(ids[k:k + n])) for k in range(len(ids) - n + 1)))
        self._ens = (None, None)
    def repris(self, a, b):
        """Masque sur les mots de b : 1 pour chaque mot d'un passage repris de a."""
        if self._ens[0] != a: self._ens = (a, set(self.empreintes[a]))
        E = self._ens[1]; n = SUITE_COMMUNE; un = b'\x01' * n
        m = bytearray(self.longueur[b])
        for k, x in enumerate(self.empreintes[b]):
            if x in E: m[k:k + n] = un
        s = re.sub(b'(?<=\x01)\x00{1,%d}(?=\x01)' % ECART, lambda x: b'\x01' * len(x.group(0)), bytes(m))
        s = re.sub(b'\x01+', lambda x: x.group(0) if len(x.group(0)) >= PASSAGE else b'\x00' * len(x.group(0)), s)
        out = bytearray(len(self.T[b].formes)); rang = self.rang[b]
        for k, v in enumerate(s):
            if v: out[rang[k]] = 1
        return out

def passages(tx, masque, valeur, mini, combien):
    """Les plus longues plages du texte courant (hors notes) où le masque vaut `valeur` : (longueur, début, fin, premiers mots)."""
    M = tx.marques
    s = bytes(1 if (masque[k] == valeur and not M[k] & NOTE) else 0 for k in range(len(M)))
    P = sorted(((x.end() - x.start(), x.start(), x.end()) for x in re.finditer(b'\x01+', s) if x.end() - x.start() >= mini), key=lambda x: (-x[0], x[1]))
    return [[n, lieu(tx, a), lieu(tx, b - 1), ' '.join(tx.formes[a:a + 12])] for n, a, b in P[:combien]]

def collation(S):
    C = S.collation; T = S.T; out = {'paires': [], 'reprises': [], 'reeditions': {}}
    # 1. toutes les paires : ce que chaque ouvrage reprend à un ouvrage antérieur (ou de la même année, placé avant lui)
    for ia, a in enumerate(ORDRE):
        for b in ORDRE[ia + 1:]:
            m = C.repris(a, b); p = 100 * sum(m) / len(m)
            out['paires'].append([a, b, round(p, 2)])
            if p >= 0.5: out['reprises'].append([a, b, round(p, 1), sum(m)])
    # 2. les rééditions : texte repris, texte ajouté, et ce que la première édition a perdu
    S.repris = {}
    for b, sources in REEDITIONS.items():
        tx = T[b]; n = len(tx.formes); tout = bytearray(n); par_source = {}
        emprunts = {}
        for a in sources:
            m = C.repris(a, b); par_source[a] = round(100 * sum(m) / n, 1)
            for k, v in enumerate(m):
                if v: tout[k] = 1
            if a != sources[0] and sum(m):       # ce que la réédition reprend à un autre ouvrage que sa première édition
                emprunts[a] = {'mots': sum(m), 'dans_la_reedition': passages(tx, m, 1, 150, 6), 'dans_la_source': passages(T[a], C.repris(b, a), 1, 150, 6)}
        S.repris[b] = bytes(tout)
        a = sources[0]; garde = C.repris(b, a)
        voix_reprise = sum(1 for k in range(n) if tout[k] and not tx.marques[k] & CITE)
        voix_ajoutee = sum(1 for k in range(n) if not tout[k] and not tx.marques[k] & CITE)
        out['reeditions'][b] = {
            'premiere': a, 'mots': n, 'repris': sum(tout), 'part_reprise': round(100 * sum(tout) / n, 1), 'par_source': par_source,
            'mots_premiere': len(garde), 'gardes': sum(garde), 'part_gardee': round(100 * sum(garde) / len(garde), 1),
            'voix_reprise': voix_reprise, 'voix_ajoutee': voix_ajoutee,
            'plus_longs_ajouts': passages(tx, tout, 0, 1500, 12), 'plus_longs_retraits': passages(T[a], garde, 0, 500, 8), 'emprunts': emprunts}
    return out

def vocabulaire_des_ajouts(S):
    """Dans chaque réédition, les formes propres au texte ajouté et celles qui sont propres au texte repris."""
    out = {}
    for b in REEDITIONS:
        tx = S.T[b]; m = S.repris[b]
        repris = Counter(f for k, f in enumerate(tx.formes) if m[k] and not tx.marques[k] & CITE)
        neuf = Counter(f for k, f in enumerate(tx.formes) if not m[k] and not tx.marques[k] & CITE)
        tout = repris + neuf; N = sum(tout.values()); n = sum(neuf.values())
        sp = sorted(((specificite(neuf[w], N, K, n), w, K) for w, K in tout.items() if K >= 15 and w not in S.grammaticaux and w not in RENVOIS and len(w) > 1), key=lambda x: (-x[0], x[1]))
        out[b] = {'ajoute': [[w, neuf[w], K, round(s, 1)] for s, w, K in sp[:40] if s > 0],
                  'repris': [[w, neuf[w], K, round(s, 1)] for s, w, K in sp[::-1][:25] if s < 0]}
    return out

# =====================================================================================================
# 6. L'ÉTIQUETEUR
#    Trois étages. 1. Les classes fermées (déterminants, pronoms, prépositions, conjonctions, adverbes
#    courants, formes d'être et d'avoir) : des listes. 2. Les formes ambiguës de ces classes (le, la, les,
#    en, que, si, or, pas, point…) : des règles de contexte. 3. Les verbes : la désinence dit le temps, à
#    condition que le radical soit celui d'un infinitif attesté dans le corpus.
#    Une forme qui n'entre dans aucun de ces cas reste sans étiquette : l'étiqueteur n'a pas de dictionnaire.
#    Étiquettes : DET déterminant · PRO pronom · IND indéfini (tout, même, autre, tel, quelque… sans départager
#    déterminant, pronom, adjectif) · PRP préposition · CON conjonction · QUE que, qu' (non départagé) ·
#    NEG ne, n' et les mots qui ferment la négation · ADV adverbe · NUM numéral · INT interjection ·
#    VER:pres présent (formes sûres) · VER:impf imparfait · VER:simp passé simple · VER:futu futur ·
#    VER:cond conditionnel · VER:subp subjonctif présent (formes sûres) · VER:subi subjonctif imparfait ·
#    VER:infi infinitif · VER:pper participe passé (été, eu) · VER:ppre participe présent (étant, ayant,
#    et le gérondif « en …ant »).
# =====================================================================================================
def mots(s): return s.split()

# ------------------------------------------------------------------ 1. classes fermées sans ambiguïté
DET = mots("""un une des du au aux cet cette ces mon ma mes ta tes sa ses notre nos votre vos leurs quel quelle quels quelles""")
IND = mots("""tout toute tous toutes même mêmes autre autres tel telle tels telles quelque quelques plusieurs chaque aucun aucune nul nulle
 certains certaines chacun chacune quelqu'un quelqu'une quelques-uns quelques-unes autrui quiconque""")
PRO = mots("""je j' tu il elle on nous vous ils elles me m' te t' moi toi soi lui eux y ceci cela ça celui celle ceux celles
 celui-ci celle-ci ceux-ci celles-ci celui-là celle-là ceux-là celles-là qui quoi dont où lequel laquelle lesquels lesquelles
 auquel auxquels auxquelles duquel desquels desquelles lui-même elle-même eux-mêmes elles-mêmes soi-même moi-même toi-même
 nous-mêmes nous-même vous-mêmes vous-même rien mien mienne miens miennes sien sienne siens siennes
 nôtre nôtres vôtre vôtres""")
PRP = mots("""de d' à dans par pour sur avec sans sous chez entre contre selon malgré parmi envers hors dès depuis pendant durant devant
 derrière après avant jusque jusqu' outre sauf vis-à-vis quant voici voilà""")
CON = mots("""et ou mais ni car donc comme quand lorsque lorsqu' puisque puisqu' quoique quoiqu' parce tandis afin sinon c'est-à-dire""")
ADV = mots("""très trop peu assez beaucoup tant autant aussi ainsi encore déjà toujours alors puis enfin ensuite cependant néanmoins
 toutefois pourtant ici là ailleurs partout souvent parfois quelquefois longtemps bientôt aussitôt sitôt tantôt tôt tard jadis autrefois
 aujourd'hui hier demain maintenant désormais surtout plutôt presque moins davantage peut-être pourquoi comment combien dessus dessous
 dedans dehors loin près auprès ensemble exprès volontiers certes oui non ci-dessus ci-dessous là-dessus au-dessus au-dessous au-delà
 ici-bas jusque-là dès-lors long-temps non-seulement abord auparavant dorénavant naguère lors environ autour d'ailleurs jamais guère
 mieux pis""")
NUM = mots("""deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize vingt trente quarante cinquante
 soixante cent cents mille""")
INT = mots("ô oh ah hélas eh")
QUE = mots("que qu'")
NEG = mots("ne n'")

# être et avoir : toutes leurs formes, avec le temps
ETRE_AVOIR = {
 'pres': "est sont suis es sommes êtes a ont ai as avons avez",
 'impf': "était étaient étais étions étiez avait avaient avais avions aviez",
 'futu': "sera seront serai seras serons serez aura auront aurai auras aurons aurez",
 'cond': "serait seraient serais serions seriez aurait auraient aurais aurions auriez",
 'simp': "fut furent fus fûmes eut eurent eus eûmes",
 'subp': "soient sois soyons soyez ait aient aie ayons ayez",
 'subi': "fût fussent eût eussent",
 'infi': "avoir",
 'pper': "été eu",
 'ppre': "étant ayant",
}
# présents sûrs de verbes irréguliers très fréquents (formes qui ne sont jamais un nom)
PRESENTS = mots("""peut peuvent doit doivent faut veut veulent sait savent va vont vient viennent tient tiennent prend prennent met mettent
 voit voient croit croient connaît connaissent paraît paraissent semble semblent existe existent suit suivent dépend dépendent répond
 répondent rend rendent comprend comprennent appartient appartiennent devient deviennent convient conviennent consiste consistent
 résulte résultent permet permettent admet admettent pouvons devons voulons savons voyons croyons disons faisons venons prenons""")

# subjonctifs présents que leur radical distingue de l'indicatif
SUBJONCTIFS = mots("""puisse puisses puissions puissiez puissent fasse fasses fassions fassiez fassent sache saches sachions sachiez sachent
 veuille veuilles veuillent aille ailles aillent vaille vaillent""")

FERME = {}
for tag, L in (('DET', DET), ('IND', IND), ('PRO', PRO), ('PRP', PRP), ('CON', CON), ('ADV', ADV), ('NUM', NUM), ('INT', INT), ('QUE', QUE), ('NEG', NEG)):
    for w in L: FERME[w] = tag
for t, L in ETRE_AVOIR.items():
    for w in mots(L): FERME[w] = 'VER:' + t
for w in PRESENTS: FERME[w] = 'VER:pres'
for w in SUBJONCTIFS: FERME[w] = 'VER:subp'

# ------------------------------------------------------------------ 2. formes ambiguës : décidées par le contexte
AMBIGUES = set(mots("le la les l' leur en ce c' se s' si or soit pas point plus personne bien mal être son ton vers ensemble un une certain certaine pouvoir devoir"))
SUJETS = set(mots("je j' tu il elle on nous vous ils elles"))
AVANT_CLITIQUE = SUJETS | set(mots("ne n' me m' te t' se s' y qui"))
ARTICLES = set(mots("le la les l' un une du au des ce cet cette ces son sa ses leur leurs notre nos votre vos mon ma mes ton ta tes quelque chaque aucun tout"))
SINGULIERS = set(mots("le un du au ce son leur notre votre mon ton quelque chaque aucun"))       # devant « bien », « mal », « ensemble » pris comme noms
PREPOSITIONS = set(PRP)
SI_ADVERBE = set(mots("bien peu loin souvent longtemps mal fort vite tard tôt grand grande grands grandes petit petite haut haute"))

# ------------------------------------------------------------------ 3. verbes : désinences et radicaux
MODAUX = set(mots("""peut peuvent doit doivent faut veut veulent sait savent saurait sauraient pourrait pourraient devrait devraient pouvait
 pouvaient devait devaient fallait voulait voulaient pouvons devons voulons savons pouvoir vouloir va vont allait faudrait faudra pourra
 pourront devra devront saura sauront voudra voudrait puisse puissent doive veuille pût dût sût put dut sut pu dû su voulu fallu ose osent
"""))
ENTRE_MODAL = set(mots("le la les l' se s' en y lui leur nous vous me m' te pas point plus jamais donc bien encore aussi ainsi tout rien même mieux guère"))
# formes qui ont la désinence d'un infinitif sans en être un
FAUX_INF = set(mots("""entier premier dernier particulier singulier familier régulier étranger léger danger denier métier arbitraire caractère
 claire consulaire demeure engendre entière judiciaire libre manière matière mémoire nature propre pure autre notre votre contre entre
 contraire nécessaire encore désir plaisir loisir soupir avenir officier fier"""))
FIN_RE = ('dre', 'ttre', 'aître', 'aitre', 'oître', 'oitre', 'uire', 'vre', 'incre', 'ompre', 'clure', 'ire')
INF_RE_LISTE = set(mots("""être faire plaire taire traire croire boire satisfaire défaire refaire parfaire contrefaire déplaire complaire distraire
 extraire soustraire abstraire accroire naître paître"""))
# infinitifs qui sont aussi des noms courants : précédés d'un déterminant, ce sont des noms
# radicaux de futur irréguliers : formes exactes, puis finales de verbes à préfixe (deviendr-, obtiendr-, recevr-, parcourr-)
RADICAUX_FUTUR = set(mots("""ser aur ir fer défer refer satisfer contrefer parfer pourr saur faudr devr redevr voudr vaudr prévaudr équivaudr verr reverr
 entreverr enverr renverr mourr pleuvr assiér"""))
FINALES_FUTUR = ('viendr', 'tiendr', 'courr', 'querr', 'cevr', 'mouvr', 'cueiller')
PASSES_SIMPLES = set(mots("""fit mit prit vint tint put dut sut voulut valut fallut crut parut connut reçut vécut mourut courut naquit plut lut tut
 comprit apprit reprit surprit entreprit admit permit promit soumit transmit remit commit omit émit compromit devint revint parvint convint
 intervint survint provint prévint advint redevint souvint obtint retint soutint maintint contint appartint entretint abstint refit défit
 satisfit aperçut conçut perçut déçut reconnut apparut disparut comparut reparut méconnut survécut accourut parcourut recourut concourut
 secourut encourut prévalut équivalut écrivit décrivit prescrivit inscrivit souscrivit proscrivit transcrivit vainquit convainquit conquit
 firent mirent prirent vinrent tinrent purent surent voulurent valurent crurent parurent connurent reçurent vécurent moururent coururent
 naquirent plurent lurent turent virent dirent comprirent apprirent reprirent surprirent entreprirent admirent_ permirent promirent
 soumirent transmirent remirent commirent devinrent revinrent parvinrent convinrent intervinrent survinrent obtinrent retinrent soutinrent
 maintinrent continrent appartinrent refirent défirent satisfirent aperçurent conçurent perçurent reconnurent apparurent disparurent
 survécurent accoururent parcoururent écrivirent décrivirent vainquirent conquirent"""))
PASSES_SIMPLES.discard('admirent_')
SUBJ_IMPARFAITS = set(mots("""fît dît prît mît vît pût dût sût vînt tînt fissent dissent prissent missent vissent pussent dussent sussent
 vinssent tinssent"""))
FAUX_SUBJ = set(mots("mât appât dégât bât affût"))
FAUX_IMPARFAITS = set(mots("parait"))
INDICATIF_QUE = set(mots("ce parce tandis alors pendant ainsi tant dès depuis après"))
RADICAUX_SPECIAUX = {'buv': 'boire', 'résolv': 'résoudre', 'dissolv': 'dissoudre', 'absolv': 'absoudre', 'fuy': 'fuir', 'vainqu': 'vaincre',
                     'convainqu': 'convaincre', 'assey': 'asseoir', 'étei': 'éteindre', 'mouv': 'mouvoir', 'émouv': 'émouvoir', 'all': 'aller'}

# règles ajoutées après l'épreuve (voir evalue) : elles se débranchent avec gel=True, pour retrouver les chiffres de l'épreuve
NOMS_MENT_2 = set(mots("""élément complément supplément agrément désagrément traitement renouvellement déroulement écoulement manquement
 paiement non-paiement reculement amoncellement dissentiment roulement nivellement dénûment dénuement assortiment morcellement allaitement
 délaiement écroulement enroulement accablement désintéressement véhément clément ruissellement étincellement"""))
ADV_MENT_2 = set(mots("""anciennement intimement fidèlement souverainement divinement gravement solidement faussement indissolublement
 vaguement médiocrement inversement étrangement efficacement contradictoirement présentement aucunement amplement provisoirement secrètement
 largement dûment humainement promptement injustement unanimement accessoirement médiatement durement conjointement sagement improprement
 tristement froidement sainement honnêtement soudainement sourdement subrepticement bizarrement illusoirement modestement adéquatement
 noblement transitoirement illégitimement moyennement prochainement dignement richement doucement avidement tranquillement bassement
 saintement obligatoirement incomplètement indignement ingénument quatrièmement cinquièmement sixièmement septièmement huitièmement
 neuvièmement dixièmement"""))
NOM_APRES = set(mots("le un au du son leur notre votre chaque quel aucun premier second dernier seul grand quelque les des ces ses nos vos leurs aux premiers quelques plusieurs"))
EST_CE = set(mots("est sont était étaient serait seraient sera fut soit fût"))
NOMS_INFINITIFS = set(mots("souvenir toucher rire sourire devenir repentir"))     # « dire le souvenir » : un nom, même après un verbe
MOI_NOM = set(mots("le du au un ce son notre votre leur mon ton chaque vrai autre propre pur"))
SI_CONJONCTION = set(mots("seulement vraiment réellement véritablement effectivement réciproquement pareillement inversement"))
NEGATIFS = ('pas', 'point', 'plus', 'jamais', 'rien')
SI_INTERROGATIF = set(mots("savoir demander décider examiner chercher juger voir"))

class Etiqueteur:
    gel = False
    def __init__(self, textes):
        """textes : dictionnaire ident -> (formes, marques). L'inventaire des infinitifs est tiré de tous les textes."""
        c = Counter()
        for F, M in textes.values():
            n = len(F)
            for k in range(n - 1):
                w = F[k]
                if w in ('se', "s'"):
                    x = F[k + 1]
                    if x.endswith(('er', 'ir')) and len(x) >= 4: c[x] += 2
                elif w in MODAUX:
                    j = k + 1
                    while j < n and j <= k + 3 and F[j] in ENTRE_MODAL: j += 1
                    if j < n: c[F[j]] += 1
                elif w in ('pas', 'point', 'plus', 'jamais', 'rien') and k and F[k - 1] in ('ne', "n'"):
                    c[F[k + 1]] += 1
        inf = set()
        for x, n in c.items():
            if n < 2 or len(x) < 4 or x in FERME or x in FAUX_INF or '-' in x or "'" in x: continue
            if x.endswith(('er', 'ir', 'ïr')) or (x.endswith('re') and (x.endswith(FIN_RE) or x in INF_RE_LISTE) and not x.endswith(('aire', 'oire')) or x in INF_RE_LISTE):
                inf.add(x)
        inf |= {'être', 'avoir', 'faire', 'dire', 'voir', 'aller'}
        # … ou à leur famille : le participe et une forme conjuguée du même radical se lisent dans le corpus
        formes = Counter()
        for F, M in textes.values(): formes.update(F)
        self.formes = formes
        for x in formes:
            if len(x) < 5 or x in inf or x in FERME or x in FAUX_INF or '-' in x: continue
            r = x[:-2]
            if x.endswith('er'):
                if (r + 'é' in formes or r + 'ée' in formes or r + 'és' in formes or r + 'ées' in formes) and \
                   (r + 'ait' in formes or r + 'ent' in formes or r + 'ant' in formes or r + 'aient' in formes or r + 'a' in formes): inf.add(x)
            elif x.endswith(('ir', 'ïr')):
                v = x[-2]
                if (r + v in formes or r + v + 'e' in formes or r + v + 's' in formes or r + v + 'es' in formes) and \
                   (r + v + 'ssait' in formes or r + v + 'ssent' in formes or r + v + 'ssant' in formes or r + v + 't' in formes): inf.add(x)
        self.inf = inf
        self._rf, self._ri = {}, {}

    # ---- radicaux
    def radical_futur(self, R):
        """R (terminé par r) est-il un radical de futur ou de conditionnel ?"""
        v = self._rf.get(R)
        if v is None:
            I = self.inf
            v = (R in I or R + 'e' in I or R in RADICAUX_FUTUR or R.endswith(FINALES_FUTUR)
                 or R.replace('ller', 'ler') in I or R.replace('tter', 'ter') in I or re.sub('è(.)er$', r'e\1er', R) in I
                 or (R.endswith('ier') and R[:-3] + 'yer' in I))
            self._rf[R] = v
        return v
    def radical_imparfait(self, R):
        """R est-il le radical d'imparfait d'un verbe dont l'infinitif est attesté ?"""
        v = self._ri.get(R)
        if v is None:
            I = self.inf
            v = (R + 'er' in I or R + 'ir' in I or R + 're' in I or R + 'oir' in I or R in RADICAUX_SPECIAUX
                 or (R.endswith('iss') and R[:-3] + 'ir' in I) or (R.endswith('ïss') and R[:-3] + 'ïr' in I)
                 or (R.endswith('is') and R[:-1] + 're' in I)
                 or (R.endswith('aiss') and (R[:-4] + 'aître' in I or R[:-4] + 'aitre' in I)) or (R.endswith('oiss') and R[:-4] + 'oître' in I)
                 or (R.endswith('oy') and (R[:-2] + 'oir' in I or R[:-2] + 'oire' in I)) or (R.endswith('ay') and R[:-2] + 'aire' in I)
                 or (R.endswith('en') and (R[:-2] + 'enir' in I or R[:-2] + 'endre' in I))
                 or (R.endswith('gn') and R[:-2] + 'ndre' in I) or (R.endswith('iv') and R[:-1] + 're' in I)
                 or (R.endswith('ç') and R[:-1] + 'cer' in I) or (R.endswith('ge') and R + 'r' in I)
                 or (len(R) >= 4 and (R + 'é' in self.formes or R + 'ée' in self.formes or R + 'és' in self.formes) and R + 'er' not in FAUX_INF
                     and (R + 'ent' in self.formes or R + 'ant' in self.formes or R + 'e' in self.formes)))
            self._ri[R] = v
        return v

    def verbe(self, w):
        """Temps d'une forme verbale reconnue à sa désinence, ou None. Ne dépend pas du contexte."""
        I = self.inf
        if w in I: return 'infi'
        if w in PASSES_SIMPLES: return 'simp'
        if w in SUBJ_IMPARFAITS: return 'subi'
        n = len(w)
        if n < 4: return None
        if w.endswith('aient'): R, pers = w[:-5], 3
        elif w.endswith('ait'): R, pers = w[:-3], 3
        else: R = None
        if R is not None:
            if w in FAUX_IMPARFAITS: return None
            if R.endswith('r') and self.radical_futur(R): return 'cond'
            if self.radical_imparfait(R): return 'impf'
            return None
        # futur : radical + a, ont
        for suf in ('ont', 'a'):
            if w.endswith('r' + suf) and self.radical_futur(w[:-len(suf)]): return 'futu'
        # passé simple, troisième personne
        if w in PASSES_SIMPLES: return 'simp'
        if w.endswith('èrent'):
            r = w[:-5]
            if r + 'er' in I or (r.endswith('ç') and r[:-1] + 'cer' in I) or (r.endswith('ge') and r + 'r' in I): return 'simp'
            return None
        if w.endswith(('irent', 'urent')):
            r = w[:-5]
            if w[:-3] + 'er' in I: return None                       # présent d'un verbe en -rer : tirent, durent
            if w.endswith('irent') and (r + 'ir' in I or r + 're' in I or r.endswith(('uis', 'gn'))): return 'simp'
            return None
        if w.endswith(('uisit', 'gnit')): return 'simp'
        if w.endswith('it') and len(w) >= 6 and w[:-2] + 're' in I and w[:-2].endswith(('d', 'tt', 'p', 'v')): return 'simp'
        if w.endswith('a') and not w.endswith(('ra', 'à')):
            r = w[:-1]
            if r + 'er' in I or (r.endswith('ç') and r[:-1] + 'cer' in I) or (r.endswith('ge') and r + 'r' in I): return 'simp'
            return None
        if w.endswith('ra'):
            r = w[:-1]
            if r + 'er' in I: return 'simp'                         # montra, tira, sépara
            return None
        # subjonctif imparfait
        if w in SUBJ_IMPARFAITS: return 'subi'
        if w.endswith('ât') and w[:-2] + 'er' in I: return 'subi'
        if w.endswith(('ît', 'ût', 'înt')) and not w.endswith(('aît', 'oît', 'oût')) and w not in FAUX_SUBJ and n >= 5: return 'subi'
        if w.endswith('assent') and w[:-6] + 'er' in I: return 'subi'
        if w.endswith('issent') and w[:-6] + 're' in I: return 'subi'
        if w.endswith('inssent'): return 'subi'
        if w.endswith('ussent') and not w.endswith(('oussent', 'aussent')): return 'subi'
        return None

    def verbe_personne(self, w, F, k):
        """Formes de première et de deuxième personne, reconnues seulement après leur pronom sujet."""
        if w.endswith('ions') or w.endswith('iez'): R = w[:-4] if w.endswith('ions') else w[:-3]; suj = ('nous', 'vous')
        elif w.endswith('ais'): R = w[:-3]; suj = ('je', "j'", 'tu')
        elif w.endswith(('rons', 'rez')): R = w[:-3] if w.endswith('ons') else w[:-2]; suj = ('nous', 'vous')
        elif w.endswith('rai'): R = w[:-2]; suj = ('je', "j'")
        else: return None
        j = k - 1
        while j >= 0 and j >= k - 3 and F[j] in ('ne', "n'", 'le', 'la', 'les', "l'", 'me', "m'", 'te', "t'", 'se', "s'", 'en', 'y', 'lui', 'leur', 'nous', 'vous') and F[j] not in suj: j -= 1
        if j < 0 or F[j] not in suj: return None
        if w.endswith(('rons', 'rez', 'rai')): return 'futu' if self.radical_futur(R) else None
        if R.endswith('r') and self.radical_futur(R): return 'cond'
        if not self.radical_imparfait(R): return None
        if w.endswith(('ions', 'iez')):
            # « que nous percevions » : imparfait de l'indicatif ou présent du subjonctif. La forme reste sans étiquette
            # quand une conjonction en « que » précède le sujet, sauf celles qui régissent l'indicatif.
            if j >= 1 and F[j - 1] in suj: j -= 1
            if j >= 1 and F[j - 1] in ('que', "qu'", 'quoique', "quoiqu'"):
                if F[j - 1] in ('quoique', "quoiqu'") or j < 2 or F[j - 2] not in INDICATIF_QUE: return None
        return 'impf'

    def adverbe_ment(self, w):
        """Forme en -ment : ADV si l'adjectif ou le radical le montrent, None sinon (nom, verbe ou doute)."""
        if not self.gel:
            if w in ADV_MENT_2: return 'ADV'
            if w in NOMS_MENT_2: return None
            p = self.formes.get(w + 's', 0)                  # un pluriel attesté désigne un nom : élément, éléments
            if p >= 2 and p * 100 >= self.formes.get(w, 0): return None
        if not w.endswith('ment') or len(w) < 7: return None
        if w.endswith(('amment', 'emment', 'quement', 'ellement', 'alement', 'iblement', 'ablement', 'ivement', 'eusement', 'airement',
                       'èrement', 'ièrement', 'ûrement', 'itement', 'ctement', 'ément', 'ûment', 'iment', 'ollement', 'ellement',
                       'ilement', 'ulement', 'essement', 'ensément', 'aiement', 'eurement')): 
            if w.endswith(('iment', 'ilement', 'ulement', 'essement')) and w in self.NOMS_MENT: return None
            return 'ADV'
        return 'ADV' if w in self.ADV_MENT else None
    NOMS_MENT = set(mots("""sentiment sentiments compliment compliments régiment châtiment assentiment ressentiment pressentiment sédiment
 rudiment aliment aliments condiment détriment bâtiment ciment compartiment empressement redressement abaissement"""))
    ADV_MENT = set(mots("""seulement autrement simplement proprement absolument vraiment immédiatement certainement indéfiniment nullement
 infiniment nettement justement complètement complétement librement fortement facilement pleinement difficilement légitimement
 diversement manifestement vainement rarement extrêmement franchement uniquement hardiment brièvement parallèlement naïvement longuement
 rapidement pareillement ouvertement secondement résolument grandement fermement premièrement deuxièmement troisièmement dernièrement
 également généralement nécessairement précisément entièrement directement purement réellement parfaitement évidemment clairement
 exactement essentiellement naturellement successivement particulièrement universellement actuellement séparément logiquement
 probablement apparemment suffisamment constamment hautement vivement profondément ordinairement exclusivement indépendamment
 sûrement assurément mutuellement expressément relativement moralement différemment définitivement lentement faiblement notamment
 conformément heureusement malheureusement semblablement véritablement préalablement""")) 

    # ---- un ouvrage
    def etiquette(self, F, M):
        """Renvoie la liste des étiquettes (None : sans étiquette) parallèle aux formes."""
        n = len(F); T = [None] * n
        verbe = self.verbe; cache = {}
        for k in range(n):
            w = F[k]
            if w in AMBIGUES: continue
            t = FERME.get(w)
            if t is not None: T[k] = t; continue
            m = M[k]
            if m & 8 and not m & 16: continue                # majuscule hors début de phrase : nom propre probable
            if m & 4 and m & 2: continue
            v = cache.get(w, 0)
            if v == 0: v = cache[w] = verbe(w)
            if v is None:
                v2 = self.verbe_personne(w, F, k)
                if v2: T[k] = 'VER:' + v2; continue
                if self.adverbe_ment(w): T[k] = 'ADV'
                continue
            T[k] = 'VER:' + v
        # seconde passe : formes ambiguës
        def est_verbe(j): return j < n and T[j] is not None and T[j].startswith('VER') and T[j] not in ('VER:infi', 'VER:pper', 'VER:ppre')
        dernier_ne = -99; gel = self.gel
        for k in range(n):
            w = F[k]
            if w in ('ne', "n'"): dernier_ne = k; continue
            if M[k] & 16 and k > dernier_ne: dernier_ne = -99
            if w in ('jamais', 'guère', 'rien', 'aucun', 'aucune', 'nul', 'nulle', 'nullement', 'ni') and k - dernier_ne <= 6: dernier_ne = -99
            if w not in AMBIGUES:
                # infinitif précédé d'un déterminant : un nom (le devoir, un être)
                if T[k] == 'VER:infi' and k and F[k - 1] in ARTICLES:
                    p2 = F[k - 2] if k >= 2 else ''
                    if not gel and T[k - 1] == 'PRO' and F[k - 1] != 'leur': pass          # « put ensuite les désavouer »
                    elif not (F[k - 1] in ('le', 'la', 'les', "l'", 'leur', 'tout') and (p2 in ('pour', 'de', "d'", 'à', 'sans', 'par') or p2 in MODAUX or p2 in AVANT_CLITIQUE)): T[k] = None
                elif not gel and w in ('moi', 'soi') and k:                                # « le moi », « le non-moi » : des noms
                    p1 = F[k - 1]
                    if (p1 in MOI_NOM if w == 'moi' else p1 in ('le', 'du', 'au', 'un', 'ce')) or (p1 == 'non' and k >= 2 and F[k - 2] in ('le', 'du', 'au', 'un', 'ce')): T[k] = None
                continue
            p = F[k - 1] if k else ''; s = F[k + 1] if k + 1 < n else ''
            if w in ('le', 'la', 'les', "l'"):
                apres_sujet = p in AVANT_CLITIQUE and not (p in ('elle', 'elles', 'nous', 'vous') and k >= 2 and F[k - 2] in PREPOSITIONS)
                s2 = F[k + 2] if k + 2 < n else ''
                infinitif = k + 1 < n and T[k + 1] == 'VER:infi' and F[k + 1] not in ('être', 'pouvoir', 'devoir', 'savoir', 'vouloir') \
                            and (gel or w != 'le' or F[k + 1] not in NOMS_INFINITIFS or p in AVANT_CLITIQUE)
                if apres_sujet or est_verbe(k + 1) \
                   or (s in ('lui', 'leur') and k + 2 < n and T[k + 2] is not None and T[k + 2].startswith('VER')) \
                   or (infinitif and (p in ('pour', 'de', "d'", 'à', 'sans', 'par') or p in MODAUX or T[k - 1] == 'ADV' or (T[k - 1] or '').startswith('VER')
                                      or (not gel and p in NEGATIFS))) \
                   or (not gel and w == "l'" and s == 'on') \
                   or (p == 'en' and s.endswith('ant') and len(s) >= 6 and self.radical_imparfait(s[:-3])):
                    T[k] = 'PRO'
                else: T[k] = 'DET'
            elif w == 'leur':
                T[k] = 'PRO' if (p in AVANT_CLITIQUE or est_verbe(k + 1) or s in ('en', 'y')) else 'DET'
            elif w == 'en':
                T[k] = 'PRO' if (p in AVANT_CLITIQUE or p in ("l'", 'lui', 'leur', 'nous', 'vous') or est_verbe(k + 1)
                                 or (k + 1 < n and (T[k + 1] == 'VER:infi' or s == 'être'))) else 'PRP'
            elif w in ('ce', "c'"):
                T[k] = 'PRO' if (w == "c'" or s in ('qui', 'que', "qu'", 'dont', 'ne', "n'", 'me', 'nous', 'à') or est_verbe(k + 1)) else 'DET'
            elif w in ('se', "s'"):
                T[k] = 'CON' if (w == "s'" and s in ('il', 'ils')) else 'PRO'
            elif w == 'si':
                T[k] = 'ADV' if (s in SI_ADVERBE or (k + 2 < n and F[k + 2] in ('que', "qu'") and FERME.get(s) is None and T[k + 1] is None)) else 'CON'
                if not gel and T[k] == 'CON' and k + 1 < n and s not in AMBIGUES and not M[k + 1] & 8 and p not in SI_INTERROGATIF:
                    # « si profond », « si ingénieusement imaginées » : l'adverbe d'intensité précède un adjectif ou un adverbe
                    if T[k + 1] is None and not s.endswith('ant') and s.isalpha(): T[k] = 'ADV'
                    elif T[k + 1] == 'ADV' and s.endswith('ment') and s not in SI_CONJONCTION: T[k] = 'ADV'
            elif w == 'or':
                T[k] = 'CON' if (M[k] & 16 or M[k] & 32) else None
            elif w == 'soit':
                autre = any(F[j] == 'soit' for j in range(max(0, k - 15), min(n, k + 16)) if j != k)
                T[k] = 'CON' if (autre or M[k] & 16 or s in ('que', "qu'")) else 'VER:subp'
            elif w in ('pas', 'point', 'plus'):
                if not gel and w != 'plus' and k >= 2 and (
                        (p in NOM_APRES and F[k - 2] not in ('ne', "n'", 'se', "s'", 'me', "m'", 'te', "t'", 'nous', 'vous'))   # « au point de », « un pas » : des noms
                        or (p == 'ce' and F[k - 2] not in EST_CE)                              # « sur ce point », mais « n'est-ce pas »
                        or (p == 'même' and F[k - 2] in NOM_APRES)): pass                      # « du même point », mais « ne … même pas »
                elif k - dernier_ne <= 6: T[k] = 'NEG'; dernier_ne = -99
                elif w == 'plus': T[k] = 'ADV'
                elif p in ('non', 'ou', 'pourquoi'): T[k] = 'NEG'
            elif w == 'personne':
                if k - dernier_ne <= 6: T[k] = 'PRO'
            elif w in ('bien', 'mal', 'ensemble'):
                T[k] = None if p in SINGULIERS else 'ADV'
            elif w in ('un', 'une'):
                s2 = F[k + 2] if k + 2 < n else ''
                T[k] = 'PRO' if (p == "l'" or s == 'des' or (s in ('de', "d'") and s2 in ('ces', 'ses', 'mes', 'nos', 'vos', 'leurs', 'ceux', 'celles', 'entre'))) else 'DET'
            elif w in ('certain', 'certaine'):
                T[k] = 'IND' if (p in ('un', 'une') or M[k] & 16 or M[k] & 32 or p in PREPOSITIONS or p in ('que', "qu'")) else None
            elif w in ('pouvoir', 'devoir'):
                j = k + 1
                while j < n and j <= k + 3 and F[j] in ENTRE_MODAL: j += 1
                T[k] = 'VER:infi' if (p not in ARTICLES and j < n and T[j] == 'VER:infi') else None
            elif w == 'être':
                T[k] = None if p in ("l'", 'un', 'cet', 'son', 'leur', 'notre', 'tout', 'chaque', 'd\'un', 'premier', 'grand') else 'VER:infi'
            elif w in ('son', 'ton'):
                T[k] = None if p in ('le', 'un', 'du', 'au', 'ce') else 'DET'
            elif w == 'vers':
                T[k] = None if p in ('le', 'les', 'des', 'ces', 'ses', 'mes', 'un', 'du', 'au', 'aux', 'beaux', 'deux', 'quelques', 'plusieurs', 'premiers', 'derniers') else 'PRP'
        # gérondif : en + forme en -ant d'un verbe attesté
        for k in range(n - 2):
            if F[k] != 'en': continue
            j = k + 1
            if F[j] in ('le', 'la', 'les', "l'", 'se', "s'", 'nous', 'vous', 'lui', 'leur', 'me', "m'", 'y', 'ne', "n'"): j += 1
            if j < n and T[j] is None and F[j].endswith('ant') and len(F[j]) >= 6 and self.radical_imparfait(F[j][:-3]):
                T[j] = 'VER:ppre'; T[k] = 'PRP'
                if j == k + 2 and F[k + 1] not in ('ne', "n'"): T[k + 1] = 'PRO'
        return T

# =====================================================================================================
# 7. L'ÉVALUATION DE L'ÉTIQUETEUR
#    Deux fichiers accompagnent le programme :
#      echantillon-reference.tsv   130 passages et leur annotation de référence, un mot par ligne. Les 78 premiers (jeu « mise »)
#                                  ont servi à mettre les règles au point ; les 52 autres (jeu « epreuve ») ont été
#                                  tirés et annotés une fois les règles arrêtées. L'annotation part de la sortie du
#                                  programme, relue mot à mot, corrigée et complétée.
#      controle-etiquettes.tsv     mille occurrences tirées au hasard, cent par étiquette, jugées une à une.
# =====================================================================================================
NON_VISEES = ('VER:pres', 'VER:subp', 'VER:impe', 'VER:pper', 'VER:ppre')    # classes que l'étiqueteur ne couvre qu'en partie

def lire_tsv(chemin):
    return [l.rstrip('\n').split('\t') for l in open(chemin, encoding='utf-8') if l.strip() and not l.startswith('#')]

def retrouve(F, suite, depart):
    """Rang où la suite de mots se lit dans l'ouvrage : d'abord à l'endroit attendu, sinon ailleurs, sinon None."""
    n = len(suite)
    if 0 <= depart and F[depart:depart + n] == suite: return depart
    a, b = suite[0], suite[1]
    for k in range(len(F) - n + 1):
        if F[k] == a and F[k + 1] == b and F[k:k + n] == suite: return k
    return None

def evaluation(S, dossier):
    lignes = lire_tsv(os.path.join(dossier, 'echantillon-reference.tsv'))
    phrases = {}
    for num, jeu, ouv, rang, ou, forme, ref, prog in lignes:
        p = phrases.setdefault(int(num), {'jeu': jeu, 'ouvrage': ouv, 'rang': int(rang), 'lieu': ou, 'formes': [], 'ref': [], 'prog': []})
        p['formes'].append(forme); p['ref'].append(None if ref == '-' else ref); p['prog'].append(None if prog == '-' else prog)
    out = {'phrases': len(phrases), 'introuvables': [], 'fichier_a_jour': True}
    for version in ('gel', 'final'):
        tags = S.tags_gel if version == 'gel' else S.tags
        for jeu in ('mise', 'epreuve'):
            pose, juste, vrai = Counter(), Counter(), Counter(); mots = etiq = bons = 0; erreurs, manques = [], []
            nb = 0
            for num in sorted(phrases):
                p = phrases[num]
                if p['jeu'] != jeu: continue
                F = S.T[p['ouvrage']].formes; a = retrouve(F, p['formes'], p['rang'])
                if a is None:
                    if version == 'final': out['introuvables'].append(num)
                    continue
                nb += 1
                for j, f in enumerate(p['formes']):
                    t, g = tags[p['ouvrage']][a + j], p['ref'][j]
                    mots += 1
                    if g: vrai[g] += 1
                    contexte = ' '.join(p['formes'][max(0, j - 4):j]) + ' [' + f + '] ' + ' '.join(p['formes'][j + 1:j + 4])
                    if t:
                        etiq += 1; pose[t] += 1
                        if t == g: bons += 1; juste[t] += 1
                        else: erreurs.append([num, f, t, g or '-', contexte])
                    elif g and g not in NON_VISEES: manques.append([num, f, g, contexte])
                    if version == 'final' and t != p['prog'][j]: out['fichier_a_jour'] = False
            ordre = sorted(set(pose) | set(vrai), key=lambda x: (-vrai[x], x))
            out['%s_%s' % (jeu, version)] = {
                'phrases': nb, 'mots': mots, 'etiquetes': etiq, 'justes': bons, 'couverture': round(100 * etiq / mots, 1),
                'precision': round(100 * bons / etiq, 1), 'erreurs': erreurs, 'manques': manques,
                'par_etiquette': [[t, pose[t], juste[t], vrai[t]] for t in ordre]}
    return out

def controle(S, dossier):
    """Relit le contrôle par étiquette : combien d'occurrences jugées justes, et ce que l'étiqueteur en dit aujourd'hui."""
    lignes = lire_tsv(os.path.join(dossier, 'controle-etiquettes.tsv'))
    out = {}; perdues = 0
    for classe, ouv, rang, ou, gauche, forme, droite, jugement, remarque in lignes:
        F = S.T[ouv].formes; g, d = gauche.split(), droite.split()
        a = retrouve(F, g + [forme] + d, int(rang) - len(g))
        r = out.setdefault(classe, {'jugees': 0, 'justes': 0, 'fausses': [], 'fausses_corrigees': 0, 'justes_perdues': 0})
        r['jugees'] += 1
        if a is None: perdues += 1
        t = S.tags[ouv][a + len(g)] if a is not None else None
        etiq = {'ADV-ment': 'ADV', 'NEG-point': 'NEG'}.get(classe, classe)
        if jugement == 'juste':
            r['justes'] += 1
            if a is not None and t != etiq: r['justes_perdues'] += 1
        else:
            r['fausses'].append([ouv, ou, gauche, forme, droite, remarque])
            if a is not None and t != etiq: r['fausses_corrigees'] += 1
    return {'classes': out, 'introuvables': perdues}

def couverture(S):
    """Part des mots qui reçoivent une étiquette, et répartition des étiquettes, sur les vingt-six ouvrages."""
    tot = Counter(); n = 0
    for i in ORDRE: tot.update(S.tags[i]); n += len(S.tags[i])
    sans = tot.pop(None)
    ambigus = Counter()
    for i in ORDRE:
        for f, t in zip(S.T[i].formes, S.tags[i]):
            if f in AMBIGUES: ambigus[(f, t or '-')] += 1
    return {'mots': n, 'etiquetes': n - sans, 'part': round(100 * (n - sans) / n, 1), 'etiquettes': sorted(([t, k] for t, k in tot.items()), key=lambda x: -x[1]),
            'infinitifs': len(S.etiqueteur.inf),
            'ambigus': {f: {t: k for (g, t), k in sorted(ambigus.items()) if g == f} for f in ('le', 'la', 'les', "l'", 'leur', 'en', 'ce', "c'", 'si', 'or', 'soit', 'pas', 'point', 'plus', 'un', 'une', 'bien', 'être', 'personne')}}

# =====================================================================================================
# 8. LA GRAMMAIRE
# =====================================================================================================
PERSONNES = {'je': ('je', "j'"), 'nous': ('nous',), 'on': ('on',), 'vous': ('vous',)}
LIENS = {'donc': ('donc',), 'car': ('car',), 'mais': ('mais',), 'cependant': ('cependant',), 'pourtant': ('pourtant',), 'toutefois': ('toutefois',),
         'néanmoins': ('néanmoins',), 'lorsque': ('lorsque', "lorsqu'"), 'quand': ('quand',), 'puisque': ('puisque', "puisqu'"),
         'quoique': ('quoique', "quoiqu'"), 'ainsi': ('ainsi',), "c'est-à-dire": ("c'est-à-dire",), 'dès lors': ('dès-lors',)}
LOCUTIONS = {'en effet': ('en', 'effet'), "d'ailleurs": ("d'", 'ailleurs'), 'au contraire': ('au', 'contraire'), 'par conséquent': ('par', 'conséquent'),
             'dès lors': ('dès', 'lors'), 'du moins': ('du', 'moins'), 'sans doute': ('sans', 'doute'), 'en un mot': ('en', 'un', 'mot')}
TEMPS = ['impf', 'simp', 'futu', 'cond', 'subi', 'subp', 'infi', 'ppre']
_CLE = {}
for _nom, _formes in list(PERSONNES.items()) + list(LIENS.items()):
    for _f in _formes: _CLE[_f] = _nom
_TETES = {}
for _nom, _suite in LOCUTIONS.items(): _TETES.setdefault(_suite[0], []).append((_nom, _suite))

def compte_grammaire(tx, tags, masque):
    """Compte, parmi les mots retenus par le masque, les personnes, les mots de liaison, les temps, les négations."""
    F = tx.formes; c = Counter(); n = 0; N = len(F)
    for k in range(N):
        if not masque[k]: continue
        n += 1; f = F[k]; t = tags[k]
        nom = _CLE.get(f)
        if nom: c[nom] += 1
        if t:
            if t[:4] == 'VER:': c[t[4:]] += 1
            elif t == 'NEG':
                if f == 'pas' or f == 'point': c['ne … ' + f] += 1
            elif t == 'CON' and f == 'or': c['or'] += 1
        if f in _TETES:
            for nom, suite in _TETES[f]:
                if tuple(F[k:k + len(suite)]) == suite: c[nom] += 1
    return n, c

def fiche_grammaire(n, c):
    neg = c['ne … pas'] + c['ne … point']
    return {'mots': n,
            'personnes': {p: [c[p], pour10k(c[p], n)] for p in PERSONNES},
            'liens': {l: [c[l], pour10k(c[l], n)] for l in list(LIENS) + ['or'] + [x for x in LOCUTIONS if x not in LIENS]},
            'temps': {t: [c[t], pour10k(c[t], n)] for t in TEMPS},
            'negation': {'pas': c['ne … pas'], 'point': c['ne … point'], 'part_point': round(100 * c['ne … point'] / neg, 1) if neg else 0.0}}

def mediane(L):
    L = sorted(L); n = len(L)
    return 0 if not n else (L[n // 2] if n % 2 else (L[n // 2 - 1] + L[n // 2]) / 2)

def grammaire(S):
    out = {}
    for i in ORDRE:
        tx = S.T[i]; M = tx.marques
        masque = bytes(0 if m & CITE else 1 for m in M)
        n, c = compte_grammaire(tx, S.tags[i], masque)
        fiche = fiche_grammaire(n, c)
        # phrases du texte courant (hors notes) qui ne contiennent aucun mot cité
        longueurs = [b - a for a, b in tx.phrases if not M[a] & NOTE and not any(M[k] & CITE for k in range(a, b))]
        fiche['phrases'] = {'nombre': len(longueurs), 'moyenne': round(sum(longueurs) / len(longueurs), 1), 'mediane': mediane(longueurs),
                            'longues': round(100 * sum(1 for x in longueurs if x >= 80) / len(longueurs), 1)}
        q = sum(1 for k in tx.questions if k >= 0 and not M[k] & CITE)
        fiche['questions'] = [q, pour10k(q, n)]
        out[i] = fiche
    return out

# =====================================================================================================
# 9. LA DATATION
#    a) les couches d'une réédition : le texte repris de la première édition et le texte ajouté, comparés
#       sur les traits de grammaire qui bougent avec le temps ;
#    b) la distance de Burrows (Delta) entre les profils de mots grammaticaux.
# =====================================================================================================
SEGMENT = 10000           # longueur d'un segment, en mots
MOTS_OUTILS = 100         # nombre de mots grammaticaux du profil

def couches(S):
    out = {}
    for b, sources in REEDITIONS.items():
        tx = S.T[b]; M = tx.marques; m = S.repris[b]; a = sources[0]; ta = S.T[a]
        fiches = {}
        for nom, masque, texte, tags in (
                ('premiere', bytes(0 if x & CITE else 1 for x in ta.marques), ta, S.tags[a]),
                ('repris', bytes(1 if (m[k] and not M[k] & CITE) else 0 for k in range(len(M))), tx, S.tags[b]),
                ('ajoute', bytes(1 if (not m[k] and not M[k] & CITE) else 0 for k in range(len(M))), tx, S.tags[b])):
            fiches[nom] = fiche_grammaire(*compte_grammaire(texte, tags, masque))
        out[b] = fiches
    return out

def profils(S):
    tot = Counter()
    for i in PROPRES: tot.update(S.V[i])
    outils = [w for w, n in tot.most_common() if w in S.grammaticaux][:MOTS_OUTILS]
    rang = {w: j for j, w in enumerate(outils)}; q = len(outils)
    def segments(F):
        out = []
        for a in range(0, len(F) - SEGMENT + 1, SEGMENT):
            v = [0] * q
            for f in F[a:a + SEGMENT]:
                j = rang.get(f)
                if j is not None: v[j] += 1
            out.append(v)
        return out
    seg = {i: segments(voix(S.T[i])) for i in ORDRE}
    for b in REEDITIONS:                               # les deux couches de chaque réédition, comme deux ouvrages de plus
        tx = S.T[b]; m = S.repris[b]
        seg[b + ':repris'] = segments([f for k, f in enumerate(tx.formes) if m[k] and not tx.marques[k] & CITE])
        seg[b + ':ajoute'] = segments([f for k, f in enumerate(tx.formes) if not m[k] and not tx.marques[k] & CITE])
    # centrer et réduire chaque mot sur les segments de la population de référence
    ref = [v for i in PROPRES for v in seg[i]]
    moy = [sum(v[j] for v in ref) / len(ref) for j in range(q)]
    ect = [sqrt(sum((v[j] - moy[j]) ** 2 for v in ref) / len(ref)) or 1.0 for j in range(q)]
    Z = {i: [[(v[j] - moy[j]) / ect[j] for j in range(q)] for v in L] for i, L in seg.items()}
    centre = {i: [sum(z[j] for z in L) / len(L) for j in range(q)] for i, L in Z.items() if L}
    return outils, Z, centre

def distance(u, v): return sum(abs(a - b) for a, b in zip(u, v)) / len(u)

def composantes(X, combien=2):
    """Axes principaux d'un tableau (lignes = ouvrages), par itération de la puissance. Renvoie (axes, parts de variance)."""
    n, q = len(X), len(X[0])
    moy = [sum(r[j] for r in X) / n for j in range(q)]
    Y = [[r[j] - moy[j] for j in range(q)] for r in X]
    total = sum(y * y for r in Y for y in r)
    axes, parts = [], []
    for _ in range(combien):
        v = [1.0 + j / q for j in range(q)]
        for _ in range(300):
            s = [sum(r[j] * v[j] for j in range(q)) for r in Y]                    # Y v
            w = [sum(Y[i][j] * s[i] for i in range(n)) for j in range(q)]          # Yᵀ Y v
            for u in axes:
                p = sum(a * b for a, b in zip(w, u)); w = [a - p * b for a, b in zip(w, u)]
            norme = sqrt(sum(a * a for a in w)); v = [a / norme for a in w]
        if max(v, key=abs) < 0: v = [-a for a in v]
        s = [sum(r[j] * v[j] for j in range(q)) for r in Y]
        axes.append(v); parts.append(sum(a * a for a in s) / total)
    return moy, axes, parts

def datation(S):
    outils, Z, centre = profils(S)
    out = {'outils': outils, 'segments': {i: len(L) for i, L in Z.items()}}
    # plus proches voisins de chaque ouvrage parmi ceux de la population de référence
    out['voisins'] = {}
    for i in centre:
        base = i.split(':')[0]
        d = sorted((distance(centre[i], centre[j]), j) for j in PROPRES if j in centre and j != i and j != base)
        out['voisins'][i] = [[j, round(x, 3)] for x, j in d[:4]]
    out['distances'] = {i: {j: round(distance(centre[i], centre[j]), 3) for j in ORDRE if j in centre} for i in centre}
    # les couches des rééditions : distance à la première édition
    out['couches'] = {}
    for b, sources in REEDITIONS.items():
        a = sources[0]
        out['couches'][b] = {c: {'segments': len(Z[b + ':' + c]), 'a_la_premiere': round(distance(centre[b + ':' + c], centre[a]), 3)} for c in ('repris', 'ajoute') if b + ':' + c in centre}
        out['couches'][b]['entre_couches'] = round(distance(centre[b + ':repris'], centre[b + ':ajoute']), 3)
    # carte : les deux premiers axes des profils des ouvrages de référence (quatre segments au moins) ; tous y sont projetés
    ids = [i for i in PROPRES if len(Z[i]) >= 4]
    moy, axes, parts = composantes([centre[i] for i in ids])
    out['carte'] = {'ouvrages': ids, 'parts': [round(100 * p, 1) for p in parts],
                    'points': {i: [round(sum((centre[i][j] - moy[j]) * ax[j] for j in range(len(moy))), 3) for ax in axes] for i in centre},
                    'axes': [{'plus': [[outils[j], round(ax[j], 3)] for j in sorted(range(len(ax)), key=lambda j: -ax[j])[:10]],
                              'moins': [[outils[j], round(ax[j], 3)] for j in sorted(range(len(ax)), key=lambda j: ax[j])[:10]]} for ax in axes]}
    return out

# =====================================================================================================
# 10. LES SORTIES
# =====================================================================================================
class Etat: pass

def prepare_tout(docs, verbeux=True):
    """Lit le corpus, compte la voix de l'auteur, étiquette. Renvoie l'état commun à tous les calculs."""
    t0 = time.time(); S = Etat()
    def dit(x):
        if verbeux: print('  [%4.0f s] %s' % (time.time() - t0, x), file=sys.stderr, flush=True)
    S.dit = dit
    S.T, S.empreinte, S.capitales = charge(docs)
    dit('corpus lu : %d mots' % sum(len(t.formes) for t in S.T.values()))
    S.V = {i: Counter(voix(S.T[i])) for i in ORDRE}; S.NV = {i: sum(S.V[i].values()) for i in ORDRE}
    S.grammaticaux = set(FERME) | AMBIGUES
    S.etiqueteur = Etiqueteur({i: (S.T[i].formes, S.T[i].marques) for i in ORDRE})
    S.tags = {i: S.etiqueteur.etiquette(S.T[i].formes, S.T[i].marques) for i in ORDRE}
    dit('étiquettes posées')
    return S

def calcule(S, dossier):
    R = {'programme': VERSION, 'empreinte_du_corpus': S.empreinte}
    T = S.T
    # ---- corpus
    ecarte = Counter(); lignes = []
    # formes lues une seule fois dans tout le corpus, en minuscules et en romain : vocabulaire rare, ou faute de transcription
    partout = Counter()
    for i in ORDRE: partout.update(T[i].formes)
    uniques = {i: sum(1 for f, m in zip(T[i].formes, T[i].marques) if partout[f] == 1 and not m & (CITE | MAJ | ITAL)) for i in ORDRE}
    for i in ORDRE:
        tx = T[i]; n = len(tx.formes); M = tx.marques; ecarte.update(tx.compte)
        cites = sum(1 for m in M if m & CITE); notes = sum(1 for m in M if m & NOTE)
        lignes.append({'id': i, 'titre': INFO[i][1], 'annee': INFO[i][2], 'statut': INFO[i][3], 'fichiers': INFO[i][4], 'mots': n,
                       'cites': cites, 'notes': notes, 'voix': S.NV[i], 'formes': len(S.V[i]), 'phrases': len(tx.phrases), 'pages': len(tx.pages),
                       'formes_uniques_pour_10000': pour10k(uniques[i], S.NV[i])})
    R['corpus'] = {'ouvrages': lignes, 'mots': sum(l['mots'] for l in lignes), 'voix': sum(l['voix'] for l in lignes),
                   'mots_reference': sum(l['mots'] for l in lignes if l['statut'] == 'A'), 'voix_reference': sum(l['voix'] for l in lignes if l['statut'] == 'A'),
                   'ecarte': dict(sorted(ecarte.items())), 'capitales_retablies': list(S.capitales), 'pages': sum(l['pages'] for l in lignes),
                   'phrases': sum(l['phrases'] for l in lignes),
                   'formes': len(set().union(*[set(T[i].formes) for i in ORDRE]))}
    # ---- lexique
    R['lexique'] = lexique(S)
    R['trajectoires'] = trajectoires(S)
    R['attestations'] = attestations(S, ['personnalisme', 'néocriticisme', 'néo-criticisme', 'criticisme', 'phénoménisme', 'infinitisme', 'finitisme',
                                         'déterminisme', 'indéterminisme', 'évolutionisme', 'évolutionnisme', 'relativisme', 'solidarité', 'monadologie',
                                         'pessimisme', 'optimisme', 'positivisme', 'agnosticisme', 'altruisme', 'transformisme', 'personnalité', 'uchronie'])
    S.dit('lexique et trajectoires')
    R['specificites'] = specificites(S)
    S.dit('spécificités')
    R['cooccurrents'] = {
        'infini 1842': cooccurrents(S, ['mpm'], SUIVIS['infini']),
        'infini 1854-1864': cooccurrents(S, ['e1a', 'e2a', 'e3a'], SUIVIS['infini']),
        'infini 1901': cooccurrents(S, ['dil', 'hs'], SUIVIS['infini']),
        'dieu 1842': cooccurrents(S, ['mpm'], ['dieu']),
        'dieu 1901-1903': cooccurrents(S, ['dil', 'hs', 'per'], ['dieu']),
        'liberté 1859': cooccurrents(S, ['e2a'], SUIVIS['liberté']),
        'personne 1903': cooccurrents(S, ['per'], ['personne', 'personnes']),
    }
    R['concordances'] = {
        'infini 1842': concordance(S, ['mpm'], SUIVIS['infini']),
        'infini 1901': concordance(S, ['dil', 'hs'], SUIVIS['infini']),
        'personnalisme': concordance(S, ORDRE, SUIVIS['personnalisme'], combien=16),
        'néocriticisme': concordance(S, ORDRE, SUIVIS['néocriticisme'], combien=16),
    }
    S.dit('cooccurrents et concordances')
    # ---- collation
    S.collation = Collation(T)
    R['collation'] = collation(S)
    R['ajouts'] = vocabulaire_des_ajouts(S)
    S.dit('collation des éditions')
    # ---- étiquetage
    S.etiqueteur.gel = True
    S.tags_gel = {i: S.etiqueteur.etiquette(T[i].formes, T[i].marques) for i in ORDRE}
    S.etiqueteur.gel = False
    R['etiquetage'] = couverture(S)
    if os.path.exists(os.path.join(dossier, 'echantillon-reference.tsv')):
        R['evaluation'] = evaluation(S, dossier)
        R['controle'] = controle(S, dossier)
    S.dit('évaluation de l\'étiqueteur')
    # ---- grammaire et datation
    R['grammaire'] = grammaire(S)
    R['couches'] = couches(S)
    R['datation'] = datation(S)
    S.dit('grammaire et datation')
    R['temoins'] = temoins(R)
    return R

def temoins(R):
    """Quelques valeurs à retrouver : si elles sortent identiques, le calcul est reproduit."""
    g = R['grammaire']; c = {l['id']: l for l in R['corpus']['ouvrages']}
    return {
        'mots du corpus': R['corpus']['mots'],
        'mots du Premier Essai de 1854': c['e1a']['mots'],
        'formes différentes (voix de l\'auteur, ouvrages de référence)': R['lexique']['formes'],
        'occurrences de « infini » dans le Manuel de 1842': R['trajectoires']['infini']['ouvrages']['mpm'][0],
        'spécificité de « droit » dans la Science de la morale': next((x[3] for x in R['specificites']['ouvrages']['sm']['plus'] if x[0] == 'droit'), None),
        'part du Premier Essai de 1875 reprise de 1854 (%)': R['collation']['reeditions']['e1b']['par_source']['e1a'],
        'mots étiquetés (%)': R['etiquetage']['part'],
        'infinitifs attestés': R['etiquetage']['infinitifs'],
        '« je » pour 10 000 mots dans le Premier Essai de 1854': g['e1a']['personnes']['je'][1],
        'part de « ne … point » dans l\'Uchronie (%)': g['uch']['negation']['part_point'],
        '« lorsque » pour 10 000 mots dans le Personnalisme': g['per']['liens']['lorsque'][1],
    }

def ecrire_frequences(S, chemin, seuil=5):
    """Le tableau de l'outil « Suivre un mot » : pour chaque forme lue au moins `seuil` fois dans la voix de l'auteur,
    ses occurrences ouvrage par ouvrage (suite « rang de l'ouvrage, nombre »)."""
    tot = Counter()
    for i in ORDRE: tot.update(S.V[i])
    formes = {}
    for w in sorted(w for w, n in tot.items() if n >= seuil):
        v = []
        for r, i in enumerate(ORDRE):
            k = S.V[i][w]
            if k: v += [r, k]
        formes[w] = v
    d = {'programme': VERSION, 'seuil': seuil, 'ouvrages': [[i, INFO[i][1], INFO[i][2], INFO[i][3], S.NV[i], INFO[i][4][0][:-3] + '/'] for i in ORDRE], 'formes': formes}
    with open(chemin, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    return len(formes)

def differences(a, b, chemin='', out=None, tol=1e-9):
    """Compare deux résultats (dictionnaires, listes, nombres) et renvoie la liste des écarts."""
    if out is None: out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b), key=str):
            if k not in a or k not in b: out.append('%s/%s : présent d\'un seul côté' % (chemin, k))
            else: differences(a[k], b[k], '%s/%s' % (chemin, k), out, tol)
    elif isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b): out.append('%s : %d éléments contre %d' % (chemin, len(a), len(b)))
        else:
            for k, (x, y) in enumerate(zip(a, b)): differences(x, y, '%s[%d]' % (chemin, k), out, tol)
    elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        if abs(a - b) > tol * max(1.0, abs(a), abs(b)): out.append('%s : %s contre %s' % (chemin, a, b))
    elif a != b: out.append('%s : %r contre %r' % (chemin, a, b))
    return out

def montre_mot(S, motif):
    tot = Counter()
    for i in ORDRE: tot.update(S.V[i])
    formes = sorted(w for w in tot if (w.startswith(motif[:-1]) if motif.endswith('*') else w == motif))
    if not formes: print('« %s » ne se lit pas dans la voix de l\'auteur.' % motif); return
    print('formes comptées : ' + ', '.join('%s (%d)' % (w, tot[w]) for w in formes[:40]) + (' …' if len(formes) > 40 else ''))
    print('\n%-58s %5s %9s %s' % ('ouvrage', 'occ.', 'pour 10 000', ''))
    for i in ORDRE:
        k = sum(S.V[i][w] for w in formes); r = 1e4 * k / S.NV[i]
        print('%4d %-53s %5d %9.1f   %s' % (INFO[i][2], INFO[i][1][:53], k, r, '█' * int(round(min(r, 60)))))
    print('\nquelques contextes :')
    for i, ou, g, f, d in concordance(S, ORDRE, formes, combien=14)['lignes']:
        print('  %-4s %-16s %60s  [%s]  %s' % (i, ou, g[-60:], f, d[:60]))

def montre_phrase(S, phrase):
    tx = Texte('phrase'); decoupe(tx, [('T', phrase, '')])
    T = S.etiqueteur.etiquette(tx.formes, bytes(tx.marques))
    print(' '.join('%s/%s' % (f, t or '·') for f, t in zip(tx.formes, T)))

def main(argv):
    ici = os.path.dirname(os.path.abspath(__file__))
    def option(nom, defaut=None):
        return argv[argv.index(nom) + 1] if nom in argv and argv.index(nom) + 1 < len(argv) else defaut
    docs = option('--docs') or os.path.normpath(os.path.join(ici, '..', '..'))
    if not os.path.isdir(os.path.join(docs, 'oeuvres')):
        sys.exit('Dossier des transcriptions introuvable : %s\nIndiquez-le par --docs CHEMIN (le dossier docs du site).' % docs)
    S = prepare_tout(docs)
    if '--mot' in argv: return montre_mot(S, option('--mot').lower())
    if '--phrase' in argv: return montre_phrase(S, option('--phrase'))
    R = calcule(S, option('--donnees', ici))
    print('\n%-4s %-5s %-58s %9s %7s %7s' % ('', 'année', 'ouvrage', 'mots', 'cités', 'notes'))
    for l in R['corpus']['ouvrages']:
        print('%-4s %-5d %-58s %9d %6.1f%% %6.1f%%' % (l['id'], l['annee'], l['titre'][:58], l['mots'], 100 * l['cites'] / l['mots'], 100 * l['notes'] / l['mots']))
    print('\nvaleurs-témoins :')
    for k, v in R['temoins'].items(): print('   %-62s %s' % (k, v))
    if '--temoins' in argv:
        publie = os.path.join(ici, 'resultats.json')
        if not os.path.exists(publie): sys.exit('Pas de resultats.json à côté du programme : rien à comparer.')
        P = json.load(open(publie, encoding='utf-8'))
        if P.get('empreinte_du_corpus') != R['empreinte_du_corpus']:
            print('\nLes transcriptions ont changé depuis la publication des résultats (empreinte %s, publiée %s) :' % (R['empreinte_du_corpus'], P.get('empreinte_du_corpus')))
            print('des écarts sont attendus.')
        D = differences(json.loads(json.dumps(R)), P)
        if not D: print('\nRésultats identiques à ceux qui sont publiés.')
        else:
            print('\n%d écarts avec les résultats publiés ; les premiers :' % len(D))
            for d in D[:40]: print('   ' + d)
        return
    sortie = option('--sortie', os.path.join(os.getcwd(), 'sortie'))
    os.makedirs(sortie, exist_ok=True)
    with open(os.path.join(sortie, 'resultats.json'), 'w', encoding='utf-8') as f: json.dump(R, f, ensure_ascii=False, indent=1)
    n = ecrire_frequences(S, os.path.join(sortie, 'frequences.json'))
    print('\nÉcrit dans %s : resultats.json, frequences.json (%d formes).' % (sortie, n))

if __name__ == '__main__':
    main(sys.argv[1:])
