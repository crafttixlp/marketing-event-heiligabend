/* Event-Seite Z'sammkommen – kleines klassisches Skript (kein Modul, läuft per file://). */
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

  // Fehlende Bilder (Produkte, Raumplan): sauberer Platzhalter statt Bruchsymbol.
  // Das onerror-Attribut im HTML erledigt den Normalfall; hier der Fall,
  // dass der Fehler schon vor dem Skript passiert ist.
  var bilder = document.querySelectorAll('.schatz__bild img, .plan__bild img');
  for (var i = 0; i < bilder.length; i++) {
    var img = bilder[i];
    if (img.complete && img.naturalWidth === 0 && !/\bfehlt\b/.test(img.parentNode.className)) {
      img.parentNode.className += ' fehlt';
    }
  }

  // Tage bis zur Messe (23. Oktober 2027, 10 Uhr)
  var zahl = document.getElementById('tage-zahl');
  if (zahl) {
    var feld = zahl.parentNode;
    var tage = Math.ceil((new Date(2027, 9, 23, 10, 0, 0).getTime() - Date.now()) / 86400000);
    if (tage > 1) {
      zahl.textContent = String(tage);
      feld.className += ' ist-da';
    } else if (tage === 1 || tage === 0) {
      feld.innerHTML = tage === 1 ? '<span>schon</span><b>morgen</b>' : '<span>es ist</span><b>heute</b>';
      feld.className += ' ist-da tage--wort';
    }
  }

  // Formular ist eine Attrappe: nichts senden, nur den Hinweis hervorheben
  var formular = document.getElementById('vorbestellung');
  var hinweis = document.getElementById('formular-hinweis');
  if (formular && hinweis) {
    formular.addEventListener('submit', function (e) {
      e.preventDefault();
      hinweis.innerHTML = '<b>Danke fürs Ausprobieren!</b> Dieses Formular ist ein Muster – es wurde nichts gesendet. Vorbestellung am Messetag an der Kassa.';
      hinweis.className = 'formular__hinweis ist-aktiv';
    });
  }
})();
