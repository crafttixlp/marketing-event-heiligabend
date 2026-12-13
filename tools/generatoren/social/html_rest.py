#!/usr/bin/env python3
"""Social-Redaktionsplan, Geschaeft-Uebersicht mit Schaubild, Kassendurchsage."""
import re
W = '/home/claude/marketing-event-heiligabend/site/werbung/'
s = open('/tmp/social/html_schilder.py').read()
s = s.replace("h = HEAD % ('Z’sammkommen – Wegweiser (A3 quer)', css)", "h = HEAD % ('Z’sammkommen – Wegweiser (A3 quer)', css)").replace("h1='Aktions<em>fläche</em>', gr=46", "h1='Aktions<em>fläche</em>', gr=38")
open('/tmp/social/html_schilder.py', 'w').write(s)
HEAD = '''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/brand.css">
<style>
%s
</style>
</head>
<body>
'''
BASIS = '''
body{margin:0;background:var(--papier);color:var(--braun);font-family:var(--f-text);line-height:1.5}
main{max-width:1160px;margin:0 auto;padding:36px 24px 64px}
.kopf{display:flex;align-items:center;gap:20px;margin-bottom:6px}
.kopf img{width:86px;height:auto}
.kopf p{margin:0;font-weight:700;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:#8a611a}
h1{font-family:var(--f-display);font-weight:600;font-size:38px;line-height:1.1;margin:0}
.lead{margin:10px 0 30px;color:var(--braun-weich);max-width:70ch;font-size:18px}
h2{font-family:var(--f-display);font-weight:600;font-size:26px;margin:48px 0 6px}
h2+p{margin:0 0 18px;color:var(--braun-weich);max-width:72ch}
a{color:#8a611a}
.hand{font-family:var(--f-hand);font-size:24px;color:#8a611a;font-weight:600;line-height:1.1}
'''
# ================================================================ SOCIAL
POSTS = [
    ('01-ankuendigung', 'Save the date'), ('02-backhof', 'Hof der Woche: Backhof Kornblum'), ('03-kernhof', 'Hof der Woche: Kernhof Sulmtal'),
    ('04-obsthof', 'Hof der Woche: Obsthof Apfelleiten'), ('05-almgrund', 'Hof der Woche: Almgrund'), ('06-jausenpaket', 'Jausenpaket € 39,–'),
    ('07-genuss-pass', 'Gewinnspiel Genuss-Pass'), ('08-programm', 'Programm'), ('09-countdown', 'Countdown: Noch 3 Tage'), ('10-danke', 'Danke + Abholung'),
]
PLAN = [
    ('Sa, 25.9.', 'Start', 'Instagram + Facebook', '01-ankuendigung', 'Beitrag',
     'Merk dir den Tag vor: Am Samstag, 23. Oktober, kommen wir z’samm! Vier steirische Höfe bringen 20 Schätze für deine Allerheiligen-Jause in die Seifenfabrik Graz. Verkosten, plaudern, mitnehmen – der Eintritt ist frei.',
     '#zsammkommen #allerheiligen #graz #genussmesse #steiermark #regional'),
    ('Sa, 2.10.', '3 Wochen vorher', 'Instagram + Facebook', '07-genuss-pass', 'Beitrag',
     'Ab heute liegt er bei uns an der Kassa: der Folder mit deinem Genuss-Pass. Am 23. Oktober holst du dir bei jedem Hof einen Stempel – mit vier Stempeln bist du bei der Verlosung von 3 Jausenpaketen dabei. Nimm dir gleich einen mit!',
     '#zsammkommen #genusspass #gewinnspiel #graz #jause'),
    ('Sa, 2.10.', '3 Wochen vorher', 'Instagram + Facebook Story', 'story-einladung', 'Story',
     'Du bist eingeladen! Sa, 23.10., 10–17 Uhr, Seifenfabrik Graz. (Sticker: Countdown + Link zur Event-Seite)', '#zsammkommen'),
    ('Sa, 9.10.', '2 Wochen vorher · Hof 1', 'Instagram (Reel) + Facebook', '02-backhof', 'Beitrag + Reel 1',
     'Hof der Woche: der Backhof Kornblum aus Leibnitz. Bäckermeisterin Maria flicht jeden Allerheiligenstriezel mit der Hand – so, wie ihn Göd und Godl immer schon verschenkt haben. Am 23. Oktober kannst du um 11 Uhr beim Schau-Flechten selbst mitmachen.',
     '#zsammkommen #allerheiligenstriezel #striezel #backhofkornblum #handgeflochten #steiermark'),
    ('Di, 12.10.', '2 Wochen vorher · Hof 2', 'Instagram (Reel) + Facebook', '03-kernhof', 'Beitrag + Reel 2',
     'Hof der Woche: der Kernhof Sulmtal. Dunkelgrün, nussig, frisch aus der eigenen Presse – so muss Kernöl sein. Woran du echtes steirisches Kürbiskernöl erkennst, zeigt dir Ölmüller Josef am 23. Oktober um 13 Uhr. Ja, es gibt auch Kernöl auf Vanilleeis!',
     '#zsammkommen #kernöl #kürbiskernöl #kernhofsulmtal #steiermark #regional'),
    ('Do, 14.10.', '2 Wochen vorher · Hof 3', 'Instagram (Reel) + Facebook', '04-obsthof', 'Beitrag + Reel 3',
     'Hof der Woche: der Obsthof Apfelleiten. Schilcher-Sturm, Most und naturtrüber Apfelsaft kommen direkt vom Hang ins Glas. Bei uns kostest du dich am 23. Oktober durch – für Kinder und Autofahrer gibt’s den Apfelsaft. (Sturm und Most ab 16 Jahren.)',
     '#zsammkommen #sturm #apfelmost #apfelsaft #obsthofapfelleiten #herbst'),
    ('Sa, 16.10.', '2 Wochen vorher · Hof 4', 'Instagram (Reel) + Facebook', '05-almgrund', 'Beitrag + Reel 4',
     'Hof der Woche: die Almgrund Hofkäserei & Selcherei. Bergkäse, Steirerkas und hausgeselchter Bauernspeck – mehr braucht ein gutes Jausenbrettl nicht. Was dazu am besten ins Glas passt, erfährst du am 23. Oktober um 15 Uhr bei „Käse & Most“.',
     '#zsammkommen #bergkäse #speck #almgrund #jausenbrettl #steiermark'),
    ('Mo, 18.10.', 'Letzte Woche', 'Instagram + Facebook', '08-programm', 'Beitrag',
     'Das Programm steht! Ab 10 Uhr verkostest du an allen Ständen, um 11 Uhr wird geflochten, um 13 Uhr geht’s ums Kernöl und um 15 Uhr um Käse & Most. Um 16:30 Uhr verlosen wir die Jausenpakete. Speicher dir den Beitrag gleich ab.',
     '#zsammkommen #programm #graz #seifenfabrik #genussmesse'),
    ('Mi, 20.10.', 'Letzte Woche', 'Instagram + Facebook', '09-countdown', 'Beitrag',
     'Noch 3 Tage, dann kommen wir z’samm! Die Tafel wird gedeckt, die Striezel werden geflochten und das Kernöl ist abgefüllt. Wen nimmst du am Samstag mit? Markier deine Begleitung in den Kommentaren.',
     '#zsammkommen #countdown #allerheiligen #graz'),
    ('Do, 21.10.', 'Letzte Woche', 'Instagram + Facebook', '06-jausenpaket', 'Beitrag',
     'Alles für die Jause nach dem Friedhofsgang in einem Korb: Striezel, Speck, Käse, Kernöl und Most. Das Allerheiligen-Jausenpaket gibt’s um € 39,– – nur am 23. Oktober bei Z’sammkommen. Wer vorbestellt, holt es am 29. oder 30. Oktober bequem bei uns im Geschäft ab.',
     '#zsammkommen #jausenpaket #allerheiligen #messeangebot #regional'),
    ('Fr, 22.10.', 'Letzte Woche', 'Instagram + Facebook Story', 'story-einladung', 'Story',
     'Morgen ist es so weit! Blick in den Aufbau, die gedeckte Tafel und der erste Striezel. (Sticker: „Bist du dabei?“-Umfrage)', '#zsammkommen'),
    ('Sa, 23.10.', 'Am Tag', 'Instagram + Facebook Story', 'story-live', 'Live-Stories',
     'Den ganzen Tag kurze Stories: Einlass, Schau-Flechten, Kernöl-Verkostung, Käse & Most, Fotopunkt, Verlosung. Besucher-Fotos mit #zsammkommen teilen wir weiter.', '#zsammkommen'),
    ('So, 24.10.', 'Danach', 'Instagram + Facebook', '10-danke', 'Beitrag',
     'Danke, dass ihr z’sammkommen seid! Es war uns eine Freude – mit euch und unseren vier Höfen. Die Gewinner der Jausenpakete stehen in der Story. Eure Vorbestellungen warten am 29. und 30. Oktober bei uns im Geschäft auf euch.',
     '#zsammkommen #danke #allerheiligen #steiermark #regional'),
]
REELS = [
    ('Reel 1 · Backhof', 'So wird ein Striezel geflochten', ['Hände rollen sechs Teigstränge auf der bemehlten Arbeitsfläche.', 'Zeitraffer: Der Zopf entsteht, Hagelzucker rieselt drauf.', 'Der goldbraune Striezel kommt aus dem Ofen – Einblendung „11:00 Schau-Flechten, 23.10.“']),
    ('Reel 2 · Kernhof', 'Echt oder nicht? Der Kernöl-Test', ['Ein Tropfen Kernöl fällt auf einen weißen Teller.', 'Teller wird geschwenkt: dunkelgrüner Rand, rotbrauner Schimmer – Text „So schaut echtes aus“.', 'Kernöl rinnt über eine Kugel Vanilleeis – Einblendung „Kosten am 23.10., Stand 2“.']),
    ('Reel 3 · Obsthof', 'Vom Hang ins Glas', ['Kamerafahrt durch die Apfelreihen, eine Hand pflückt einen Apfel.', 'Die Presse läuft, trüber Saft rinnt in den Krug.', 'Drei Gläser nebeneinander: Sturm, Most, Saft – „Was ist deins?“ + Datum.']),
    ('Reel 4 · Almgrund', 'Das perfekte Jausenbrettl in 15 Sekunden', ['Leeres Holzbrettl von oben, eine Hand legt den Bergkäse drauf.', 'Im Takt kommen Speck, Hirschsalami, Steirerkas und Kürbiskernbrot dazu.', 'Ein Glas Most wird dazugestellt – Einblendung „Alles an einem Tisch: 23.10.“']),
]
css = BASIS + '''
.profil{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:40px;align-items:start}
.feedkopf{display:flex;align-items:center;gap:18px;padding:0 4px 16px}
.feedkopf img{width:76px;height:76px;border-radius:50%;background:var(--creme);border:2px solid var(--weizengold);padding:9px;box-sizing:border-box}
.feedkopf b{display:block;font-size:19px}
.feedkopf span{font-size:14.5px;color:var(--braun-weich)}
.feed{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;background:var(--leinen);padding:5px;border-radius:6px}
.feed a{position:relative;display:block;aspect-ratio:1;background:var(--creme);overflow:hidden}
.feed img{display:block;width:100%;height:100%}
.feed a span{position:absolute;left:6px;top:6px;background:rgba(46,33,24,.82);color:#fff;font-size:11px;font-weight:700;border-radius:10px;padding:1px 8px}
.feed .leer{background:repeating-linear-gradient(45deg,var(--creme),var(--creme) 8px,var(--papier) 8px,var(--papier) 16px);display:flex;align-items:center;justify-content:center;text-align:center;font-family:var(--f-hand);font-size:22px;color:#8a611a;line-height:1.05;padding:8px}
.stories{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.stories a{display:block;border-radius:10px;overflow:hidden;box-shadow:0 4px 16px rgba(46,33,24,.22)}
.stories img{display:block;width:100%}
.stories+p{font-size:14.5px;color:var(--braun-weich)}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{text-align:left;padding:11px 10px;border-bottom:1px solid var(--leinen);vertical-align:top}
th{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--braun-weich);border-bottom:2px solid var(--braun)}
td.d{white-space:nowrap;font-family:var(--f-display);font-weight:600;font-size:17px}
td.d small{display:block;font-family:var(--f-text);font-weight:600;font-size:11.5px;letter-spacing:.06em;text-transform:uppercase;color:#8a611a;white-space:normal;max-width:120px}
td.m{width:86px}
td.m img{display:block;width:86px;border-radius:4px;box-shadow:0 2px 8px rgba(46,33,24,.2)}
td.m small{display:block;font-size:12px;color:var(--braun-weich);margin-top:3px}
td.k{font-size:14px;color:var(--braun-weich);width:120px}
td .tags{display:block;margin-top:5px;font-size:13.5px;color:#2F4A2B;font-weight:600}
.werbung{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:0;padding:0;list-style:none}
.werbung li{background:var(--creme);border-left:6px solid var(--weizengold);border-radius:4px;padding:12px 16px}
.werbung li:nth-child(2){border-color:var(--kernoelgruen)}.werbung li:nth-child(3){border-color:var(--apfelrot)}.werbung li:nth-child(4){border-color:var(--holzbraun)}
.werbung strong{display:block;font-family:var(--f-display);font-size:25px;font-weight:600;line-height:1.15}
.werbung span{font-size:14.5px;color:var(--braun-weich)}
.reels{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.reel{background:var(--braun);color:var(--creme);border-radius:10px;padding:16px 16px 14px}
.reel small{font-weight:700;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:#E6B455}
.reel h3{font-family:var(--f-display);font-weight:600;font-size:19px;line-height:1.2;margin:4px 0 10px}
.reel ol{margin:0;padding:0;list-style:none;counter-reset:s}
.reel li{counter-increment:s;position:relative;padding:7px 0 7px 30px;font-size:14px;line-height:1.35;border-top:1px solid rgba(246,239,226,.18)}
.reel li::before{content:counter(s);position:absolute;left:0;top:7px;width:21px;height:21px;border-radius:50%;background:#E6B455;color:var(--braun);font-weight:700;font-size:12.5px;text-align:center;line-height:21px}
@media (max-width:900px){.profil,.werbung,.reels{grid-template-columns:1fr}}
@page{size:A4 landscape;margin:12mm}
@media print{main{padding:0;max-width:none}tr,.reel,.werbung li{break-inside:avoid}h2{break-after:avoid}.feed a span{-webkit-print-color-adjust:exact;print-color-adjust:exact}body,.reel,.werbung li{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
h = HEAD % ('Z’sammkommen – Social-Media-Paket & Redaktionsplan', css)
h += '''<main>
  <div class="kopf"><img src="../../assets/brand/signet.svg" alt="Z’sammkommen Signet"><div><p>Werbung · Social Media</p><h1>Social-Media-Paket &amp; Redaktionsplan</h1></div></div>
  <p class="lead">10 Beiträge und 2 Story-Titelbilder für Instagram und Facebook – als Serie gestaltet: Jedes Motiv liegt auf dem „Teller“ aus dem Signet, unten steht immer Logo, Datum und Ort. Warum Social Media? Kostenlos bis günstig, bildstark und genau auf Graz und Umgebung einstellbar.</p>
  <div class="profil">
    <div>
      <div class="feedkopf"><img src="../../assets/brand/signet.svg" alt=""><div><b>zsammkommen</b><span>Genuss-Messe zu Allerheiligen · Sa, 23.10.2027 · Seifenfabrik Graz<br>4 Höfe. 20 Schätze. 1 Tisch.</span></div></div>
      <div class="feed">
'''
for i, (f, t) in enumerate(POSTS):
    h += '        <a href="%s.svg" title="%s"><img src="%s.svg" alt="%s"><span>%d</span></a>\n' % (f, t, f, t, i + 1)
h += '''        <div class="leer">Live-Fotos<br>vom 23.10.</div><div class="leer">Gewinner<br>der Verlosung</div>
      </div>
    </div>
    <div>
      <p class="hand" style="margin:0 0 10px">Story- &amp; Reel-Titelbilder</p>
      <div class="stories"><a href="story-einladung.svg"><img src="story-einladung.svg" alt="Story-Titelbild Einladung"></a><a href="story-live.svg"><img src="story-live.svg" alt="Story-Titelbild Live"></a></div>
      <p>1080 × 1920 px. Oben und unten bleibt Platz frei für Profilzeile, Sticker und Antwortfeld.<br>Beiträge: 1080 × 1080 px, alle Texte als Pfade – die SVG-Dateien sehen überall gleich aus (Klick öffnet das Motiv groß).</p>
    </div>
  </div>

  <h2>Redaktionsplan</h2>
  <p>Vom Start der Werbung am 25. September bis zum Dank nach dem Event – genau nach dem Zeitplan im Konzept. Beste Postingzeit: 18–20 Uhr, am Samstag um 9 Uhr.</p>
  <table>
    <tr><th>Datum</th><th>Motiv</th><th>Kanal</th><th>Beitragstext (Caption) und Hashtags</th></tr>
'''
for (d, phase, kanal, f, art, cap, tags) in PLAN:
    h += '    <tr><td class="d">%s<small>%s</small></td><td class="m"><a href="%s.svg"><img src="%s.svg" alt=""></a><small>%s</small></td><td class="k">%s</td><td>%s<span class="tags">%s</span></td></tr>\n' % (
        d, phase, f, f, art, kanal, cap.replace(' & ', ' &amp; '), tags)
h += '''  </table>

  <h2>Bezahlte Werbung</h2>
  <p>Die vier Hof-Beiträge und das Jausenpaket werden als Anzeige beworben – so sehen sie auch Leute, die uns noch nicht folgen.</p>
  <ul class="werbung">
    <li><strong>€ 150</strong><span>Budget gesamt (laut Kostenplan), ca. € 11 pro Tag</span></li>
    <li><strong>Graz + 25 km</strong><span>Zielgebiet: Graz und Graz-Umgebung</span></li>
    <li><strong>30–65 Jahre</strong><span>Familien, Genießer, Feinkost-Käufer; Interessen: Kochen, Regionalität, Bauernmarkt</span></li>
    <li><strong>9.–22.10.</strong><span>Laufzeit 2 Wochen bis zum Vortag; Ziel: Klicks auf die Event-Seite</span></li>
  </ul>

  <h2>4 Reel-Ideen</h2>
  <p>Je ein kurzes Reel (15–20 Sekunden, Hochformat) pro Hof, gedreht mit dem Handy direkt am Hof. Drei Szenen genügen.</p>
  <div class="reels">
'''
for (k, t, sz) in REELS:
    h += '    <div class="reel"><small>%s</small><h3>%s</h3><ol>%s</ol></div>\n' % (k, t, ''.join('<li>%s</li>' % x for x in sz))
h += '''  </div>
  <p style="margin-top:36px"><a href="../geschaeft/index.html">Werbung im Geschäft</a> · <a href="../schilder/index.html">Schilder für das Event</a> · <a href="../../index.html">Zur Startseite</a></p>
</main>
</body></html>
'''
open(W + 'social/index.html', 'w', encoding='utf-8').write(h)

# ================================================================ GESCHAEFT: Kassendurchsage
css = BASIS + '''
main{max-width:860px}
.karte{position:relative;background:var(--creme);border:1px solid var(--leinen);border-radius:10px;padding:26px 30px 24px 30px;margin:0 0 26px;border-left:10px solid var(--weizengold)}
.karte.zwei{border-left-color:var(--apfelrot)}
.karte .nr{font-weight:700;font-size:12.5px;letter-spacing:.16em;text-transform:uppercase;color:#8a611a}
.karte h2{margin:2px 0 14px;font-size:27px}
.karte blockquote{margin:0;font-family:var(--f-display);font-weight:400;font-size:24px;line-height:1.5}
.karte blockquote b{font-weight:600;color:var(--apfelrot)}
.karte blockquote i{font-style:normal;color:#b9a88c;padding:0 2px}
.meta{display:flex;flex-wrap:wrap;gap:8px 10px;margin-top:18px;font-size:14px}
.meta span{background:var(--papier);border:1px solid var(--leinen);border-radius:20px;padding:3px 13px;font-weight:600}
.uhr{position:absolute;right:26px;top:22px;width:62px;height:62px}
.tipps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:0;padding:0;list-style:none}
.tipps li{background:var(--papier);border:1px solid var(--leinen);border-radius:6px;padding:12px 16px;font-size:15px}
.tipps strong{display:block;font-family:var(--f-hand);font-size:23px;color:#8a611a;line-height:1.1}
@media (max-width:700px){.tipps{grid-template-columns:1fr}}
@page{size:A4 portrait;margin:16mm}
@media print{main{padding:0}body,.karte{-webkit-print-color-adjust:exact;print-color-adjust:exact}.karte{break-inside:avoid}}
'''
UHR = '<svg class="uhr" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="29" fill="#FBF7EE" stroke="#2E2118" stroke-width="3"/><path d="M32 32V3A29 29 0 0 1 57.1 46.5Z" fill="%s"/><circle cx="32" cy="32" r="3.5" fill="#2E2118"/></svg>'
h = HEAD % ('Z’sammkommen – Kassendurchsage', css)
h += '''<main>
  <div class="kopf"><img src="../../assets/brand/signet.svg" alt="Z’sammkommen Signet"><div><p>Werbung im Geschäft</p><h1>Kassendurchsage</h1></div></div>
  <p class="lead">Zwei Texte für die Lautsprecher-Durchsage im Geschäft, je rund 20 Sekunden. Langsam und freundlich sprechen; bei <i style="font-style:normal;color:#b9a88c">/</i> kurz Luft holen, <b style="color:#A8322B">rot</b> Markiertes betonen.</p>

  <section class="karte">''' + UHR % '#C8922E' + '''
    <div class="nr">Durchsage 1 · ab 2. Oktober</div>
    <h2>Die Einladung</h2>
    <blockquote>Liebe Kundinnen und Kunden! <i>/</i> Zu Allerheiligen kommt die Familie zusammen – wir decken den Tisch dafür. <i>/</i> Am <b>Samstag, dem 23. Oktober</b>, laden wir Sie zu <b>„Z’sammkommen“</b> in die Seifenfabrik Graz ein: <i>/</i> vier Höfe, zwanzig Schätze, ein Tisch. <i>/</i> Von 10 bis 17 Uhr, <b>der Eintritt ist frei</b>. <i>/</i> Ihren Folder mit Genuss-Pass gibt es an der Kassa.</blockquote>
    <div class="meta"><span>ca. 20 Sekunden</span><span>56 Wörter</span><span>Mo–Sa, 10:30 und 16:30 Uhr</span></div>
  </section>

  <section class="karte zwei">''' + UHR % '#A8322B' + '''
    <div class="nr">Durchsage 2 · letzte Woche, 18.–22. Oktober</div>
    <h2>Die Erinnerung</h2>
    <blockquote>Schon was vor am Samstag? <i>/</i> Bei <b>„Z’sammkommen“</b> in der Seifenfabrik Graz kosten Sie Striezel, Kernöl, Most und Bergkäse direkt bei den Produzenten. <i>/</i> Nur an diesem Tag: das <b>Allerheiligen-Jausenpaket um 39 Euro</b>. <i>/</i> Mit Ihrem Genuss-Pass können Sie eines von drei Jausenpaketen gewinnen. <i>/</i> <b>Samstag, 23. Oktober, 10 bis 17 Uhr.</b> <i>/</i> Wir freuen uns auf Sie!</blockquote>
    <div class="meta"><span>ca. 20 Sekunden</span><span>54 Wörter</span><span>Mo–Fr, 10:30, 13:30 und 16:30 Uhr</span></div>
  </section>

  <ul class="tipps">
    <li><strong>Wann?</strong>Zu den Stoßzeiten, höchstens dreimal am Tag – sonst hört niemand mehr hin.</li>
    <li><strong>Wie?</strong>Ruhig, mit einem Lächeln in der Stimme. Datum und Ort deutlich und nicht zu schnell.</li>
    <li><strong>Wozu?</strong>Die Durchsage erreicht alle im Geschäft, kostet nichts und schickt die Leute zum Folder an der Kassa.</li>
  </ul>
  <p style="margin-top:34px"><a href="index.html">← Werbung im Geschäft</a></p>
</main>
</body></html>
'''
open(W + 'geschaeft/kassendurchsage.html', 'w', encoding='utf-8').write(h)
for m in re.findall(r'<blockquote>(.*?)</blockquote>', h, re.S):
    print('Woerter:', len(re.sub(r'<[^>]+>|/', ' ', m).split()))

# ================================================================ GESCHAEFT: Uebersicht + Schaubild
css = BASIS + '''
.mittel{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;align-items:stretch}
.karte{display:flex;flex-direction:column;background:var(--creme);border:1px solid var(--leinen);border-radius:8px;overflow:hidden;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
.karte:hover{transform:translateY(-3px);box-shadow:0 10px 26px rgba(46,33,24,.16)}
.karte .v{height:250px;background:#d9d2c4;display:flex;align-items:center;justify-content:center;padding:16px}
.karte .v img{max-width:100%;max-height:100%;display:block;box-shadow:0 4px 14px rgba(46,33,24,.25)}
.karte .v img.rund{border-radius:50%}
.karte .v img.frei{box-shadow:none}
.karte .t{padding:14px 16px 16px}
.karte .nr{display:inline-block;width:24px;height:24px;border-radius:50%;background:var(--braun);color:var(--creme);text-align:center;line-height:24px;font-weight:700;font-size:13px;margin-right:6px;vertical-align:3px}
.karte h3{display:inline;font-family:var(--f-display);font-weight:600;font-size:20px;margin:0}
.karte p{margin:6px 0 0;font-size:14.5px;color:var(--braun-weich)}
.karte em{display:block;font-family:var(--f-hand);font-style:normal;font-size:20px;color:#8a611a;line-height:1.1;margin-top:6px}
.schau{background:var(--creme);border:1px solid var(--leinen);border-radius:8px;overflow:hidden}
.schau svg{display:block;width:100%;height:auto}
.schau text{font-family:var(--f-text)}
.legende{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:16px 0 0;padding:0;list-style:none}
.legende li{background:var(--creme);border-left:6px solid var(--weizengold);border-radius:4px;padding:12px 16px;font-size:15px}
.legende li:nth-child(2){border-color:var(--kernoelgruen)}.legende li:nth-child(3){border-color:var(--apfelrot)}
.legende strong{display:block;font-family:var(--f-display);font-size:19px;font-weight:600}
.legende em{font-family:var(--f-hand);font-style:normal;font-size:22px;color:#8a611a;line-height:1}
.regale{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.regale a{display:flex;align-items:center;gap:12px;background:var(--hc);color:var(--hf);text-decoration:none;border-radius:8px;padding:12px 14px;font-family:var(--f-display);font-weight:600;font-size:17px;line-height:1.2}
.regale img{width:54px;height:54px;object-fit:contain;background:var(--papier);border-radius:50%;padding:5px;box-sizing:border-box;flex:none}
.regale small{display:block;font-family:var(--f-text);font-weight:600;font-size:12.5px;opacity:.85}
@media (max-width:900px){.mittel,.regale{grid-template-columns:repeat(2,1fr)}.legende{grid-template-columns:1fr}}
@page{size:A4 landscape;margin:12mm}
@media print{main{padding:0;max-width:none}body,.karte,.regale a{-webkit-print-color-adjust:exact;print-color-adjust:exact}.karte,.schau,.legende li{break-inside:avoid}h2{break-after:avoid}}
'''


def nr(x, y, n):
    return '<circle cx="%s" cy="%s" r="15" fill="#2E2118" stroke="#FBF7EE" stroke-width="3"/><text x="%s" y="%s" text-anchor="middle" font-size="17" font-weight="700" fill="#F6EFE2">%s</text>' % (x, y, x, y + 6, n)


def ware(x, y, w, h, cols, n):
    s = ''
    bw = w / n
    for i in range(n):
        s += '<rect x="%.1f" y="%s" width="%.1f" height="%s" rx="3" fill="%s"/>' % (x + i * bw + 2, y, bw - 4, h, cols[i % len(cols)])
        s += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#FBF7EE" opacity=".85"/>' % (x + i * bw + 5, y + h * .45, bw - 10, h * .28)
    return s


sv = '<svg viewBox="0 0 1200 520" role="img" aria-label="Schaubild: Frontansicht des Geschäfts mit Eingang, Regal und Kassa und den Plätzen der Werbemittel"><title>Wo was im Geschäft hängt</title>'
sv += '<rect width="1200" height="520" fill="#F6EFE2"/><rect y="430" width="1200" height="90" fill="#E9DFCB"/><path d="M0 430H1200" stroke="#CDBFA5" stroke-width="2"/>'
sv += '<path d="M400 40V430M800 40V430" stroke="#CDBFA5" stroke-width="2" stroke-dasharray="3 9" stroke-linecap="round"/>'
for x, t, u in [(200, 'Eingang', 'aufmerksam machen'), (600, 'Regal', 'zum Produkt führen'), (1000, 'Kassa', 'Folder mitgeben')]:
    sv += '<text x="%s" y="52" text-anchor="middle" font-size="28" font-weight="600" fill="#2E2118" style="font-family:var(--f-display)">%s</text>' % (x, t)
    sv += '<text x="%s" y="82" text-anchor="middle" font-size="24" font-weight="600" fill="#8a611a" style="font-family:var(--f-hand)">%s</text>' % (x, u)
# --- Eingang: Tuer mit Plakat, Kundenstopper davor
sv += '<rect x="40" y="110" width="250" height="320" fill="#FBF7EE" stroke="#2E2118" stroke-width="5"/><path d="M165 110V430" stroke="#2E2118" stroke-width="4"/>'
sv += '<rect x="40" y="110" width="250" height="34" fill="#2E2118"/><text x="165" y="134" text-anchor="middle" font-size="15" font-weight="700" letter-spacing="3" fill="#F6EFE2">DEIN NAHVERSORGER</text>'
sv += '<rect x="150" y="270" width="6" height="34" rx="3" fill="#2E2118"/><rect x="174" y="270" width="6" height="34" rx="3" fill="#2E2118"/>'
sv += '<rect x="62" y="166" width="82" height="116" fill="#C8922E"/><ellipse cx="103" cy="206" rx="30" ry="15" fill="#FBF7EE"/><rect x="72" y="234" width="62" height="7" fill="#2E2118"/><rect x="72" y="246" width="62" height="7" fill="#FBF7EE"/><rect x="62" y="262" width="82" height="20" fill="#2E2118"/>'
sv += '<path d="M300 300L326 430M388 300L362 430M300 300H388" stroke="#6B4428" stroke-width="5" fill="none" stroke-linecap="round"/>'
sv += '<image href="aufsteller.svg" x="300" y="282" width="88" height="124.6"/><rect x="300" y="282" width="88" height="124.6" fill="none" stroke="#2E2118" stroke-width="3"/>'
sv += nr(62, 166, 5) + nr(300, 282, 1)
# --- Regal mit Regalstopper + Deckenhaenger
sv += '<path d="M600 96V150" stroke="#2E2118" stroke-width="2"/><rect x="430" y="92" width="340" height="8" fill="#CDBFA5"/><image href="deckenhaenger.svg" x="552" y="146" width="96" height="96"/>'
sv += '<rect x="440" y="258" width="320" height="172" fill="#B98552" stroke="#2E2118" stroke-width="5"/>'
for k, y in enumerate([258, 316, 374]):
    sv += '<rect x="446" y="%s" width="308" height="50" fill="#F2E7D2"/>' % (y + 4)
    sv += ware(450, y + 12, 300, 40, [['#C8922E', '#D9A441'], ['#2F4A2B', '#C8922E'], ['#A8322B', '#6B4428']][k], 8)
    sv += '<rect x="440" y="%s" width="320" height="8" fill="#8C5F36"/>' % (y + 52)
sv += '<image href="regalstopper-event.svg" x="748" y="268" width="58" height="63.7" preserveAspectRatio="xMidYMid slice"/>'
sv += nr(552, 162, 4) + nr(806, 268, 3)
# --- Kassa mit Aufsteller, Folder, Lautsprecher
sv += '<rect x="850" y="330" width="310" height="100" fill="#6B4428" stroke="#2E2118" stroke-width="5"/><rect x="842" y="318" width="326" height="16" rx="4" fill="#B98552" stroke="#2E2118" stroke-width="5"/>'
sv += '<rect x="1068" y="262" width="70" height="56" rx="6" fill="#2E2118"/><rect x="1076" y="270" width="54" height="26" rx="3" fill="#86A873"/><rect x="1090" y="236" width="26" height="26" fill="#5A4636"/>'
sv += '<image href="kassen-aufsteller.svg" x="880" y="208" width="77.5" height="110"/><rect x="880" y="208" width="77.5" height="110" fill="none" stroke="#2E2118" stroke-width="3"/>'
sv += '<g transform="translate(972,286)"><rect x="6" y="6" width="56" height="26" fill="#E9DFCB" stroke="#2E2118" stroke-width="2.5" transform="rotate(-6 34 19)"/><rect width="56" height="28" y="4" fill="#FBF7EE" stroke="#2E2118" stroke-width="2.5"/><circle cx="11" cy="18" r="4.5" fill="#C8922E"/><circle cx="22.5" cy="18" r="4.5" fill="#2F4A2B"/><circle cx="34" cy="18" r="4.5" fill="#A8322B"/><circle cx="45.5" cy="18" r="4.5" fill="#6B4428"/></g>'
sv += '<g transform="translate(1110,130)"><rect x="-26" y="-22" width="52" height="44" rx="8" fill="#2E2118"/><circle r="12" fill="#F6EFE2"/><circle r="5" fill="#2E2118"/><path d="M-40 -14a22 22 0 0 0 0 28M-52 -22a36 36 0 0 0 0 44" fill="none" stroke="#A8322B" stroke-width="4" stroke-linecap="round"/><path d="M0 -22V-34" stroke="#2E2118" stroke-width="3"/></g><rect x="1010" y="92" width="170" height="8" fill="#CDBFA5"/>'
sv += nr(880, 208, 2) + nr(1136, 108, 6) + nr(1034, 286, 7)
sv += '<g font-size="15.5" fill="#5A4636" font-weight="600">'
sv += '<text x="200" y="470" text-anchor="middle">1 Kundenstopper A1 vor der Tür · 5 Plakat an der Tür</text>'
sv += '<text x="600" y="470" text-anchor="middle">3 Regalstopper in der Preisschiene · 4 Deckenhänger</text>'
sv += '<text x="1000" y="470" text-anchor="middle">2 Kassen-Aufsteller · 7 Folder · 6 Durchsage</text></g>'
sv += '<path d="M120 495H1080" stroke="#8a611a" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 10"/><path d="M1070 486L1084 495L1070 504" fill="none" stroke="#8a611a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><text x="600" y="490" text-anchor="middle" font-size="0"> </text>'
sv += '</svg>'
HOEFE = [('backhof-kornblum', 'Backhof Kornblum', '#C8922E', '#2E2118', 'Brotregal'), ('kernhof-sulmtal', 'Kernhof Sulmtal', '#2F4A2B', '#F6EFE2', 'Öl & Feinkost'),
         ('obsthof-apfelleiten', 'Obsthof Apfelleiten', '#A8322B', '#F6EFE2', 'Getränke'), ('almgrund', 'Almgrund', '#6B4428', '#F6EFE2', 'Kühlregal')]
h = HEAD % ('Z’sammkommen – Werbung im Geschäft', css)
h += '''<main>
  <div class="kopf"><img src="../../assets/brand/signet.svg" alt="Z’sammkommen Signet"><div><p>Werbung · Im Geschäft</p><h1>Werbung im Geschäft</h1></div></div>
  <p class="lead">Ab drei Wochen vor dem Event trifft die Werbung unsere Kundinnen und Kunden dort, wo sie ohnehin einkaufen: beim Eingang, am Regal und an der Kassa. Im Budget: Regalstopper und Aufsteller € 40.</p>

  <div class="mittel">
    <a class="karte" href="aufsteller.svg"><div class="v"><img src="aufsteller.svg" alt="Kundenstopper A1"></div><div class="t"><span class="nr">1</span><h3>Kundenstopper</h3><p>Boden-Aufsteller vor dem Eingang, lädt schon am Gehsteig ein.</p><em>A1 hoch · 594 × 841 mm</em></div></a>
    <a class="karte" href="kassen-aufsteller.svg"><div class="v"><img src="kassen-aufsteller.svg" alt="Kassen-Aufsteller A5"></div><div class="t"><span class="nr">2</span><h3>Kassen-Aufsteller</h3><p>Tischaufsteller neben dem Folder-Stapel: „Folder hier mitnehmen“.</p><em>A5 hoch · 148 × 210 mm</em></div></a>
    <a class="karte" href="regalstopper-event.svg"><div class="v"><img class="frei" src="regalstopper-event.svg" alt="Regalstopper Event"></div><div class="t"><span class="nr">3</span><h3>Regalstopper</h3><p>„Kosten bei Z’sammkommen“ – steckt bei den Produkten der vier Höfe.</p><em>90 × 130 mm + Klemmlasche</em></div></a>
    <a class="karte" href="deckenhaenger.svg"><div class="v"><img class="rund" src="deckenhaenger.svg" alt="Deckenhänger rund"></div><div class="t"><span class="nr">4</span><h3>Deckenhänger</h3><p>Rund, beidseitig bedruckt, hängt über den Regalen der Höfe.</p><em>Ø 400 mm</em></div></a>
  </div>
  <p style="margin-top:16px">Dazu: <b>5</b> Event-Plakat an der Tür und an der Anschlagtafel · <b>6</b> <a href="kassendurchsage.html">Kassendurchsage (2 Texte)</a> · <b>7</b> Folder mit Genuss-Pass an der Kassa.</p>

  <h2>Wo was im Geschäft hängt</h2>
  <p>Der Weg durchs Geschäft folgt der AIDA-Formel: Am Eingang wecken wir Aufmerksamkeit, am Regal Interesse und Lust aufs Kosten, an der Kassa folgt die Handlung – der Folder kommt mit ins Sackerl.</p>
  <figure class="schau" style="margin:0">''' + sv + '''</figure>
  <ul class="legende">
    <li><em>Attention</em><strong>Eingang</strong>Kundenstopper am Gehsteig und Plakat an der Tür: Datum, Ort und „Eintritt frei“ sind im Vorbeigehen lesbar.</li>
    <li><em>Interest &amp; Desire</em><strong>Regal</strong>Deckenhänger zeigen von weitem, wo die Hof-Produkte stehen. Der Regalstopper ragt in den Gang: „Kosten bei Z’sammkommen“.</li>
    <li><em>Action</em><strong>Kassa</strong>Kassen-Aufsteller und Durchsage erinnern an den Folder mit Genuss-Pass – jede Kundin und jeder Kunde nimmt einen mit.</li>
  </ul>

  <h2>Die vier Regalbilder der Höfe</h2>
  <p>So stehen die Produkte der Höfe bei uns im Regal – mit Blockbildung, Leitprodukt auf Augenhöhe und eigenem Regalstopper.</p>
  <div class="regale">
'''
for (slug, name, c, f, wo) in HOEFE:
    h += '    <a href="../../firmen/%s/regal.html" style="--hc:%s;--hf:%s"><img src="../../firmen/%s/signet.svg" alt=""><span>%s<small>Regalbild · %s</small></span></a>\n' % (slug, c, f, slug, name, wo)
h += '''  </div>
  <p style="margin-top:36px"><a href="../social/index.html">Social-Media-Paket</a> · <a href="../schilder/index.html">Schilder für das Event</a> · <a href="../../index.html">Zur Startseite</a></p>
</main>
</body></html>
'''
open(W + 'geschaeft/index.html', 'w', encoding='utf-8').write(h)
print('rest ok')
