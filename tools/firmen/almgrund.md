# Almgrund Hofkäserei & Selcherei – verbindliche Firmen- und Produktdaten (fiktiv)

Ordner: `site/firmen/almgrund/`. Logos vorhanden: `logo.svg`, `logo-negativ.svg`, `signet.svg` (kein `signet-negativ.svg`; Negativ-Signet bei Bedarf aus `logo-negativ.svg` ausschneiden). Farbe Holzbraun #6B4428, Akzent Käsegelb #E3B23C, Dunkelbraun #2E2118, Creme #F6EFE2.
Firma: Bergbauernhof mit Hofkäserei und Selcherei, Almgrund 3, 8961 Kleinsölk (fiktiv), gegründet 1987, Käsermeister Franz Almer. Unterzeile „Hofkäserei & Selcherei“. Claim: „Gereift auf der Alm. Geselcht über Buchenholz.“ Kontakt (fiktiv): servus@almgrund.example, Tel. 03685 / 555 19 87.
Beim Event „Z'sammkommen“ (Sa 23.10.2027, 10–17 Uhr, Seifenfabrik Graz): Stand 4, Programmpunkt 15:00 „Käse & Most“ – Verkostung gemeinsam mit dem Obsthof Apfelleiten.

## Feste Dateipfade (Vertrag zwischen den Agenten)
Pro Produkt Ordner `produkte/<slug>/` mit:
- `etikett.svg` – flaches Etikett (viewBox 0 0 1200 380, dreiteilig, ohne Preis)
- `verpackung.svg` – Produkt in Verpackung, **viewBox 0 0 800 800, transparenter Hintergrund, Produkt mittig mit ca. 40 px Rand**
- `datenblatt.html` – Produktdatenblatt A4
Produktübersicht: `produkte/uebersicht.html`.
Siegel: `siegel/bio.svg`, `siegel/heumilch.svg`, `siegel/buchenholz.svg` (je viewBox 0 0 300 300).
Firmenebene: `index.html` (Website), `plakat.html` (Firmenplakat A3 hoch), `regal.svg` (Regalansicht im Geschäft).

## Eigene Siegel (selbst gezeichnet, KEINE echten Gütesiegel nachbauen)
- `siegel/bio.svg` – „Bio – kontrolliert biologisch“ (nur Bergkäse)
- `siegel/heumilch.svg` – „Heumilch von der eigenen Alm“ (Bergkäse, Steirerkas)
- `siegel/buchenholz.svg` – „Über Buchenholz geselcht“ (Bauernspeck, Hirschsalami)
- Wildpastete: kein Siegel (Hinweis auf dem Etikett: „Wild aus den Sölktälern“).

## Produkte
| slug | Name | Inhalt | Preis | Bio | Verpackung | Akzentfarbe |
|---|---|---|---|---|---|---|
| bergkaese | Bergkäse, 6 Monate gereift | 250 g | € 7,90 | **ja** | Käsekeil in Wachspapier mit Banderole | Käsegelb #E3B23C |
| steirerkas | Steirerkas | 200 g | € 5,20 | nein | Holzspan-/Kartonschale mit Papierdeckel | Almgrün #6E7F4A |
| bauernspeck | Hausgeselchter Bauernspeck | 300 g | € 9,80 | nein | Stück in Metzgerpapier mit Kordel und Anhänger | Selchrot #9A3B2E |
| hirschsalami | Hirschsalami | 200 g | € 8,90 | nein | Salami mit Banderole und Kordelschlaufe | Wildrot #6F2A2E |
| wildpastete | Wildpastete | 130 g | € 6,90 | nein | Schraubglas mit Etikett und Deckelsiegel | Tannengrün #3F5A46 |

Details:
1. **Bergkäse, 6 Monate gereift (Bio)** – würziger Hartkäse aus roher Bio-Heumilch von der eigenen Alm, mindestens 6 Monate im Felsenkeller auf Fichtenbrettern gereift, Naturrinde. Zutaten: Heumilch* (Rohmilch, Kuh), Speisesalz, Lab, Milchsäurekulturen (*aus biologischer Landwirtschaft). Mind. 45 % Fett i. Tr. Rinde nicht zum Verzehr geeignet. Allergene: **Milch**. Haltbarkeit: 6 Wochen ab Anschnitt/Verpackung. Lagerung: gekühlt bei +2 bis +6 °C, im Wachspapier. Nährwerte je 100 g: 1.660 kJ / 400 kcal, Fett 32 g (ges. 21 g), Kohlenhydrate 0 g (Zucker 0 g), Eiweiß 28 g, Salz 1,5 g. Tipp: 30 Minuten vor dem Essen aus dem Kühlschrank nehmen; dazu Apfelmost vom Obsthof Apfelleiten.
2. **Steirerkas** – traditioneller steirischer Sauermilchkäse aus Magermilch-Topfen: bröselig, kräftig-würzig, von Natur aus sehr fettarm. Zutaten: Magermilch-Topfen (aus pasteurisierter Heumilch, Kuh), Speisesalz, Kümmel, Pfeffer. Allergene: **Milch**. Haltbarkeit: 3 Wochen. Lagerung: gekühlt bei +2 bis +6 °C, nach dem Öffnen binnen 5 Tagen verbrauchen. Nährwerte je 100 g: 520 kJ / 123 kcal, Fett 0,8 g (ges. 0,5 g), Kohlenhydrate 1,0 g (Zucker 1,0 g), Eiweiß 28 g, Salz 3,2 g. Tipp: aufs Butterbrot bröseln oder über heiße Erdäpfel – klassisch als „Steirerkasbrot“.
3. **Hausgeselchter Bauernspeck** – Schweinsbauch vom Hofschwein, von Hand trocken gesurt, über Buchenholz kalt geselcht und 10 Wochen luftgetrocknet. Zutaten: Schweinefleisch (Bauch; 100 g Speck werden aus 135 g Schweinefleisch hergestellt), Speisesalz, Gewürze (Pfeffer, Wacholder, Knoblauch, Lorbeer), Zucker, Konservierungsstoff: Natriumnitrit, Buchenholzrauch. Allergene: **keine kennzeichnungspflichtigen Allergene**. Haltbarkeit: 8 Wochen. Lagerung: gekühlt bei +2 bis +6 °C; nach dem Anschneiden in Papier gewickelt aufbewahren. Nährwerte je 100 g: 1.540 kJ / 372 kcal, Fett 33 g (ges. 12 g), Kohlenhydrate 0,5 g (Zucker 0,5 g), Eiweiß 18 g, Salz 4,2 g. Tipp: hauchdünn aufgeschnitten zur Brettljause mit Kürbiskernbrot vom Backhof Kornblum.
4. **Hirschsalami** – luftgetrocknete Rohwurst mit Hirschfleisch aus den Sölktälern, mild über Buchenholz geselcht, 5 Wochen gereift. Zutaten: Hirschfleisch (55 %), Schweinefleisch, Schweinespeck, Speisesalz, Gewürze (Pfeffer, Wacholder, Knoblauch), Traubenzucker, Rotwein, Reifekulturen, Konservierungsstoff: Natriumnitrit, Buchenholzrauch. 100 g Salami werden aus 140 g Fleisch hergestellt. Wursthülle nicht zum Verzehr geeignet. Allergene: **Sulfite (aus Rotwein)**. Haltbarkeit: 8 Wochen. Lagerung: gekühlt bei +2 bis +6 °C, trocken und luftig. Nährwerte je 100 g: 1.480 kJ / 356 kcal, Fett 27 g (ges. 11 g), Kohlenhydrate 1,0 g (Zucker 0,8 g), Eiweiß 27 g, Salz 4,0 g. Tipp: in dünnen Scheiben zum Bergkäse, dazu ein Glas Schilcher-Sturm.
5. **Wildpastete** – feine, streichfähige Pastete aus Hirsch- und Rehfleisch mit Preiselbeeren und Wacholder, im Glas gegart. Zutaten: Wildfleisch (Hirsch, Reh; 45 %), Schweinefleisch, Schweinespeck, Schlagobers, Eier, Zwiebeln, Preiselbeeren (4 %), Portwein, Speisesalz, Senf, Sellerie, Gewürze (Wacholder, Thymian, Pfeffer, Piment). Allergene: **Milch, Ei, Senf, Sellerie, Sulfite (aus Portwein)**. Haltbarkeit: 6 Monate ungeöffnet. Lagerung: gekühlt bei +2 bis +6 °C; nach dem Öffnen binnen 3 Tagen verbrauchen. Nährwerte je 100 g: 1.190 kJ / 287 kcal, Fett 24 g (ges. 10 g), Kohlenhydrate 3,5 g (Zucker 2,4 g), Eiweiß 14 g, Salz 1,8 g. Tipp: auf getoastetem Kürbiskernbrot mit einem Klecks Kürbis-Chutney vom Kernhof Sulmtal.

Alle: Herkunft Steiermark, Österreich. Lagerung gekühlt bei +2 bis +6 °C. Messe-Hinweis: „Vorbestellen bei Z'sammkommen, abholen am 29. und 30. Oktober“.
