import sys,re
sys.path.insert(0,'/tmp/plakate')
from fc import *
D='/home/claude/marketing-event-heiligabend/site/werbung/plakate/'
def css(s): return re.sub(r'(?<![\w.#])(-?(?:\d+\.?\d*|\.\d+))u\b', lambda m:f'calc({m.group(1)}*var(--u))', s)
for t,cap,b,c in TEXTE:
    assert width(t)*cap/100<=584, t
VB1='-46 -46 736 1046'   # Blatt + Rasterbeschriftung
VB2='-46 -46 806 1090'   # zusaetzlich Masse rechts und unten
def masse():
    o=[]
    def br(y0,y1,txt,x=694):
        return f'<path d="M{x} {y0}h10V{y1}h-10" fill="none" stroke="#A8322B" stroke-width="1.6"/><text x="{x+16}" y="{(y0+y1)/2+6:.0f}" class="ma">{txt}</text>'
    for (t,cap,base,c),lab in zip(TEXTE,['6,4 cm','3,1 cm','4,6 cm','2,9 cm','3,6 cm','2 cm']):
        o.append(br(base-cap,base,lab))
    o.append(f'<path d="M694 288h10V640h-10" fill="none" stroke="#A8322B" stroke-width="1.6"/><text transform="translate(724,464) rotate(90)" text-anchor="middle" class="ma">Blickfang 35 cm hoch · 57 cm breit</text>')
    # Raender
    o.append('<path d="M50 50V940M630 50V940M50 50H630M50 940H630" fill="none" stroke="#2F4A2B" stroke-width="1.2" stroke-dasharray="3 5"/>')
    o.append('<path d="M0 1006V1022M50 1006V1022M0 1014H50M630 1006V1022M680 1006V1022M630 1014H680M50 1014H630" fill="none" stroke="#A8322B" stroke-width="1.6"/>')
    o.append('<text x="25" y="1040" text-anchor="middle" class="ma">5 cm</text><text x="655" y="1040" text-anchor="middle" class="ma">5 cm</text><text x="340" y="1040" text-anchor="middle" class="ma">Schreibfläche 58 cm breit · Blatt 68 × 99 cm</text>')
    return ''.join(o)
P1=f'<svg viewBox="{VB1}" role="img" aria-label="Farbvorlage des Flipchart-Plakats mit Raster 7 mal 10">{poster()}{raster()}</svg>'
P2=f'<svg viewBox="{VB2}" role="img" aria-label="Konturzeichnung des Flipchart-Plakats mit Raster und Maßen">{poster("kontur")}{raster()}{masse()}</svg>'
MINI=f'<svg viewBox="0 0 680 990" role="img" aria-label="Plakat mit den vier AIDA-Stationen">{poster()}<rect x="2" y="2" width="676" height="986" fill="none" stroke="#2E2118" stroke-width="4"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="34" fill="#2E2118"/><text x="{x}" y="{y+13}" text-anchor="middle" class="ai">{l}</text>' for x,y,l in [(600,330,'A'),(628,196,'I'),(60,420,'D'),(60,760,'A')])+'</svg>'
st=css('''
  html,body{margin:0;padding:0}
  body{background:#d9d2c4;font-family:var(--f-text);color:var(--braun)}
  .seite{--u:min(1mm,calc((100vw - 32px)/210));position:relative;width:210u;height:297u;margin:16px auto;overflow:hidden;background:#fff;box-shadow:0 6px 30px rgba(46,33,24,.35);font-size:3.5u;line-height:1.35}
  .seite *{box-sizing:border-box}
  .seite p,.seite h1,.seite h2,.seite h3,.seite ul,.seite ol{margin:0;padding:0}
  .seite svg,.seite img{display:block}
  .abs{position:absolute}
  .kopf{left:14u;right:14u;top:11u;height:17u;border-bottom:.5u solid var(--braun);display:flex;align-items:flex-start;gap:4u}
  .kopf img{width:12u;height:12u}
  .kopf h1{font-family:var(--f-display);font-weight:700;font-size:7.4u;line-height:1;letter-spacing:-.01em;white-space:nowrap}
  .kopf p{font-size:3.3u;color:var(--braun-weich);margin-top:1.4u;white-space:nowrap}
  .kopf .s{flex:0 0 auto;margin-left:auto;text-align:right;font-family:var(--f-display);font-weight:700;font-size:4.2u;white-space:nowrap;padding-top:1u}
  .kopf .s small{display:block;font-family:var(--f-text);font-weight:400;font-size:3u;color:var(--braun-weich);margin-top:1.2u}
  .rl{font-family:var(--f-text);font-weight:700;font-size:21px;fill:#3A6E9E}
  .ma{font-family:var(--f-text);font-weight:600;font-size:17px;fill:#A8322B}
  .ai{font-family:var(--f-display);font-weight:700;font-size:38px;fill:#F6EFE2}
  .nr{font-family:var(--f-text);font-weight:700;font-size:25px;fill:#A8322B;stroke:none}
  .zeichnung{left:11u;top:33u;width:128u}
  .zeichnung.breit{width:140.2u}
  .zeichnung svg{width:100%}
  .rechts{left:146u;right:14u;top:39u}
  .rechts.schmal{left:156u;right:11u}
  h2{font-family:var(--f-display);font-weight:700;font-size:4.9u;line-height:1.1;margin-bottom:2.4u!important;white-space:nowrap}
  h2.hand{font-family:var(--f-hand);font-size:6.4u;color:var(--holzbraun);margin-bottom:1u!important}
  .stift{display:flex;gap:2.6u;margin-bottom:3.2u}
  .stift i{flex:0 0 9u;height:9u;border-radius:50%;border:.5u solid var(--braun)}
  .stift b{display:block;font-family:var(--f-display);font-size:4u;line-height:1.1}
  .stift span{display:block;font-size:3u;line-height:1.25;color:var(--braun-weich)}
  .kasten{background:var(--creme);border-radius:2.5u;padding:3.5u 4u;margin-top:4u}
  .kasten p{font-size:3.15u;line-height:1.35}
  .kasten p+p{margin-top:1.5u!important}
  .unten{left:14u;right:14u;top:219.5u}
  table{border-collapse:collapse;width:100%;font-size:3.05u;line-height:1.25}
  th{font-family:var(--f-display);font-weight:700;text-align:left;font-size:3.3u;border-bottom:.4u solid var(--braun);padding:1u 2u 1u 0}
  td{border-bottom:.2u solid #d8c6a4;padding:.95u 2u .95u 0;vertical-align:top}
  td:first-child{font-weight:700;white-space:nowrap}
  td.f{font-weight:700;color:#3A6E9E;white-space:nowrap}
  .schritte{display:grid;grid-template-columns:repeat(3,1fr);gap:3u}
  .schritte li{list-style:none;position:relative;background:var(--creme);border-radius:2.5u;padding:3u 3.5u 3u 12.5u;font-size:3.05u;line-height:1.3;min-height:27u}
  .schritte li i{position:absolute;left:3u;top:3u;width:7u;height:7u;border-radius:50%;background:var(--braun);color:var(--creme);font-style:normal;font-family:var(--f-display);font-weight:700;font-size:4.4u;line-height:6.6u;text-align:center}
  .schritte li b{display:block;font-family:var(--f-display);font-weight:700;font-size:3.9u;margin-bottom:.6u}
  .mliste{font-size:2.95u;line-height:1.3}
  .mliste li{list-style:none;border-bottom:.2u solid #d8c6a4;padding:1.1u 0}
  .mliste b{display:block;font-size:3.1u}
  .alpha{left:14u;right:14u;top:33u}
  .alpha svg{width:100%}
  .legende{left:14u;right:14u;top:204.5u;font-size:3u;color:var(--braun-weich);display:flex;gap:6u;white-space:nowrap}
  .legende b{color:#3A6E9E}
  .legende em{font-style:normal;font-weight:700;color:var(--apfelrot)}
  .regeln{left:14u;right:14u;top:211u;display:grid;grid-template-columns:repeat(3,1fr);gap:3u}
  .regeln li{list-style:none;position:relative;background:var(--creme);border-radius:2.5u;padding:3u 3u 2.6u 12u;font-size:3u;line-height:1.3;min-height:32u}
  .regeln li i{position:absolute;left:3u;top:3u;width:6.6u;height:6.6u;border-radius:50%;background:var(--apfelrot);color:var(--creme);font-style:normal;font-family:var(--f-display);font-weight:700;font-size:4.2u;line-height:6.2u;text-align:center}
  .regeln li b{display:block;font-family:var(--f-display);font-weight:700;font-size:3.8u;margin-bottom:.5u;line-height:1.15}
  .zettel{left:14u;top:35u;width:120u}
  .zettel section{border-bottom:.2u solid #d8c6a4;padding:4.6u 0 5u}
  .zettel section:last-child{border:0}
  .zettel h2{font-size:6.6u;margin-bottom:1.8u!important;display:flex;align-items:baseline;gap:2.5u}
  .zettel h2 small{font-family:var(--f-hand);font-weight:600;font-size:6u;color:var(--holzbraun)}
  .zettel p,.zettel li{font-size:3.95u;line-height:1.42}
  .zettel li+li{margin-top:1.2u}
  .zettel ul{list-style:none}
  .zettel li{padding-left:8u;position:relative}
  .zettel li b:first-child{position:absolute;left:0;top:0;font-family:var(--f-display);font-size:5u;line-height:1.1;color:var(--apfelrot)}
  .mini{left:142u;top:41u;width:54u}
  .mini svg{width:100%}
  .mini p{font-size:3u;line-height:1.3;color:var(--braun-weich);margin-top:2.5u!important}
  .merk{left:142u;top:142u;width:54u;background:var(--braun);color:var(--creme);border-radius:2.5u;padding:4u 4.5u 4.5u}
  .merk h3{font-family:var(--f-hand);font-weight:700;font-size:7u;line-height:1;color:#E6B455;margin-bottom:2u!important}
  .merk p{font-size:3.3u;line-height:1.35}
  .merk p+p{margin-top:1.6u!important}
  .fuss{left:14u;right:14u;bottom:8u;font-size:2.7u;letter-spacing:.03em;color:var(--braun-weich);display:flex;justify-content:space-between}
  @page{size:A4 portrait;margin:0}
  @media print{
    html,body{width:210mm;background:none}
    .seite{--u:1mm;margin:0;box-shadow:none;page-break-after:always;break-after:page;page-break-inside:avoid;break-inside:avoid}
    .seite:last-child{page-break-after:auto;break-after:auto}
  }
''')
def kopf(titel,unter,n):
    return f'''<header class="abs kopf"><img src="../../assets/brand/signet.svg" alt=""><div><h1>{titel}</h1><p>{unter}</p></div><div class="s">Seite {n} von 4<small>Z’sammkommen · Flipchart 68 × 99 cm</small></div></header>'''
def fuss(n): return f'<p class="abs fuss"><span>Z’sammkommen · Vorlage handschriftliches Plakat · Tobias Konrad und Gabriel Kainbacher</span><span>{n} / 4</span></p>'
html=f'''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Z’sammkommen – Vorlage für das handschriftliche Flipchart-Plakat</title>
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/brand.css">
<style>
{st}
</style>
</head>
<body>
<!-- Vorlage für das handschriftliche Plakat (Flipchart-Blatt 68 × 99 cm). 4 Seiten A4 hoch. Drucken: A4, Ränder „keine“, Hintergrundgrafiken an. -->
<section class="seite">
  {kopf('Vorlage: Plakat von Hand','Farbvorlage mit Raster – so soll das fertige Flipchart-Plakat aussehen',1)}
  <div class="abs zeichnung">{P1}</div>
  <div class="abs rechts">
    <h2>4 Stifte – mehr nicht</h2>
    <div class="stift"><i style="background:{BR}"></i><p><b>Dunkelbraun</b><span>Überschrift, Datum, Höfe-Zeile, Tischplatte, alle Konturen</span></p></div>
    <div class="stift"><i style="background:{GO}"></i><p><b>Gold / Ocker</b><span>Striezel, Kürbis, Käse, Flamme, 1. Läufer – nur Flächen, keine Schrift</span></p></div>
    <div class="stift"><i style="background:{GR}"></i><p><b>Dunkelgrün</b><span>Flasche, Blatt, Zeile „10–17 Uhr · Seifenfabrik Graz“, 2. Läufer</span></p></div>
    <div class="stift"><i style="background:{RO}"></i><p><b>Rot</b><span>Slogan, Äpfel, „Eintritt frei!“ mit Rahmen, 3. Läufer</span></p></div>
    <div class="kasten">
      <p><b>Raster:</b> 7 Spalten (A–G) × 10 Zeilen (1–10).</p>
      <p>Ein Feld ist am Flipchart <b>9,7 × 9,9 cm</b> groß (68 cm : 7 und 99 cm : 10).</p>
      <p><b>Maßstab:</b> 1 mm auf dieser Seite sind rund 5,7 mm am Flipchart.</p>
    </div>
  </div>
  <div class="abs unten">
    <h2 class="hand">Wo steht was? – Feld für Feld übertragen</h2>
    <table>
      <tr><th>Teil</th><th>Felder</th><th>Farbe</th><th>Hinweis</th></tr>
      <tr><td>Überschrift „Z’sammkommen“</td><td class="f">A1–G2</td><td>Dunkelbraun</td><td>über der Linie 1/2 beginnen, darunter 4 Farbstriche (je 6 cm)</td></tr>
      <tr><td>Slogan</td><td class="f">B2–F3</td><td>Rot</td><td>„4 Höfe. 20 Schätze. 1 Tisch.“ – mittig</td></tr>
      <tr><td>Blickfang Tafel</td><td class="f">A3–G7</td><td>alle 4</td><td>Tischplatte knapp unter der Linie 5/6; Kerze in Spalte D/E, Strahlen bis Zeile 3</td></tr>
      <tr><td>Datum</td><td class="f">A7–G8</td><td>Dunkelbraun</td><td>„Sa, 23. Oktober 2027“ – zweitgrößte Zeile</td></tr>
      <tr><td>Uhrzeit und Ort</td><td class="f">B8–F9</td><td>Dunkelgrün</td><td>„10–17 Uhr · Seifenfabrik Graz“</td></tr>
      <tr><td>„Eintritt frei!“</td><td class="f">B9–F10</td><td>Rot</td><td>im roten Rahmen mit runden Enden, mittig</td></tr>
      <tr><td>Höfe-Zeile</td><td class="f">B10–F10</td><td>Dunkelbraun</td><td>„Backhof · Kernhof · Obsthof · Almgrund“ – kleinste Zeile</td></tr>
    </table>
  </div>
  {fuss(1)}
</section>

<section class="seite">
  {kopf('Konturzeichnung mit Maßen','Zum Vorzeichnen mit Bleistift – alle Maße in cm am Flipchart-Blatt',2)}
  <div class="abs zeichnung breit">{P2}</div>
  <div class="abs rechts schmal">
    <h2>Maße</h2>
    <ul class="mliste">
      <li><b>Rand rundum 5 cm</b>grün gestrichelt</li>
      <li><b>Überschrift 6,4 cm</b>Kleinbuchstaben 3,8 cm; Oberkante 6,6 cm vom Blattrand</li>
      <li><b>Slogan 3,1 cm</b>Grundlinie 21,4 cm von oben</li>
      <li><b>Blickfang 35 × 57 cm</b>von 29 bis 64 cm; Tischplatte bei 50 cm, 2,2 cm dick</li>
      <li><b>Datum 4,6 cm</b>Grundlinie 73 cm</li>
      <li><b>Uhrzeit/Ort 2,9 cm</b>Grundlinie 79,4 cm</li>
      <li><b>Eintritt frei! 3,6 cm</b>Rahmen 34 × 7,6 cm</li>
      <li><b>Höfe-Zeile 2 cm</b>Grundlinie 95 cm</li>
      <li><b>Strichbreite</b>Überschrift ca. 8 mm (Keilspitze breit), sonst 4–5 mm</li>
    </ul>
  </div>
  <div class="abs unten" style="top:calc(226*var(--u))">
    <ol class="schritte">
      <li><i>1</i><b>Bleistift-Raster</b>Ganz zart 7 Spalten (je 9,7 cm) und 10 Zeilen (je 9,9 cm) ziehen, am Rand A–G und 1–10 anschreiben.</li>
      <li><i>2</i><b>Blickfang</b>Tafel Feld für Feld übertragen: Tischplatte, dann Flasche und Kerze, dann Striezel, Kürbis, Äpfel, Käse, zuletzt die 4 Läufer.</li>
      <li><i>3</i><b>Überschrift</b>Hilfslinien ziehen, Buchstaben mit Bleistift vorschreiben – von der Mitte nach außen, damit die Zeile mittig steht.</li>
      <li><i>4</i><b>Infos</b>Slogan, Datum, Uhrzeit/Ort, „Eintritt frei!“ und Höfe-Zeile ebenso vorschreiben. Dann aus 5 m Entfernung prüfen.</li>
      <li><i>5</i><b>Farben</b>Zuerst die Flächen (Gold, Rot, Grün), dann die Schrift, zum Schluss alle Konturen in Dunkelbraun nachziehen.</li>
      <li><i>6</i><b>Raster radieren</b>Stifte gut trocknen lassen, dann Raster und Hilfslinien vorsichtig wegradieren.</li>
    </ol>
  </div>
  {fuss(2)}
</section>

<section class="seite">
  {kopf('Plakatschrift-Alphabet','Einfache Blockschrift – Ziffer = Reihenfolge, Pfeil = Strichrichtung',3)}
  <div class="abs alpha">{alphabet()}</div>
  <p class="abs legende"><span><b>Blaue Linien:</b> Oberlinie · Mittellinie (gestrichelt) · Grundlinie · Unterlänge (gepunktet)</span><span><em>1, 2, 3</em> Reihenfolge der Striche</span><span><em>➤</em> Strichrichtung</span></p>
  <ol class="abs regeln">
    <li><i>1</i><b>Größe nach Leseabstand</b>1 cm Buchstabenhöhe je 3 m Abstand. 2 cm liest man aus 6 m, unsere Überschrift (6,4 cm) aus rund 19 m.</li>
    <li><i>2</i><b>Abstände</b>Zwischen Buchstaben etwa eine Strichbreite Luft, zwischen Wörtern die Breite eines „o“, zwischen Zeilen mindestens eine halbe Buchstabenhöhe.</li>
    <li><i>3</i><b>Höchstens 2 Schriftarten</b>Am besten nur diese eine Plakatschrift – groß für die Überschrift, kleiner für die Infos. Keine Schnörkel.</li>
    <li><i>4</i><b>Kontrast</b>Dunkle Schrift auf hellem Papier. Gold und andere helle Farben nur für Flächen, nie für Text.</li>
    <li><i>5</i><b>Wichtiges groß</b>Drei Stufen: Name ganz groß, Datum groß, alles andere kleiner. Was gleich groß ist, wirkt gleich wichtig.</li>
    <li><i>6</i><b>Gerade Zeilen</b>Immer mit Bleistift-Hilfslinien schreiben. Zeile zuerst vorschreiben und von der Mitte aus einteilen.</li>
  </ol>
  {fuss(3)}
</section>

<section class="seite">
  {kopf('Begründung der Gestaltung','Sprechzettel für die Präsentation – werbetechnische Grundlagen',4)}
  <div class="abs zettel">
    <section><h2>AIDA <small>die vier Stufen der Werbewirkung</small></h2>
      <ul>
        <li><b>A</b><b>Attention – Aufmerksamkeit:</b> Die gedeckte Tafel mit der leuchtenden Kerze und der große Name fallen zuerst auf.</li>
        <li><b>I</b><b>Interest – Interesse:</b> Der Slogan „4 Höfe. 20 Schätze. 1 Tisch.“ macht neugierig, was dahintersteckt.</li>
        <li><b>D</b><b>Desire – Wunsch:</b> Striezel, Kernöl, Äpfel und Käse machen Appetit; „Eintritt frei!“ nimmt die letzte Hürde.</li>
        <li><b>A</b><b>Action – Handlung:</b> Datum, Uhrzeit und Ort sagen genau, was zu tun ist: am 23. Oktober hinkommen.</li>
      </ul></section>
    <section><h2>Blickfang <small>ein Bild statt vieler</small></h2>
      <p>Die Tafel steht in der optischen Mitte und ist das größte Element. Sie zeigt das Thema auf einen Blick: ein Tisch, vier Läufer für vier Höfe, darauf ihre Produkte. Die Kerze passt zur ruhigen Stimmung von Allerheiligen.</p></section>
    <section><h2>Farben <small>wenige, mit Bedeutung</small></h2>
      <p>Nur vier Stiftfarben auf hellem Papier: Dunkelbraun für Schrift und Konturen (starker Kontrast), Gold, Dunkelgrün und Rot als Hoffarben. Braun ist zugleich die Farbe des vierten Hofes. Rot ist die Signalfarbe für Slogan und „Eintritt frei!“. Die Farben sind herbstlich und dieselben wie auf allen gedruckten Werbemitteln – das schafft Wiedererkennung.</p></section>
    <section><h2>Leserichtung <small>oben links → unten rechts</small></h2>
      <p>Das Auge wandert wie beim Lesen: Name → Slogan → Bild → Datum und Ort → „Eintritt frei!“. Das Wichtigste steht oben und ist am größten, die Handlungsaufforderung am Schluss.</p></section>
    <section><h2>Freiraum <small>weniger ist mehr</small></h2>
      <p>Rund ein Drittel der Fläche bleibt frei, der Rand ist rundum 5 cm. Die Hauptaussage hat nur 7 Wörter („Z’sammkommen – 4 Höfe. 20 Schätze. 1 Tisch.“). So ist das Plakat in wenigen Sekunden erfasst.</p></section>
  </div>
  <div class="abs mini">{MINI}<p>Die vier AIDA-Stationen am Plakat: Blickfang (A), Slogan (I), Produkte (D), Datum und Ort (A).</p></div>
  <div class="abs merk">
    <h3>Zum Merken</h3>
    <p><b>Schrift:</b> eine Plakatschrift in drei Größen-Stufen. 1 cm Buchstabenhöhe je 3 m Leseabstand – die Überschrift (6,4 cm) liest man aus rund 19 m, die kleinste Zeile (2 cm) aus 6 m.</p>
    <p><b>Gestaltungsregeln:</b> Blickfang zuerst · Hauptaussage 7–10 Wörter · höchstens 2 Schriften · rund 1/3 Freiraum · AIDA.</p>
    <p><b>Pflichtteil:</b> von Hand in Plakatschrift auf Flipchart-Papier 68 × 99 cm.</p>
  </div>
  {fuss(4)}
</section>
</body>
</html>
'''
open(D+'flipchart-vorlage.html','w').write(html)
