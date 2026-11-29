/* =========================================================================
   RENOUVIER PAPERS : comportements du site
   - marqueurs de page [p. N] ;
   - sections pliables (clic sur un titre) et bouton « tout replier » de l'en-tête ;
   - carte d'une rubrique : groupes repliés à l'arrivée, dépliés d'un clic, retrouvés tels quels au retour ;
   - lecture par niveaux (rubrique Recherche) : nœuds dépliés d'un clic, niveau de lecture, rappel du chemin ;
   - réglages d'affichage (4 thèmes, 4 polices de lecture), mémorisés sur l'appareil ;
   - tiroir mobile ouvert sur les grandes rubriques depuis l'accueil ; rubriques de l'accueil qui répondent au toucher ;
   - entrées du menu « à venir » (page pas encore créée) : sans lien ;
   - titre visé par un lien : maintenu à sa place pendant la mise en forme de la page.
   Le thème et la police mémorisés sont appliqués avant le premier affichage par
   overrides/main.html (classes sur <html>) ; ce fichier-ci gère les changements.
   ========================================================================= */
(function () {
  var racine = document.documentElement;

  var THEMES = [
    { v: 'light',    nom: 'Clair',          c: ['#f1edf8', '#e63946', '#0096a8', '#e87800', '#06a870'] },
    { v: 'dark',     nom: 'Sombre',         c: ['#0a0e17', '#ff6b9d', '#00e5a0', '#ffa63d', '#50b0ff'] },
    { v: 'cb-light', nom: 'Daltonien jour', c: ['#f1edf8', '#0072B2', '#E69F00', '#CC79A7', '#009E73'] },
    { v: 'cb-dark',  nom: 'Daltonien nuit', c: ['#0a0e17', '#56B4E9', '#E69F00', '#CC79A7', '#009E73'] }
  ];
  var POLICES = [
    { v: 'default',      nom: 'Libertinus Serif',      note: 'par défaut',  f: "'Libertinus Serif', serif" },
    { v: 'solway',       nom: 'Solway',                note: '',            f: "'Solway', serif" },
    { v: 'hyperlegible', nom: 'Atkinson Hyperlegible', note: 'malvoyance',  f: "'Atkinson Hyperlegible', sans-serif" },
    { v: 'opendyslexic', nom: 'OpenDyslexic',          note: 'dyslexie',    f: "'OpenDyslexic', sans-serif" }
  ];

  function lire(cle, defaut) {
    try { return localStorage.getItem(cle) || defaut; } catch (e) { return defaut; }
  }
  function ecrire(cle, valeur) {
    try { localStorage.setItem(cle, valeur); } catch (e) { /* stockage indisponible : réglage valable pour la page */ }
  }

  /* ---- thème et police (mêmes clés de mémorisation qu'avant) ---- */
  function appliquerTheme(t) {
    racine.classList.remove('theme-dark', 'theme-cb-light', 'theme-cb-dark');
    if (t && t !== 'light') racine.classList.add('theme-' + t);
    var meta = document.querySelector('meta[name="theme-color"]');      // cadre du navigateur mobile
    if (meta) meta.setAttribute('content', (t === 'dark' || t === 'cb-dark') ? '#0f1520' : '#f1edf8');
  }
  function appliquerPolice(f) {
    racine.classList.remove('font-solway', 'font-hyperlegible', 'font-opendyslexic');
    if (f && f !== 'default') racine.classList.add('font-' + f);
  }
  appliquerTheme(lire('themeChoice', 'light'));
  appliquerPolice(lire('fontChoice', 'default'));

  /* ---- marqueurs de page [p. N] ---- */
  function marqueursDePage(zone) {
    if (!zone) return;
    var marcheur = document.createTreeWalker(zone, NodeFilter.SHOW_TEXT, null, false);
    var noeuds = []; while (marcheur.nextNode()) noeuds.push(marcheur.currentNode);
    noeuds.forEach(function (noeud) {
      var parent = noeud.parentNode;
      if (!parent || (parent.classList && parent.classList.contains('page-marker'))) return;
      if (parent.closest && parent.closest('pre, code, script, style')) return;
      if (!/\[p\.\s[^\]]+\]/.test(noeud.textContent)) return;
      var fragment = document.createDocumentFragment();
      noeud.textContent.split(/(\[p\.\s[^\]]+\])/g).forEach(function (part) {
        if (/^\[p\.\s[^\]]+\]$/.test(part)) {
          var s = document.createElement('span'); s.className = 'page-marker'; s.textContent = part; fragment.appendChild(s);
        } else { fragment.appendChild(document.createTextNode(part)); }
      });
      parent.replaceChild(fragment, noeud);
    });
  }

  /* ---- sections pliables ---- */
  function sectionsPliables(zone) {
    if (!zone || zone.querySelector('.rp-portail')) return 0;       // l'accueil se lit d'un seul tenant
    var titres = Array.prototype.filter.call(zone.querySelectorAll('h2, h3, h4'), function (h) {
      return !(h.closest && h.closest('.rp-sommaire, .rp-depliant'));   // la carte d'une rubrique et la lecture par niveaux ont leurs propres plis
    });
    if (titres.length < 4) return 0;
    titres.forEach(function (h) {
      if (h.dataset.rpPli) return; h.dataset.rpPli = '1';
      h.classList.add('collapsible-heading', 'open');
      var niveau = parseInt(h.tagName.charAt(1), 10);
      var enveloppe = document.createElement('div'); enveloppe.className = 'collapsible-content';
      var frere = h.nextElementSibling;
      while (frere) {
        if (/^H[1-6]$/.test(frere.tagName) && parseInt(frere.tagName.charAt(1), 10) <= niveau) break;
        if (frere.classList.contains('footnote')) break;          // les notes restent visibles
        var suivant = frere.nextElementSibling; enveloppe.appendChild(frere); frere = suivant;
      }
      if (enveloppe.children.length) h.parentNode.insertBefore(enveloppe, h.nextSibling);
      h.addEventListener('click', function (e) {
        if (e.target.closest && e.target.closest('a')) return;    // un lien dans le titre reste un lien
        this.classList.toggle('open');
        var c = this.nextElementSibling;
        if (c && c.classList.contains('collapsible-content')) c.classList.toggle('collapsed');
      });
    });
    return titres.length;
  }

  /* une ancre visée dans une section repliée : on déplie ce qui la contient */
  function deplierVers(cible) {
    var n = cible, ouvert = false;
    var groupe = cible.closest && cible.closest('.rp-groupe');
    if (groupe && carteCourante && !groupe.classList.contains('is-ouvert')) { carteCourante.ouvrir(groupe); ouvert = true; }
    if (depliantCourant && depliantCourant.ouvrirVers(cible)) ouvert = true;
    while (n && n !== document.body) {
      if (n.classList && n.classList.contains('collapsible-content') && n.classList.contains('collapsed')) {
        n.classList.remove('collapsed');
        var t = n.previousElementSibling;
        if (t && t.classList.contains('collapsible-heading')) t.classList.add('open');
        ouvert = true;
      }
      n = n.parentNode;
    }
    return ouvert;
  }
  function suivreAncre() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (!id) return;
    var cible = document.getElementById(id);
    if (cible && deplierVers(cible)) { cible.scrollIntoView(); if (depliantCourant) depliantCourant.situer(); }
  }
  /* Un lien suivi dans la page même (table des matières, renvoi) vers un passage d'une lecture par niveaux :
     la navigation instantanée de Material recharge alors la page sous la même adresse. On rejoint le passage visé,
     comme à l'arrivée par un lien direct, au lieu de reprendre la position mémorisée. */
  var ancreSuivie = null;
  function rejoindreAncre() {
    var id = '';
    try { id = decodeURIComponent((location.hash || '').slice(1)); } catch (e) { return; }
    var cible = id ? document.getElementById(id) : null;
    if (!cible) return;
    deplierVers(cible);
    // le défilement peut ne rien déplacer (on y est déjà) : on redit alors soi-même où l'on est
    function caler() {
      if (!document.documentElement.contains(cible)) return;
      cible.scrollIntoView();
      if (depliantCourant) depliantCourant.situer();
    }
    caler();
    if (window.requestAnimationFrame) window.requestAnimationFrame(caler);
    setTimeout(caler, 150);
  }

  /* ---- la carte d'une rubrique ----
     La page d'une rubrique (Œuvres, Revues, Autres auteurs…) présente ses groupes repliés quand la
     liste est longue : on voit d'abord l'ensemble, un clic sur un groupe déplie ses textes.
     hooks/renouvier.py pose la structure et l'état de départ (classe « is-ouvert ») ; ici : le bouton de
     chaque titre, le bouton « Tout déplier », l'ouverture du groupe visé par un lien ou par la recherche
     dans la page, et la mémoire de ce qui était déplié quand on revient par « page précédente ». */
  var carteCourante = null;
  var retourVers = null;            // adresse rejointe par « page précédente » ou « page suivante »
  var premierAffichage = true;
  window.addEventListener('popstate', function () { retourVers = location.pathname; });

  function session(cle, valeur) {
    try {
      if (valeur === undefined) return JSON.parse(sessionStorage.getItem(cle) || 'null');
      if (valeur === null) sessionStorage.removeItem(cle); else sessionStorage.setItem(cle, JSON.stringify(valeur));
    } catch (e) { /* mémoire indisponible : l'état de départ fera l'affaire */ }
    return null;
  }

  function carte(zone) {
    var sommaire = zone && zone.querySelector('.rp-sommaire');
    var groupes = sommaire ? Array.prototype.slice.call(sommaire.querySelectorAll('.rp-groupe')) : [];
    // de retour sur la page, ou page rechargée : on la retrouve comme on l'a laissée
    var retour = retourVers === location.pathname;
    if (premierAffichage) {
      try {
        var arrivee = performance.getEntriesByType('navigation')[0];
        retour = !!arrivee && (arrivee.type === 'back_forward' || arrivee.type === 'reload');
      } catch (e) { retour = false; }
    }
    premierAffichage = false; retourVers = null;
    if (!groupes.length) return null;
    var cle = 'rp-carte:' + location.pathname;
    var memo = retour ? session(cle) : null;
    if (!Array.isArray(memo)) memo = null;
    if (!retour) session(cle, null);
    var tout = null;

    function titreDe(g) { return g.querySelector('.rp-groupe__titre'); }
    function estOuvert(g) { return g.classList.contains('is-ouvert'); }
    function poser(g, ouvert) {
      var b = g.querySelector('.rp-groupe__bouton'), corps = g.querySelector('.rp-groupe__corps');
      g.classList.toggle('is-ouvert', ouvert);
      if (b) b.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
      // « until-found » : replié, le texte reste trouvable par la recherche du navigateur, qui déplie alors le groupe
      if (corps) { if (ouvert) corps.removeAttribute('hidden'); else corps.setAttribute('hidden', 'until-found'); }
    }
    function toutOuvert() { return groupes.every(estOuvert); }
    function noter() {
      session(cle, groupes.filter(estOuvert).map(function (g) { var h = titreDe(g); return h ? h.id : ''; }));
      var ouvert = toutOuvert();
      if (tout) tout.textContent = ouvert ? 'Tout replier' : 'Tout déplier';
      var b = document.getElementById('rp-plier');
      if (b) etatPlier(b, !ouvert);
    }
    /* le groupe qu'on vient de déplier en bas de l'écran remonte, pour que sa liste se voie */
    function montrer(g) {
      var tete = g.querySelector('.rp-groupe__tete');
      if (!tete) return;
      var r = tete.getBoundingClientRect();
      if (r.bottom < window.innerHeight * 0.6) return;
      var marge = 3.5 * (parseFloat(getComputedStyle(racine).fontSize) || 20);
      var doux = !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
      try { window.scrollTo({ top: window.scrollY + r.top - marge, behavior: doux ? 'smooth' : 'auto' }); }
      catch (e) { window.scrollTo(0, window.scrollY + r.top - marge); }
    }
    function basculerTout(ouvrir) { groupes.forEach(function (g) { poser(g, ouvrir); }); noter(); }

    groupes.forEach(function (g) {
      var h = titreDe(g), tete = g.querySelector('.rp-groupe__tete'), corps = g.querySelector('.rp-groupe__corps');
      if (!h || !tete || !corps) return;
      if (!g.dataset.rpPret) {
        g.dataset.rpPret = '1';
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'rp-groupe__bouton';
        while (h.firstChild) b.appendChild(h.firstChild);
        h.appendChild(b);
        if (!corps.id) corps.id = h.id + '--textes';
        b.setAttribute('aria-controls', corps.id);
        tete.addEventListener('click', function (e) {
          if (e.target.closest && e.target.closest('a')) return;      // un lien dans la notice reste un lien
          var ouvrir = !estOuvert(g);
          poser(g, ouvrir); noter();
          if (ouvrir) {
            corps.classList.add('rp-vient');
            setTimeout(function () { corps.classList.remove('rp-vient'); }, 400);
            montrer(g);
          }
        });
        // sur iPhone et iPad, le fond « appuyé » (:active) ne s'affiche que si l'élément écoute le toucher
        try { tete.addEventListener('touchstart', function () {}, { passive: true }); } catch (e) { /* tant pis */ }
        // la recherche du navigateur (Ctrl+F) a trouvé un mot dans un groupe replié : il se déplie
        corps.addEventListener('beforematch', function () { poser(g, true); noter(); });
      }
      poser(g, memo ? memo.indexOf(h.id) !== -1 : estOuvert(g));
    });

    if (sommaire.classList.contains('rp-sommaire--replie')) {
      tout = sommaire.querySelector('.rp-sommaire__tout');
      if (!tout) {
        var entete = sommaire.querySelector('.rp-sommaire__entete');
        if (!entete) {
          entete = document.createElement('div'); entete.className = 'rp-sommaire__entete';
          sommaire.insertBefore(entete, sommaire.firstChild);
        }
        tout = document.createElement('button');
        tout.type = 'button'; tout.className = 'rp-sommaire__tout';
        entete.appendChild(tout);
        tout.addEventListener('click', function () { basculerTout(!toutOuvert()); });
      }
    }
    return {
      retrouvee: !!memo,            // la carte vient d'être remise dans l'état où on l'avait laissée
      toutOuvert: toutOuvert,
      basculerTout: basculerTout,
      ouvrir: function (g) { poser(g, true); noter(); },
      noter: noter
    };
  }

  /* ---- une lecture par niveaux ----
     Une œuvre dépliée par niveaux (rubrique Recherche) : hooks/renouvier.py range la page en arbre, chaque
     titre étant un nœud (sa tête, puis son corps). Ici : tout est replié à l'arrivée ; un clic sur une tête
     déplie son nœud ; la barre règle le niveau de lecture de toute la page (l'œuvre, les Essais, les
     parties…) et rappelle où l'on est ; un lien vers un titre, la recherche du navigateur ou la table des
     matières déplient ce qu'il faut ; de retour sur la page, on la retrouve comme on l'a laissée. */
  var depliantCourant = null, ecouteDepliant = null;
  function arriveeParRetour() {
    if (!premierAffichage) return retourVers === location.pathname;
    try {
      var arrivee = performance.getEntriesByType('navigation')[0];
      return !!arrivee && (arrivee.type === 'back_forward' || arrivee.type === 'reload');
    } catch (e) { return false; }
  }
  function depliant(zone, retour) {
    var boite = zone && zone.querySelector('.rp-depliant');
    if (!boite) return null;
    var tous = Array.prototype.slice.call(boite.querySelectorAll('.rp-dp__noeud'));
    var noeuds = tous.filter(function (n) { return !n.classList.contains('rp-dp__noeud--feuille'); });
    if (!noeuds.length) return null;
    var barre = boite.querySelector('.rp-dp__barre'), chemin = boite.querySelector('.rp-dp__chemin');
    var boutons = Array.prototype.slice.call(boite.querySelectorAll('.rp-dp__niveau'));
    var cle = 'rp-depliant:' + location.pathname;
    var memo = retour ? session(cle) : null;
    if (!Array.isArray(memo)) memo = null;
    if (!retour) session(cle, null);

    function rang(n) { var m = /rp-dp__noeud--r(\d)/.exec(n.className); return m ? parseInt(m[1], 10) : 2; }
    function tete(n) { return n.firstElementChild; }
    function titre(n) { var t = tete(n); return t ? t.querySelector('h2, h3, h4, h5, h6') : null; }
    function corps(n) { var c = n.children[1]; return c && c.classList.contains('rp-dp__corps') ? c : null; }
    function estOuvert(n) { return n.classList.contains('is-ouvert'); }
    function parent(n) { var p = n.parentNode; return p && p.closest ? p.closest('.rp-dp__noeud') : null; }
    function poser(n, ouvert) {
      var b = n.querySelector('.rp-dp__bouton'), c = corps(n);
      n.classList.toggle('is-ouvert', ouvert);
      if (b) b.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
      // « until-found » : replié, le texte reste trouvable par la recherche du navigateur, qui déplie alors le nœud
      if (c) { if (ouvert) c.removeAttribute('hidden'); else c.setAttribute('hidden', 'until-found'); }
    }
    /* le niveau de lecture : 0, tout est replié ; 1, les nœuds de premier rang sont dépliés ; etc. ;
       au dernier niveau, tout est déplié */
    var dernier = boutons.length - 1;
    function veut(n, niveau) { return niveau >= dernier || rang(n) - 1 <= niveau; }
    function niveauCourant() {
      for (var k = 0; k <= dernier; k++) {
        if (noeuds.every(function (n) { return estOuvert(n) === veut(n, k); })) return k;
      }
      return -1;
    }
    /* les nœuds dont la tête est à l'écran ou pourrait l'être : ceux dont tous les parents sont dépliés
       (un corps replié reste dans la page, pour la recherche du navigateur : on ne peut pas se fier à ses mesures) */
    var visibles = tous;
    function recenser() {
      visibles = tous.filter(function (n) {
        var p = n;
        while ((p = parent(p))) { if (!estOuvert(p)) return false; }
        return true;
      });
    }
    function noter() {
      recenser();
      session(cle, noeuds.filter(estOuvert).map(function (n) { var h = titre(n); return h ? h.id : ''; }));
      var k = niveauCourant();
      boutons.forEach(function (b, i) { b.setAttribute('aria-pressed', i === k ? 'true' : 'false'); });
      var b = document.getElementById('rp-plier');
      if (b) etatPlier(b, k === 0);
      situer();
    }
    function hautUtile() {
      var bas = barre ? barre.getBoundingClientRect().bottom : 0;
      return Math.max(bas, 0);
    }
    /* la hauteur où s'arrête le titre qu'on vient de viser (par un lien, la table des matières, le rappel du
       chemin) : la marge de défilement que rp.css donne aux titres. Un titre arrivé là, ou plus haut, est passé. */
    var arret = 0;
    function mesurerArret() {
      var h = titre(noeuds[0]);
      arret = h ? parseFloat(getComputedStyle(h).scrollMarginTop) || 0 : 0;
    }
    function seuilPasse() { return Math.max(hautUtile() + 4, arret + 2); }
    /* changer de niveau sans perdre sa place : le premier titre visible qui le restera garde sa hauteur à l'écran */
    function regler(niveau) {
      var seuil = hautUtile(), repere = null, y = 0;
      for (var i = 0; i < visibles.length && !repere; i++) {
        var n = visibles[i], t = tete(n);
        if (!t) continue;
        var r = t.getBoundingClientRect();
        if (r.bottom <= seuil) continue;
        if (r.top > window.innerHeight) break;
        var p = n, garde = n;
        while ((p = parent(p))) { if (!veut(p, niveau)) garde = p; }
        repere = tete(garde); y = garde === n ? r.top : seuil + 8;
      }
      noeuds.forEach(function (n) { poser(n, veut(n, niveau)); });
      noter();
      if (repere && boite.getBoundingClientRect().top < seuil) {
        var ecart = repere.getBoundingClientRect().top - y;
        if (Math.abs(ecart) > 1) { try { window.scrollBy({ top: ecart, behavior: 'instant' }); } catch (e) { window.scrollBy(0, ecart); } }
      }
    }
    /* le nœud qu'on vient de déplier en bas de l'écran remonte, pour que son contenu se voie */
    function montrer(n) {
      var t = tete(n);
      if (!t) return;
      var r = t.getBoundingClientRect();
      if (r.bottom < window.innerHeight * 0.6) return;
      var h = titre(n) || t;
      var haut = window.scrollY + h.getBoundingClientRect().top - Math.max(arret, hautUtile() + 6);
      var doux = !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
      try { window.scrollTo({ top: haut, behavior: doux ? 'smooth' : 'auto' }); }
      catch (e) { window.scrollTo(0, haut); }
    }
    function allerA(n) {
      var h = titre(n) || tete(n);
      if (!h) return;
      var haut = window.scrollY + h.getBoundingClientRect().top - Math.max(arret, hautUtile() + 6);
      try { window.scrollTo({ top: haut, behavior: 'instant' }); } catch (e) { window.scrollTo(0, haut); }
    }
    /* le rappel du chemin : le dernier titre passé sous la barre, et ceux qui le contiennent */
    var enCours = null, demande = false;
    function situer() {
      var seuil = seuilPasse(), courant = null;
      if (boite.getBoundingClientRect().top < seuil - 40) {
        for (var i = 0; i < visibles.length; i++) {
          var t = titre(visibles[i]) || tete(visibles[i]);
          if (!t) continue;
          if (t.getBoundingClientRect().top > seuil) break;
          courant = visibles[i];
        }
        // sorti par le bas du dernier nœud replié : c'est son parent déplié qui compte
        while (courant && !estOuvert(courant)) courant = parent(courant);
      }
      if (courant !== enCours) {
        enCours = courant;
        if (chemin) chemin.textContent = '';
        if (!chemin) { /* pas de rappel à tenir */ }
        else if (!courant) chemin.hidden = true;
        else {
          var etapes = [], p = courant;
          while (p) { etapes.unshift(p); p = parent(p); }
          etapes.forEach(function (n) {
            var h = titre(n), b = document.createElement('button');
            b.type = 'button'; b.className = 'rp-dp__etape'; b.setAttribute('data-rang', rang(n));
            b.textContent = (h && (h.getAttribute('data-court') || h.textContent)) || '';
            b.title = h ? h.textContent : '';
            b.addEventListener('click', function () { allerA(n); });
            chemin.appendChild(b);
          });
          chemin.hidden = false;
          chemin.scrollLeft = chemin.scrollWidth;      // trop long pour l'écran : on montre la fin, là où l'on est
        }
      }
      marquer();
    }
    /* ---- la table des matières de la page, et l'adresse ----
       Material situe chaque titre d'après sa position. Or un titre replié garde ici une position fictive (son
       texte reste dans la page pour la recherche du navigateur), et un titre visé par un lien s'arrête sous la
       barre des niveaux, plus bas que Material ne l'attend : la table marquerait une autre partie que celle qu'on
       lit, et l'adresse de la page (navigation.tracking) suivrait. Sur cette page, c'est donc ce script qui dit
       où l'on est : l'entrée en cours est le dernier titre visible passé sous la barre. Chaque lien de la table
       est remplacé par sa copie ; l'original, que Material continue de marquer et dont il tire l'adresse, reste
       hors de la page et porte l'ancre du passage en cours. */
    var tables = [], originaux = [], ancre = null, minuteur = null;
    var suiviAdresse = false;
    try {
      var reglages = JSON.parse((document.getElementById('__config') || {}).textContent || '{}');
      suiviAdresse = (reglages.features || []).indexOf('navigation.tracking') !== -1;
    } catch (e) { suiviAdresse = false; }
    Array.prototype.forEach.call(document.querySelectorAll('[data-md-component="toc"]'), function (composant) {
      var entrees = [];
      Array.prototype.forEach.call(composant.querySelectorAll('a.md-nav__link'), function (a) {
        var id = '';
        try { id = decodeURIComponent((a.hash || '').slice(1)); } catch (e) { return; }
        var cible = id ? document.getElementById(id) : null;
        if (!cible || !a.parentNode) return;
        var copie = a.cloneNode(true);
        copie.classList.remove('md-nav__link--passed'); copie.classList.remove('md-nav__link--active');
        a.parentNode.replaceChild(copie, a);
        originaux.push(a);
        var n = cible.closest ? cible.closest('.rp-dp__noeud') : null;
        if (n && !boite.contains(n)) n = null;
        entrees.push({ lien: copie, cible: cible, id: id, noeud: n, active: false });
      });
      if (entrees.length) tables.push(entrees);
    });
    function garderEnVue(a) {
      var c = a.closest ? a.closest('.md-sidebar__scrollwrap') : null;
      if (!c || !a.offsetHeight) return;
      var r = a.getBoundingClientRect(), k = c.getBoundingClientRect();
      if (r.top >= k.top + 8 && r.bottom <= k.bottom - 8) return;
      var haut = c.scrollTop + (r.top - k.top) - k.height / 2;
      try { c.scrollTo({ top: haut }); } catch (e) { c.scrollTop = haut; }
    }
    function marquer() {
      if (!tables.length) return;
      var seuil = seuilPasse();
      var auBout = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2;
      var hors = '', hc = enCours ? titre(enCours) : null, visee = location.hash.slice(1);
      try { visee = decodeURIComponent(visee); } catch (e) { /* laissée telle quelle */ }
      tables.forEach(function (entrees) {
        var actif = -1, p = enCours, i;
        // dans la lecture par niveaux : l'entrée du nœud en cours, ou de celui qui le contient
        while (p && actif < 0) {
          for (i = 0; i < entrees.length; i++) { if (entrees[i].noeud === p) { actif = i; break; } }
          p = parent(p);
        }
        // hors d'elle : le dernier titre passé sous la barre. Tout en bas de la page, un titre final ne peut plus
        // monter jusque-là : il est en cours si c'est lui qu'on a visé, ou si l'on a dépassé le titre qu'on lisait
        entrees.forEach(function (e, k) {
          if (e.noeud) return;
          var passe = e.cible.getBoundingClientRect().top <= seuil + 24;
          if (!passe && auBout) passe = e.id === visee || (visee !== (hc ? hc.id : '') && (!hc || hc.getBoundingClientRect().top < arret - 3));
          if (passe && (k > actif || !enCours)) actif = k;
        });
        entrees.forEach(function (e, k) {
          var passe = actif >= 0 && k <= actif, enCe = k === actif;
          if (e.lien.classList.contains('md-nav__link--passed') !== passe) e.lien.classList.toggle('md-nav__link--passed', passe);
          if (e.lien.classList.contains('md-nav__link--active') !== enCe) e.lien.classList.toggle('md-nav__link--active', enCe);
          if (enCe && !e.active) garderEnVue(e.lien);
          e.active = enCe;
        });
        if (actif >= 0 && !entrees[actif].noeud) hors = entrees[actif].id;        // un titre placé hors de la lecture par niveaux
      });
      var voulue = hors || (hc ? hc.id : '');
      if (voulue !== ancre) {
        ancre = voulue;
        originaux.forEach(function (a) { a.setAttribute('href', '#' + ancre); });
      }
    }
    /* l'adresse suit la lecture, comme sur les autres pages : l'ancre est celle du passage en cours */
    function adresse() {
      minuteur = null;
      if (!suiviAdresse || ancre === null || !document.documentElement.contains(boite)) return;
      var actuelle = location.hash.slice(1);
      try { actuelle = decodeURIComponent(actuelle); } catch (e) { /* laissée telle quelle */ }
      if (actuelle === ancre) return;
      try {
        var u = new URL(location.href);
        u.hash = ancre;
        history.replaceState(history.state, '', u);
      } catch (e) { /* tant pis */ }
    }
    function auDefilement(e) {
      if (suiviAdresse) { if (minuteur) clearTimeout(minuteur); minuteur = setTimeout(adresse, 320); }
      if (e && e.type === 'resize') arret = -1;                // la marge peut changer avec la largeur
      if (demande) return;
      demande = true;
      requestAnimationFrame(function () {
        demande = false;
        if (!document.documentElement.contains(boite)) return;
        if (arret < 0) mesurerArret();
        situer();
      });
    }

    noeuds.forEach(function (n) {
      var h = titre(n), t = tete(n), c = corps(n);
      if (!h || !t || !c) return;
      if (!n.dataset.rpPret) {
        n.dataset.rpPret = '1';
        var b = document.createElement('button');
        b.type = 'button'; b.className = 'rp-dp__bouton';
        while (h.firstChild) b.appendChild(h.firstChild);
        h.appendChild(b);
        if (!c.id) c.id = h.id + '--contenu';
        b.setAttribute('aria-controls', c.id);
        t.addEventListener('click', function (e) {
          if (e.target.closest && e.target.closest('a')) return;      // un lien dans la tête reste un lien
          var ouvrir = !estOuvert(n);
          poser(n, ouvrir); noter();
          if (ouvrir) {
            c.classList.add('rp-vient');
            setTimeout(function () { c.classList.remove('rp-vient'); }, 400);
            montrer(n);
          }
        });
        try { t.addEventListener('touchstart', function () {}, { passive: true }); } catch (e) { /* tant pis */ }
        c.addEventListener('beforematch', function () { poser(n, true); noter(); });
      }
      poser(n, memo ? memo.indexOf(h.id) !== -1 : false);
    });
    boutons.forEach(function (b, i) {
      if (b.dataset.rpPret) return; b.dataset.rpPret = '1';
      b.addEventListener('click', function () { regler(i); });
    });
    // une seule écoute du défilement, celle de la page affichée (la navigation instantanée remplace le contenu)
    if (ecouteDepliant) { window.removeEventListener('scroll', ecouteDepliant); window.removeEventListener('resize', ecouteDepliant); }
    ecouteDepliant = auDefilement;
    window.addEventListener('scroll', auDefilement, { passive: true });
    window.addEventListener('resize', auDefilement);
    mesurerArret();
    noter();
    // la page retrouve parfois sa hauteur de défilement juste après : on se situe de nouveau à l'image suivante
    requestAnimationFrame(function () { if (document.documentElement.contains(boite)) situer(); });
    return {
      retrouve: !!memo,
      toutReplie: function () { return niveauCourant() === 0; },
      regler: regler,
      situer: function () { if (document.documentElement.contains(boite)) situer(); },
      dernier: dernier,
      /* une ancre visée dans un nœud replié : on déplie ce qui la contient, et le nœud lui-même si c'est son titre */
      ouvrirVers: function (cible) {
        var n = cible.closest ? cible.closest('.rp-dp__noeud') : null, fait = false;
        if (!n || !boite.contains(n)) return false;
        var propre = titre(n) === cible || (titre(n) && titre(n).contains(cible));
        var p = propre ? n : (cible.closest('.rp-dp__corps') ? n : parent(n));
        while (p) {
          if (corps(p) && !estOuvert(p)) { poser(p, true); fait = true; }
          p = parent(p);
        }
        if (fait) noter();
        return fait;
      }
    };
  }

  /* ---- bouton « replier / déplier toutes les sections » de l'en-tête ---- */
  function boutonPlier(nombre) {
    var b = document.getElementById('rp-plier');
    if (!b) return;
    b.hidden = !nombre && !carteCourante && !depliantCourant;
    etatPlier(b, carteCourante ? !carteCourante.toutOuvert() : depliantCourant ? depliantCourant.toutReplie() : false);
    if (b.dataset.rpPret) return; b.dataset.rpPret = '1';
    b.addEventListener('click', function () {
      var zone = document.querySelector('.md-content');
      if (!zone) return;
      var replier = b.getAttribute('aria-pressed') !== 'true';
      zone.querySelectorAll('.collapsible-content').forEach(function (s) { s.classList.toggle('collapsed', replier); });
      zone.querySelectorAll('.collapsible-heading').forEach(function (h) { h.classList.toggle('open', !replier); });
      etatPlier(b, replier);
      if (carteCourante) carteCourante.basculerTout(!replier);
      if (depliantCourant) depliantCourant.regler(replier ? 0 : depliantCourant.dernier);
      if (replier) window.scrollTo(0, 0);
    });
  }
  function etatPlier(b, replie) {
    var texte = replie ? 'Déplier toutes les sections' : 'Replier toutes les sections';
    b.setAttribute('aria-pressed', replie ? 'true' : 'false');
    b.setAttribute('title', texte); b.setAttribute('aria-label', texte);
  }

  /* ---- réglages ---- */
  function reglages() {
    var bouton = document.getElementById('rp-reglages-bouton');
    if (!bouton || document.getElementById('rp-reglages')) return;
    var fond = document.createElement('div'); fond.id = 'rp-reglages-fond';
    var panneau = document.createElement('div'); panneau.id = 'rp-reglages';
    panneau.setAttribute('role', 'dialog'); panneau.setAttribute('aria-label', "Réglages d'affichage");

    var html = '<fieldset><legend>Apparence</legend><div class="rp-themes">';
    THEMES.forEach(function (t) {
      html += '<label class="rp-choix"><input type="radio" name="rp-theme" value="' + t.v + '">' +
        '<span class="rp-apercu" style="background:' + t.c[0] + '">' +
        '<i style="background:' + t.c[1] + '"></i><i style="background:' + t.c[2] + '"></i>' +
        '<i style="background:' + t.c[3] + '"></i><i style="background:' + t.c[4] + '"></i></span>' +
        '<span>' + t.nom + '</span></label>';
    });
    html += '</div></fieldset><fieldset><legend>Police de lecture</legend><div class="rp-polices">';
    POLICES.forEach(function (p) {
      html += '<label class="rp-choix"><input type="radio" name="rp-police" value="' + p.v + '">' +
        '<span style="font-family:' + p.f + '">' + p.nom + '</span>' +
        (p.note ? '<small>' + p.note + '</small>' : '') + '</label>';
    });
    html += '</div></fieldset>';
    panneau.innerHTML = html;
    document.body.appendChild(fond); document.body.appendChild(panneau);

    function cocher(nom, valeur) {
      var champ = panneau.querySelector('input[name="' + nom + '"][value="' + valeur + '"]') ||
                  panneau.querySelector('input[name="' + nom + '"]');
      if (champ) champ.checked = true;
    }
    cocher('rp-theme', lire('themeChoice', 'light'));
    cocher('rp-police', lire('fontChoice', 'default'));

    function ouvrir(oui) {
      panneau.classList.toggle('ouvert', oui); fond.classList.toggle('ouvert', oui);
      bouton.setAttribute('aria-expanded', oui ? 'true' : 'false');
      if (oui) { var c = panneau.querySelector('input:checked'); if (c) c.focus(); }
    }
    bouton.addEventListener('click', function (e) { e.stopPropagation(); ouvrir(!panneau.classList.contains('ouvert')); });
    fond.addEventListener('click', function () { ouvrir(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panneau.classList.contains('ouvert')) { ouvrir(false); bouton.focus(); }
    });
    panneau.addEventListener('change', function (e) {
      var c = e.target;
      if (c.name === 'rp-theme') { ecrire('themeChoice', c.value); appliquerTheme(c.value); }
      if (c.name === 'rp-police') { ecrire('fontChoice', c.value); appliquerPolice(c.value); }
    });
  }

  /* ---- tiroir mobile : sur l'accueil, ouvrir sur les grandes rubriques ----
     Material « zoome » le tiroir sur la rubrique de la page courante. Sur
     l'accueil (qui vit dans la rubrique « Accueil »), on n'y voyait donc que
     Contribuer et Licence. On remonte d'un cran, mais UNIQUEMENT à l'ouverture
     du tiroir et sur l'accueil : ailleurs, le tiroir garde son rôle (le menu
     de la rubrique où l'on se trouve). */
  function tiroirAccueil() {
    var tiroir = document.getElementById('__drawer');
    if (!tiroir || tiroir.dataset.rpAccueil) return;
    tiroir.dataset.rpAccueil = '1';
    tiroir.addEventListener('change', function () {
      if (!this.checked) return;
      if (!document.querySelector('.rp-portail')) return;           // seulement sur l'accueil
      var nav = document.querySelector('.md-nav--primary');
      if (!nav) return;
      nav.querySelectorAll('.md-nav__toggle').forEach(function (t) { t.checked = false; });
    });
  }

  /* ---- accueil : les rubriques ----
     Sur iPhone et iPad, le fond « appuyé » d'un lien (:active) ne s'affiche que si l'élément écoute le
     toucher : sans cela, toucher une rubrique ne donnerait aucun retour avant le changement de page. */
  function rubriquesAccueil(zone) {
    if (!zone) return;
    Array.prototype.forEach.call(zone.querySelectorAll('.rp-portail .rp-carte'), function (a) {
      if (a.dataset.rpPret) return; a.dataset.rpPret = '1';
      try { a.addEventListener('touchstart', function () {}, { passive: true }); } catch (e) { /* tant pis */ }
    });
  }

  /* ---- entrées du menu dont la page n'existe pas encore ----
     mkdocs.yml annonce quelques textes dont le fichier manque : MkDocs en fait un lien vers
     « x.md », qui ne mène nulle part. Le menu les montre (mention « à venir », posée par
     hooks/renouvier.py) ; on leur retire ici leur lien. */
  function entreesAVenir() {
    document.querySelectorAll('a.md-nav__link[href$=".md"]').forEach(function (a) {
      if (a.origin && a.origin !== location.origin) return;       // lien vers un autre site : on n'y touche pas
      a.removeAttribute('href');
      a.setAttribute('aria-disabled', 'true');
      a.classList.add('rp-a-venir');
    });
  }

  /* ---- page calée sur un titre (lien vers une ancre) ----
     La mise en forme des marqueurs de page et des sections pliables change un peu la hauteur du
     texte : sur un long volume, le titre visé descendait de plusieurs centaines de pixels juste
     après l'arrivée, et la table des matières marquait une autre section. On note où est ce titre
     avant la mise en forme et on l'y remet après. On ne touche à rien quand la page n'est pas
     calée sur lui (retour en arrière : le lecteur retrouve l'endroit exact où il était). */
  function repereAncre() {
    var el = null, id = '';
    try { id = decodeURIComponent((location.hash || '').slice(1)); } catch (e) { return null; }
    if (id) el = document.getElementById(id);
    if (!el) return null;
    var marge = parseFloat(getComputedStyle(el).scrollMarginTop) || 0;
    var haut = el.getBoundingClientRect().top;
    return (marge > 0 && Math.abs(haut - marge) <= 4) ? { el: el, haut: haut } : null;
  }
  function recaler(repere) {
    if (!repere || !document.documentElement.contains(repere.el)) return;
    var ecart = repere.el.getBoundingClientRect().top - repere.haut;
    if (Math.abs(ecart) <= 1) return;
    try { window.scrollBy({ top: ecart, behavior: 'instant' }); } catch (e) { window.scrollBy(0, ecart); }
  }

  function init() {
    var contenu = document.querySelector('.md-content');
    reglages();
    entreesAVenir();
    var repere = repereAncre();
    marqueursDePage(contenu);
    var pliables = sectionsPliables(contenu);
    var retour = arriveeParRetour();
    try { carteCourante = carte(contenu); }
    catch (e) { carteCourante = null; racine.classList.remove('rp-js'); }   // en cas d'imprévu : tout reste déplié
    try { depliantCourant = depliant(contenu, retour); }
    catch (e) { depliantCourant = null; racine.classList.remove('rp-js'); }
    premierAffichage = false; retourVers = null;
    boutonPlier(pliables);
    if (carteCourante) carteCourante.noter();
    recaler(repere);
    tiroirAccueil();
    rubriquesAccueil(contenu);
    // De retour sur une carte, on la retrouve telle quelle : l'adresse peut porter l'ancre de la section
    // où l'on s'était arrêté (Material la tient à jour au fil du défilement), ce n'est pas un lien suivi.
    var parLien = !!ancreSuivie && ancreSuivie.hash === location.hash && Date.now() - ancreSuivie.quand < 2000;
    ancreSuivie = null;
    if (parLien && depliantCourant) rejoindreAncre();
    else if (!(carteCourante && carteCourante.retrouvee) && !(depliantCourant && depliantCourant.retrouve)) suivreAncre();
  }
  window.addEventListener('hashchange', function () {
    ancreSuivie = { hash: location.hash, quand: Date.now() };
    suivreAncre();
  });

  // navigation instantanée de Material si elle est là, sinon chargement classique
  if (window.document$ && typeof window.document$.subscribe === 'function') {
    window.document$.subscribe(function () { init(); });
  } else if (document.readyState !== 'loading') {
    init();
  } else {
    document.addEventListener('DOMContentLoaded', init);
  }
  window.rpPret = true;      // overrides/main.html s'en assure : sans ce fichier, rien ne reste replié
})();
