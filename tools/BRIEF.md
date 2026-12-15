# Gemeinsames Briefing „Z'sammkommen“ (für alle Grafik-Agenten)

Schulprojekt (Berufsschule, Fach Verkaufsförderung/Werbung): Konzept einer Genuss-Messe.
- Event: **Z'sammkommen** – Slogan **„4 Höfe. 20 Schätze. 1 Tisch.“** – Samstag, 23. Oktober 2027, 10–17 Uhr, Seifenfabrik Graz. Anlass: Allerheiligen (ruhiger Feiertag: Herbst, Tradition, Familie; KEINE Party-Optik, keine Friedhofs-Optik).
- Veranstalter: ein Lebensmittel-Einzelhändler mit 4 FIKTIVEN steirischen Produzenten (keine echten Marken, keine echten Logos/Gütesiegel kopieren):
  1. **Backhof Kornblum** (Bäckerei) – Weizengold #C8922E – Allerheiligenstriezel, Nuss-Striezel, Mini-Striezel (4 Stk), Allerseelenwecken, Kürbiskernbrot
  2. **Kernhof Sulmtal** (Kürbishof) – Kernölgrün #2F4A2B – Steirisches Kürbiskernöl 0,5 l, Kürbiskerne geröstet & gesalzen, Kürbiskern-Pesto, Kürbiskern-Krokant, Kürbis-Chutney
  3. **Obsthof Apfelleiten** (Obsthof) – Apfelrot #A8322B – Schilcher-Sturm, Steirischer Apfelmost, Naturtrüber Apfelsaft, Apfelchips, Apfel-Balsamessig
  4. **Almgrund Hofkäserei & Selcherei** – Holzbraun #6B4428 – Bergkäse, Steirerkas, Hausgeselchter Bauernspeck, Hirschsalami, Wildpastete
- Grundfarben: Creme #F6EFE2, Papier #FBF7EE, Leinen #E9DFCB, Dunkelbraun (Text) #2E2118. Tokens: `site/assets/brand.css`.
- Schriften (nur diese): Fraunces (Display, auch kursiv), Caveat (Handschrift-Akzent), Source Sans 3 (Text). In HTML einbinden über `site/assets/fonts.css` (Base64 eingebettet).
- Stil: hochwertig, handwerklich, modern-reduziert (wie gute Feinkost-/Manufaktur-Marken). Flächige Vektor-Illustration, klare Formen, wenig Farben, viel Freiraum. Marketingtechnisch top: aus 5 m erkennbar, auch klein (20 mm) lesbar.

## Technische Pflichtregeln
- Alles muss **lokal per Doppelklick (file://) und ohne Internet** auf einem Schul-PC laufen: keine CDNs, keine externen URLs, keine Web-Requests, nur relative Pfade.
- **SVG-Dateien: jeder Text als Pfad (Outlines), kein `<text>`, kein `font-family`, keine externen Referenzen.** Dafür: `python3 tools/text2path.py FONT WEIGHT SIZE "Text" [letterspacing]` (FONT: Fraunces | Fraunces-Italic | Caveat | SourceSans3) → gibt `WIDTH` und `<path d=…/>` mit Grundlinie y=0, Start x=0; per `<g transform="translate(x,y)" fill="…">` platzieren (WIDTH zum Zentrieren nutzen).
- SVG sauber: `viewBox`, kein fixes width/height nötig, keine Raster-Bilder, keine Filter, die in alten Browsern brechen.
- Deutsch (Österreich), echte Umlaute und ß.
- Nur im zugewiesenen Ordner schreiben. Kein git commit/push. Nichts unter /mnt schreiben.
- **Selbst prüfen:** Ergebnis mit Playwright rendern (`require('playwright')`, `chromium.launch()` ohne Optionen, NICHT installieren; Skripte unter /tmp ablegen), PNG mit dem Read-Tool ansehen und so lange verbessern, bis es professionell aussieht (Zentrierung, Abstände, Lesbarkeit, nichts abgeschnitten).
