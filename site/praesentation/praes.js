/* Z'sammkommen – Präsentation: Steuerung (klassisches Skript, kein Framework, läuft per file://).
   Weiter: → ↓ Leertaste Enter Bild-ab, Klick/Tippen · Zurück: ← ↑ Bild-auf Rücktaste · Pos1/Ende
   F = Vollbild · Ü (oder O / Esc) = Folienübersicht */
(function () {
  'use strict';
  var root = document.documentElement;
  var body = document.body;
  var folien = Array.prototype.slice.call(document.querySelectorAll('.folie'));
  var zaehler = document.getElementById('zaehler');
  var fort = document.getElementById('fort');
  var akt = 0;

  function skalieren() {
    var w = window.innerWidth, h = window.innerHeight;
    root.style.setProperty('--s', String(Math.min(w / 1920, h / 1080)));
    var spalten = 4, luecke = 24;
    root.style.setProperty('--su', String(Math.max(0.08, (w - 60 - (spalten - 1) * luecke) / spalten / 1920)));
  }

  function zeige(n, ohneHash) {
    akt = Math.max(0, Math.min(folien.length - 1, n));
    for (var i = 0; i < folien.length; i++) {
      if (i === akt) { folien[i].classList.add('aktiv'); } else { folien[i].classList.remove('aktiv'); }
    }
    if (zaehler) { zaehler.textContent = (akt + 1) + ' / ' + folien.length; }
    if (fort) { fort.style.width = ((akt + 1) / folien.length * 100) + '%'; }
    if (!ohneHash) {
      try { history.replaceState(null, '', '#' + (akt + 1)); } catch (e) { location.hash = String(akt + 1); }
    }
  }
  function weiter() { zeige(akt + 1); }
  function zurueck() { zeige(akt - 1); }

  function uebersicht(an) {
    var ist = body.classList.contains('uebersicht');
    if (an === undefined) { an = !ist; }
    if (an) {
      body.classList.add('uebersicht');
      if (folien[akt].scrollIntoView) { folien[akt].scrollIntoView({ block: 'center' }); }
    } else {
      body.classList.remove('uebersicht');
      window.scrollTo(0, 0);
    }
  }

  function vollbild() {
    var d = document, el = d.documentElement;
    var ist = d.fullscreenElement || d.webkitFullscreenElement;
    if (ist) {
      (d.exitFullscreen || d.webkitExitFullscreen).call(d);
    } else {
      var f = el.requestFullscreen || el.webkitRequestFullscreen;
      if (f) { try { var p = f.call(el); if (p && p.catch) { p.catch(function () {}); } } catch (e) {} }
    }
  }

  document.addEventListener('keydown', function (e) {
    if (e.ctrlKey || e.metaKey || e.altKey) { return; }
    var k = e.key;
    var inUeb = body.classList.contains('uebersicht');
    if (k === 'ü' || k === 'Ü' || k === 'o' || k === 'O') { uebersicht(); e.preventDefault(); return; }
    if (k === 'Escape') { if (inUeb) { uebersicht(false); } else if (!document.fullscreenElement) { uebersicht(true); } return; }
    if (k === 'f' || k === 'F') { vollbild(); e.preventDefault(); return; }
    var aufLink = e.target && e.target.closest && e.target.closest('a,button');
    if (k === 'Enter' || k === ' ' || k === 'Spacebar') {
      if (aufLink) { return; }
      if (inUeb) { uebersicht(false); } else { weiter(); }
      e.preventDefault(); return;
    }
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown') { weiter(); e.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { zurueck(); e.preventDefault(); }
    else if (k === 'Home') { zeige(0); e.preventDefault(); }
    else if (k === 'End') { zeige(folien.length - 1); e.preventDefault(); }
    if (inUeb && folien[akt].scrollIntoView) { folien[akt].scrollIntoView({ block: 'nearest' }); }
  });

  /* Klick/Tippen: weiter (linkes Fünftel: zurück); in der Übersicht: Folie wählen */
  document.querySelector('.buehne').addEventListener('click', function (e) {
    var ziel = e.target;
    if (body.classList.contains('uebersicht')) {
      var f = ziel.closest ? ziel.closest('.folie') : null;
      if (f) { e.preventDefault(); zeige(folien.indexOf(f)); uebersicht(false); }
      return;
    }
    if (ziel.closest && ziel.closest('a,button')) { return; }
    if (e.clientX < window.innerWidth * 0.2) { zurueck(); } else { weiter(); }
  });

  /* Wischen am Touch-Gerät */
  var tx = null;
  document.addEventListener('touchstart', function (e) { tx = e.touches.length === 1 ? e.touches[0].clientX : null; }, { passive: true });
  document.addEventListener('touchend', function (e) {
    if (tx === null || body.classList.contains('uebersicht')) { return; }
    var dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 60) { if (dx < 0) { weiter(); } else { zurueck(); } e.preventDefault(); }
  });

  function knopf(id, fn) {
    var el = document.getElementById(id);
    if (el) { el.addEventListener('click', function (e) { e.stopPropagation(); fn(); el.blur(); }); }
  }
  knopf('k-zurueck', zurueck);
  knopf('k-weiter', weiter);
  knopf('k-ueber', function () { uebersicht(); });
  knopf('k-voll', vollbild);
  knopf('k-druck', function () { window.print(); });

  window.addEventListener('resize', skalieren);
  window.addEventListener('hashchange', function () {
    var n = parseInt(location.hash.replace('#', ''), 10);
    if (n && n - 1 !== akt) { zeige(n - 1, true); }
  });

  skalieren();
  var start = parseInt(location.hash.replace('#', ''), 10);
  zeige(start ? start - 1 : 0, true);
})();
