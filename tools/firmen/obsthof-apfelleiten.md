# Obsthof Apfelleiten – verbindliche Firmen- und Produktdaten (fiktiv)

Ordner: `site/firmen/obsthof-apfelleiten/`. Logos vorhanden: `logo.svg`, `logo-negativ.svg`, `signet.svg`, `signet-negativ.svg`. Farbe Apfelrot #A8322B, Akzent Blattgrün #5E7A34, Dunkelbraun #2E2118, Creme #F6EFE2.
Firma: Obstbau-Familie am Hang seit 1962, Leitenweg 12, 8182 Puch bei Weiz (fiktiv), gegründet 1962, Obstbaumeisterin Anna Leitner. Unterzeile (laut Logo) „Most · Saft · Sturm vom Hang“. Claim: „Vom Hang ins Glas.“ Kontakt (fiktiv): servus@apfelleiten.example, Tel. 03177 / 555 19 62.
Beim Event „Z'sammkommen“ (Sa 23.10.2027, 10–17 Uhr, Seifenfabrik Graz): Stand 3, Programmpunkt 15:00 „Käse & Most“ – Verkostung gemeinsam mit Almgrund Hofkäserei & Selcherei.

## Feste Dateipfade (Vertrag zwischen den Agenten)
Pro Produkt Ordner `produkte/<slug>/` mit:
- `etikett.svg` – flaches Etikett (viewBox 0 0 1200 380, dreiteilig: Siegel | Schauseite | Zutaten)
- `verpackung.svg` – Produkt in Verpackung, **viewBox 0 0 800 800, transparenter Hintergrund, Produkt mittig mit ca. 40 px Rand**
- `datenblatt.html` – Produktdatenblatt A4
Übersicht aller Etiketten/Verpackungen/Siegel: `produkte/uebersicht.html`.
Firmenebene: `index.html` (Website), `plakat.html` (Firmenplakat A3 hoch), `regal.svg` (Regalansicht im Geschäft).

## Eigene Siegel (selbst gezeichnet, KEINE echten Gütesiegel nachbauen) – `siegel/*.svg`, viewBox 0 0 300 300
- `siegel/bio.svg` – „Bio – kontrolliert biologisch“ (nur Apfelsaft und Apfelchips)
- `siegel/steiermark.svg` – „Aus der Steiermark – Obst vom eigenen Hang“ (alle)
- `siegel/direktsaft.svg` – „100 % Direktsaft – ohne Zuckerzusatz“ (nur Apfelsaft)

## Produkte
| slug | Name | Inhalt | Preis | Bio | Verpackung |
|---|---|---|---|---|---|
| schilcher-sturm | Schilcher-Sturm | 1 l | € 6,90 | nein | Glasflasche mit losem Gärverschluss, Etikett, Hinweis „aufrecht lagern“ |
| apfelmost | Steirischer Apfelmost | 0,75 l | € 5,50 | nein | grüne Glasflasche, 6,5 % vol. |
| apfelsaft | Naturtrüber Apfelsaft | 1 l | € 3,40 | **ja** | Glasflasche (Mehrweg-Optik), Bio-Siegel + Direktsaft-Siegel |
| apfelchips | Apfelchips | 80 g | € 3,90 | **ja** | Standbodenbeutel mit Sichtfenster, Bio-Siegel |
| apfel-balsamessig | Apfel-Balsamessig | 250 ml | € 8,90 | nein | schlanke Flasche mit Korken |

Akzentfarben je Produkt (Etikett-Streifen): Sturm Schilcher-Rosé #C9566B, Most Blattgrün #5E7A34, Saft Apfelgold #C8922E, Chips Apfelrot #A8322B, Essig Dunkelbordeaux #5A1F24.

Details:
1. **Schilcher-Sturm** – teilweise gegorener Traubenmost aus der Blauen Wildbacher Traube vom eigenen Hang; zwiebelschalen-rosa, trüb, prickelnd, süß-säuerlich. Nur im Herbst erhältlich. Zutaten: teilweise gegorener Traubenmost (Blauer Wildbacher). Allergene: **enthält Sulfite**. Alkohol: **ca. 4–6 % vol. (gärt weiter, vorhandener Alkohol mind. 1 % vol.)**. Abgabe **erst ab 16 Jahren**. Haltbarkeit: gekühlt ca. 10 Tage ab Abfüllung, rasch verbrauchen. Lagerung: gekühlt (4–8 °C), **immer aufrecht lagern und transportieren – Flasche ist nicht dicht verschlossen (Gärverschluss), nicht schütteln, nicht fest verschließen**. Nährwerte je 100 ml: 270 kJ / 65 kcal, Fett 0 g (ges. 0 g), Kohlenhydrate 9,0 g (Zucker 9,0 g), Eiweiß 0,2 g, Salz 0 g. Tipp: gut gekühlt zu gebratenen Maroni und zur Brettljause.
2. **Steirischer Apfelmost** – trocken ausgebauter Obstwein aus alten Streuobstsorten (Kronprinz Rudolf, Maschanzker, Bohnapfel), fruchtig-herb, feinperlig. Zutaten: Apfelwein aus steirischen Äpfeln, Antioxidationsmittel: Schwefeldioxid. Allergene: **enthält Sulfite**. Alkohol: **6,5 % vol.** Abgabe **erst ab 16 Jahren**. Haltbarkeit: ungeöffnet 18 Monate, geöffnet gekühlt 3–4 Tage. Lagerung: kühl und dunkel. Nährwerte je 100 ml: 165 kJ / 40 kcal, Fett 0 g (ges. 0 g), Kohlenhydrate 0,8 g (Zucker 0,5 g), Eiweiß 0 g, Salz 0 g. Tipp: bei 8–10 °C zu Bergkäse und Speck von Almgrund – oder gespritzt als Durstlöscher.
3. **Naturtrüber Apfelsaft (Bio)** – 100 % Direktsaft, frisch gepresst aus handgepflückten Äpfeln vom eigenen Hang, ungefiltert, nur schonend pasteurisiert; ohne Zuckerzusatz, nicht aus Konzentrat. Zutaten: Apfelsaft* (100 % Direktsaft) (*aus biologischer Landwirtschaft). Allergene: **keine**. Alkoholfrei. Haltbarkeit: ungeöffnet 12 Monate, geöffnet gekühlt 5 Tage. Lagerung: kühl und dunkel; naturtrüb – vor dem Öffnen schütteln. Mehrweg-Pfandflasche. Nährwerte je 100 ml: 195 kJ / 46 kcal, Fett 0 g (ges. 0 g), Kohlenhydrate 11 g (Zucker 10 g – enthält von Natur aus Zucker), Eiweiß 0,1 g, Salz 0 g. Tipp: pur, gespritzt mit Mineralwasser oder im Winter heiß mit Zimt.
4. **Apfelchips (Bio)** – hauchdünne Apfelringe, bei niedriger Temperatur knusprig getrocknet; nicht frittiert, ohne Zucker- und Fettzusatz, ungeschwefelt. Zutaten: Äpfel* (100 %) (*aus biologischer Landwirtschaft); 80 g Chips entsprechen rund 800 g frischen Äpfeln. Allergene: **keine**. Haltbarkeit: 9 Monate. Lagerung: trocken und gut verschlossen. Nährwerte je 100 g: 1.450 kJ / 345 kcal, Fett 0,6 g (ges. 0,1 g), Kohlenhydrate 78 g (Zucker 62 g – enthält von Natur aus Zucker), Ballaststoffe 11 g, Eiweiß 1,4 g, Salz 0,02 g. Tipp: als Jause für unterwegs, im Müsli oder zur Käseplatte.
5. **Apfel-Balsamessig** – aus eingekochtem Apfelmost und Apfelessig, drei Jahre im Eichenfass gereift; dunkel, sirupartig, mild süß-sauer. Zutaten: Apfelessig, eingedickter Apfelsaft. 5 % Säure. Allergene: **keine**. Alkoholfrei. Haltbarkeit: 5 Jahre, nach dem Öffnen unbegrenzt genießbar. Lagerung: bei Raumtemperatur, dunkel, gut verschlossen. Nährwerte je 100 ml: 480 kJ / 113 kcal, Fett 0 g (ges. 0 g), Kohlenhydrate 26 g (Zucker 24 g), Eiweiß 0,3 g, Salz 0,03 g. Tipp: ein paar Tropfen über Käferbohnensalat, Bergkäse oder Vanilleeis.

Alle: Herkunft Steiermark, Österreich. Obst vom eigenen Hang in Puch bei Weiz. Messe-Hinweis: „Verkosten bei Z'sammkommen an Stand 3 – 15:00 Uhr ‚Käse & Most‘ gemeinsam mit Almgrund“.
