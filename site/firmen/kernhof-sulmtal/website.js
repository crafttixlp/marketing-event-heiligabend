/* Firmen-Website – kleines klassisches Skript (kein Modul, läuft per file://). */
(function () {
  'use strict';

  // Mobiles Menü auf- und zuklappen
  var knopf = document.querySelector('.menue-knopf');
  var nav = document.getElementById('hauptnavigation');
  if (knopf && nav) {
    knopf.addEventListener('click', function () {
      var offen = nav.classList.toggle('ist-offen');
      knopf.setAttribute('aria-expanded', offen ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        nav.classList.remove('ist-offen');
        knopf.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Fehlt ein Produktbild, bleibt die Bildbox als sauberer Platzhalter stehen
  var bilder = document.querySelectorAll('.bildbox img');
  function fehlt(img) { img.parentNode.classList.add('bildbox--leer'); }
  for (var i = 0; i < bilder.length; i++) {
    (function (img) {
      if (img.complete && img.naturalWidth === 0 && img.getAttribute('loading') !== 'lazy') { fehlt(img); }
      img.addEventListener('error', function () { fehlt(img); });
    })(bilder[i]);
  }
})();
