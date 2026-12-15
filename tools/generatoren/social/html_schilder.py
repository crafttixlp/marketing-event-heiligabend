#!/usr/bin/env python3
"""Schilder fuer das Event: Namensschilder, Wegweiser, Schiefertafel-Preisschilder, Uebersicht."""
import os
OUT = '/home/claude/marketing-event-heiligabend/site/werbung/schilder/'
os.makedirs(OUT, exist_ok=True)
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
HOEFE = [
    ('backhof-kornblum', 'Backhof Kornblum', '#C8922E', '#2E2118'),
    ('kernhof-sulmtal', 'Kernhof Sulmtal', '#2F4A2B', '#F6EFE2'),
    ('obsthof-apfelleiten', 'Obsthof Apfelleiten', '#A8322B', '#F6EFE2'),
    ('almgrund', 'Almgrund', '#6B4428', '#F6EFE2'),
]
HINWEIS = '<p class="hinweis"><a href="index.html">← Schilder-Übersicht</a> · %s · Drucken: Strg + P, Ränder „Keine“, Hintergrundgrafiken an, Skalierung 100 %%.</p>\n'


def marken(xs, ys, w, h, l=5, gap=2):
    """Schnittmarken ausserhalb des Rasters (mm, relativ zum Blatt)."""
    d = ''
    for x in xs:
        d += 'M%s %sv%s M%s %sv%s ' % (x, ys[0] - gap - l, l, x, ys[-1] + gap, l)
    for y in ys:
        d += 'M%s %sh%s M%s %sh%s ' % (xs[0] - gap - l, y, l, xs[-1] + gap, y, l)
    return '<svg class="marken" viewBox="0 0 %s %s" aria-hidden="true"><path d="%s" fill="none" stroke="#2E2118" stroke-width=".25"/></svg>' % (w, h, d)


# =========================================================== Namensschilder
css = '''
html,body{margin:0;padding:0}
body{background:#d9d2c4;font-family:var(--f-text);color:var(--braun)}
.hinweis{max-width:210mm;margin:14px auto 0;padding:0 8px;font-size:14px;color:var(--braun-weich)}
.hinweis a{color:#8a611a}
.blatt{position:relative;width:210mm;height:297mm;margin:14px auto;background:#fff;box-shadow:0 6px 30px rgba(46,33,24,.3);overflow:hidden}
.blatt *{box-sizing:border-box}
.marken{position:absolute;inset:0;width:100%;height:100%}
.kopfzeile{position:absolute;left:15mm;top:14mm;font-size:3.2mm;letter-spacing:.08em;text-transform:uppercase;color:var(--braun-weich);font-weight:600}
.raster{position:absolute;left:15mm;top:38.5mm;display:grid;grid-template-columns:repeat(2,90mm);grid-template-rows:repeat(4,55mm)}
.schild{position:relative;width:90mm;height:55mm;background:var(--papier);overflow:hidden;outline:.2mm dotted #b9a88c;outline-offset:-.1mm}
.schild .band{position:absolute;left:0;right:0;top:0;height:16.5mm;background:var(--tc);display:flex;align-items:center;justify-content:space-between;padding:0 5mm}
.schild .band img{height:10.6mm;display:block}
.schild .band .team{font-family:var(--f-display);font-weight:600;font-size:4.1mm;line-height:1.1;text-align:right;color:var(--tf)}
.schild .band .team small{display:block;font-family:var(--f-text);font-weight:700;font-size:2.1mm;letter-spacing:.16em;text-transform:uppercase;opacity:.85;margin-bottom:.6mm}
.schild .name{position:absolute;left:5mm;right:5mm;top:22.6mm;font-family:var(--f-display);font-weight:600;font-size:9.4mm;line-height:1;letter-spacing:-.01em;white-space:nowrap}
.schild .funktion{position:absolute;left:5mm;right:5mm;top:36.2mm;font-weight:700;font-size:3.5mm;letter-spacing:.14em;text-transform:uppercase;color:var(--ta);white-space:nowrap}
.schild .linie{position:absolute;left:5mm;right:5mm;border-bottom:.3mm solid #b9a88c}
.schild .linie i{position:absolute;left:0;top:.8mm;font-style:normal;font-size:2.2mm;letter-spacing:.12em;text-transform:uppercase;color:#8d7b63}
.schild .gruss{position:absolute;right:5mm;bottom:5.2mm;font-family:var(--f-hand);font-weight:600;font-size:5mm;line-height:1;color:var(--braun-weich)}
.schild .farben{position:absolute;left:0;right:0;bottom:0;height:2.4mm;display:flex}
.schild .farben b{flex:1}
@page{size:A4 portrait;margin:0}
@media print{html,body{background:none}.hinweis{display:none}.blatt{margin:0;box-shadow:none;page-break-after:always;break-after:page}.blatt:last-child{page-break-after:auto;break-after:auto}}
'''
FARBEN = '<div class="farben"><b style="background:#C8922E"></b><b style="background:#2F4A2B"></b><b style="background:#A8322B"></b><b style="background:#6B4428"></b></div>'


def schild(team, klein, name, funktion, tc, tf, ta):
    s = '<div class="schild" style="--tc:%s;--tf:%s;--ta:%s"><div class="band"><img src="../../assets/brand/logo-negativ.svg" alt="Z’sammkommen"><div class="team"><small>%s</small>%s</div></div>' % (tc, tf, ta, klein, team)
    if name:
        s += '<div class="name">%s</div><div class="funktion">%s</div>' % (name, funktion)
    else:
        s += '<div class="linie" style="top:32mm"><i>Name</i></div><div class="linie" style="top:42mm"><i>Funktion</i></div>'
    s += ('<div class="gruss">Ich helf dir gern!</div>' if name else '') + FARBEN + '</div>'
    return s


seiten = [
    ('Händler-Team', 'Dein Nahversorger', '#2E2118', '#F6EFE2', '#8A5A12', [
        ('Katharina Lang', 'Eventleitung'), ('Markus Pichler', 'Kassa'), ('Lena Hofer', 'Vorbestellung'),
        ('Daniel Gruber', 'Springer'), ('Sophie Wagner', 'Jausenecke')]),
    ('Backhof Kornblum', 'Stand 1', '#C8922E', '#2E2118', '#8A5A12', [('Maria Kornblum', 'Bäckermeisterin'), ('Jakob Kornblum', 'Schau-Flechten · Kinderecke')]),
    ('Kernhof Sulmtal', 'Stand 2', '#2F4A2B', '#F6EFE2', '#2F4A2B', [('Josef Sulmtaler', 'Ölmüller'), ('Theresa Sulmtaler', 'Verkostung')]),
    ('Obsthof Apfelleiten', 'Stand 3', '#A8322B', '#F6EFE2', '#A8322B', [('Anna Leitner', 'Obstbaumeisterin'), ('Paul Leitner', 'Ausschank')]),
    ('Almgrund', 'Stand 4', '#6B4428', '#F6EFE2', '#6B4428', [('Franz Almer', 'Käsemeister'), ('Eva Almer', 'Verkostung')]),
]
h = HEAD % ('Z’sammkommen – Namensschilder (A4, 8 × 90 × 55 mm)', css)
h += HINWEIS % 'Namensschilder 90 × 55 mm, 8 pro A4 – eine Seite für das Händler-Team, je eine pro Hof. Alle Namen sind Beispiele; leere Schilder zum Beschriften'
xs, ys = [15, 105, 195], [38.5, 93.5, 148.5, 203.5, 258.5]
for (team, klein, tc, tf, ta, leute) in seiten:
    h += '<section class="blatt">' + marken(xs, ys, 210, 297)
    h += '<div class="kopfzeile">Namensschilder · %s · Karton 250 g/m² · an den Marken schneiden</div><div class="raster">' % team
    for i in range(8):
        n, f = leute[i] if i < len(leute) else ('', '')
        h += schild(team, klein, n, f, tc, tf, ta)
    h += '</div></section>\n'
h += '</body></html>\n'
open(OUT + 'namensschilder.html', 'w', encoding='utf-8').write(h)

# =========================================================== Wegweiser A3 quer
css = '''
html,body{margin:0;padding:0}
body{background:#d9d2c4;font-family:var(--f-text);color:var(--braun)}
.hinweis{max-width:1100px;margin:14px auto 0;padding:0 16px;font-size:14px;color:var(--braun-weich)}
.hinweis a{color:#8a611a}
.wahl{max-width:calc(420*var(--u));margin:18px auto 6px;font-size:13px;color:var(--braun-weich);display:flex;gap:6px;align-items:center;--u:min(1mm,calc((100vw - 32px)/420))}
.wahl button{font:inherit;font-weight:600;border:1px solid #b9a88c;background:var(--papier);color:var(--braun);border-radius:20px;padding:3px 12px;cursor:pointer}
.wahl button.an{background:var(--braun);color:var(--creme);border-color:var(--braun)}
.blatt{--u:min(1mm,calc((100vw - 32px)/420));position:relative;width:calc(420*var(--u));height:calc(297*var(--u));margin:0 auto 10px;overflow:hidden;background:var(--bg);color:var(--fg);box-shadow:0 6px 30px rgba(46,33,24,.3);display:flex;align-items:center;gap:calc(22*var(--u));padding:0 calc(30*var(--u))}
.blatt *{box-sizing:border-box}
.blatt[data-pfeil=rechts]{flex-direction:row-reverse}
.blatt[data-pfeil=ohne] .zeiger{display:none}
.blatt[data-pfeil=ohne]{justify-content:center;text-align:center}
.zeiger{flex:0 0 calc(150*var(--u));height:calc(150*var(--u))}
.zeiger svg{display:block;width:100%;height:100%}
.zeiger .pf{transform-origin:100px 100px;transform:rotate(var(--rot,0deg))}
.blatt[data-pfeil=links]{--rot:-90deg}.blatt[data-pfeil=rechts]{--rot:90deg}.blatt[data-pfeil=gerade]{--rot:0deg}.blatt[data-pfeil=hier]{--rot:180deg}
.text{flex:1;min-width:0}
.ober{font-weight:700;font-size:calc(7.2*var(--u));letter-spacing:.16em;text-transform:uppercase;color:var(--ak);margin:0 0 calc(3*var(--u))}
h1{font-family:var(--f-display);font-weight:600;font-size:calc(var(--gr,44)*var(--u));line-height:.98;letter-spacing:-.015em;margin:0}
h1 em{font-style:italic;color:var(--ak)}
.unter{font-family:var(--f-hand);font-weight:600;font-size:calc(15.5*var(--u));line-height:1.08;margin:calc(7*var(--u)) 0 0;color:var(--ak2,var(--fg))}
.hoflogo{display:block;height:calc(62*var(--u));margin:0 0 calc(8*var(--u))}
.blatt[data-pfeil=ohne] .hoflogo{margin-left:auto;margin-right:auto}
.marke{position:absolute;right:calc(14*var(--u));bottom:calc(11*var(--u));height:calc(21*var(--u))}
.blatt[data-pfeil=rechts] .marke{right:auto;left:calc(14*var(--u))}
.fuss{position:absolute;left:calc(14*var(--u));bottom:calc(12*var(--u));font-size:calc(4.6*var(--u));letter-spacing:.14em;text-transform:uppercase;font-weight:600;opacity:.7}
.blatt[data-pfeil=rechts] .fuss{left:auto;right:calc(14*var(--u))}
@page{size:A3 landscape;margin:0}
@media print{html,body{background:none}.hinweis,.wahl{display:none}.blatt{--u:1mm;margin:0;box-shadow:none;page-break-after:always;break-after:page}.blatt:last-of-type{page-break-after:auto;break-after:auto}}
'''
C = dict(creme='#F6EFE2', papier='#FBF7EE', leinen='#E9DFCB', braun='#2E2118', gold='#C8922E', hgold='#E6B455')


def zeiger(teller, ring, pfeil, boegen):
    a = ''.join('<path d="%s" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>' % (d, c) for d, c in zip(
        ['M9.8 77.5A93 93 0 0 1 77.5 9.8', 'M122.5 9.8A93 93 0 0 1 190.2 77.5', 'M190.2 122.5A93 93 0 0 1 122.5 190.2', 'M77.5 190.2A93 93 0 0 1 9.8 122.5'], boegen))
    return ('<div class="zeiger"><svg viewBox="0 0 200 200" aria-hidden="true">%s<circle cx="100" cy="100" r="76" fill="%s"/><circle cx="100" cy="100" r="68" fill="none" stroke="%s" stroke-width="1"/>'
            '<g class="pf"><path d="M100 146V60M66 92L100 56L134 92" fill="none" stroke="%s" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/></g></svg></div>') % (a, teller, ring, pfeil)


BUNT = ['#C8922E', '#2F4A2B', '#A8322B', '#6B4428']
HELLB = ['#D9A441', '#86A873', '#D4594E', '#B5805A']
blaetter = []
blaetter.append(dict(titel='Eingang / Willkommen', pfeil='gerade', bg=C['creme'], fg=C['braun'], ak='#8A5A12', z=zeiger(C['papier'], C['gold'], C['braun'], BUNT),
                     ober='Z’sammkommen · Eingang', h1='Herzlich <em>willkommen!</em>', gr=40, unter='Genuss-Pass und Kostprobe gibt’s gleich beim Empfang.', neg=False))
prod = ['Striezel · Allerseelenwecken · Kürbiskernbrot', 'Kürbiskernöl · Kerne · Pesto · Krokant · Chutney', 'Sturm · Most · Apfelsaft · Apfelchips · Balsamessig', 'Bergkäse · Steirerkas · Speck · Hirschsalami · Wildpastete']
for i, (slug, name, col, fg) in enumerate(HOEFE):
    bo = ['rgba(251,247,238,.3)'] * 4
    bo[i] = C['papier']
    blaetter.append(dict(titel='Stand %d – %s' % (i + 1, name), pfeil=['links', 'links', 'rechts', 'rechts'][i], bg=col, fg='#FBF7EE' if i else C['braun'],
                         ak=C['braun'] if i == 0 else C['hgold'], ak2='#FBF7EE' if i else C['braun'], z=zeiger(C['papier'], col, col if i else '#8A5A12', bo),
                         logo='../../firmen/%s/logo-negativ.svg' % slug, alt=name, ober='', h1='Stand %d' % (i + 1), gr=58, unter=prod[i], neg=True))
blaetter += [
    dict(titel='Jausenecke', pfeil='rechts', bg=C['leinen'], fg=C['braun'], ak='#A8322B', z=zeiger(C['papier'], C['gold'], '#A8322B', BUNT),
         ober='Hinsetzen & genießen', h1='Jausen<em>ecke</em>', gr=50, unter='Jausenbrettl · Kürbiscremesuppe · Maroni · Striezel mit Kaffee · Sturm, Most & Saft', neg=False),
    dict(titel='Kinderecke', pfeil='links', bg=C['creme'], fg=C['braun'], ak='#8A5A12', z=zeiger(C['gold'], C['papier'], C['braun'], BUNT),
         ober='Für unsere kleinen Gäste', h1='Kinder<em>ecke</em>', gr=50, unter='Mini-Striezel selber flechten – betreut vom Backhof Kornblum.', neg=False),
    dict(titel='Kassa & Vorbestellung', pfeil='gerade', bg=C['braun'], fg=C['creme'], ak=C['hgold'], z=zeiger(C['creme'], C['gold'], C['braun'], HELLB),
         ober='Beim Ausgang', h1='Kassa &amp; <em>Vorbestellung</em>', gr=36, unter='Jausenpaket € 39,– · Vorbestellungen abholen am 29. und 30. Oktober im Geschäft.', neg=True),
    dict(titel='Fotopunkt', pfeil='hier', bg=C['papier'], fg=C['braun'], ak='#A8322B', z=zeiger(C['braun'], C['gold'], C['hgold'], BUNT),
         ober='Fotopunkt an der Tafel', h1='Bitte <em>lächeln!</em>', gr=44, unter='Foto machen, teilen und markieren: <b style="font-size:1.5em;color:#A8322B;white-space:nowrap">#zsammkommen</b>', neg=False),
    dict(titel='Aktionsfläche', pfeil='gerade', bg=C['braun'], fg=C['creme'], ak=C['hgold'], z=zeiger(C['creme'], C['gold'], C['braun'], HELLB),
         ober='Hier ist was los', h1='Aktions<em>fläche</em>', gr=38, unter='11:00 Schau-Flechten · 13:00 Kernöl-Verkostung · 15:00 Käse & Most · 16:30 Verlosung', neg=True),
]
h = HEAD % ('Z’sammkommen – Wegweiser (A3 quer)', css)
h += HINWEIS % 'Wegweiser A3 quer, 10 Blätter. Pfeilrichtung je Blatt mit den Knöpfen wählen (am Bildschirm), dann drucken – so passt jedes Schild zu seinem Platz in der Halle'
for n, b in enumerate(blaetter):
    h += '<div class="wahl" data-fuer="b%d"><b>%d · %s</b> – Pfeil:' % (n, n + 1, b['titel'])
    for key, lab in [('links', '← links'), ('gerade', '↑ geradeaus'), ('rechts', '→ rechts'), ('hier', '↓ hier'), ('ohne', 'ohne')]:
        h += '<button type="button" data-p="%s"%s>%s</button>' % (key, ' class="an"' if key == b['pfeil'] else '', lab)
    h += '</div>\n'
    st = '--bg:%s;--fg:%s;--ak:%s;--gr:%s;' % (b['bg'], b['fg'], b['ak'], b['gr']) + ('--ak2:%s;' % b['ak2'] if 'ak2' in b else '')
    h += '<section class="blatt" id="b%d" data-pfeil="%s" style="%s">%s<div class="text">' % (n, b['pfeil'], st, b['z'])
    if 'logo' in b:
        h += '<img class="hoflogo" src="%s" alt="%s">' % (b['logo'], b['alt'])
    if b['ober']:
        h += '<p class="ober">%s</p>' % b['ober']
    h += '<h1>%s</h1><p class="unter">%s</p></div>' % (b['h1'], b['unter'].replace(' & ', ' &amp; '))
    h += '<img class="marke" src="../../assets/brand/%s" alt="Z’sammkommen">' % ('logo-negativ.svg' if b['neg'] else 'logo.svg')
    h += '<div class="fuss">Sa, 23.10.2027 · Seifenfabrik Graz</div></section>\n'
h += '''<script>
document.querySelectorAll('.wahl button').forEach(function(k){k.addEventListener('click',function(){
  var w=k.parentNode;document.getElementById(w.getAttribute('data-fuer')).setAttribute('data-pfeil',k.getAttribute('data-p'));
  w.querySelectorAll('button').forEach(function(x){x.classList.toggle('an',x===k)});});});
</script>
</body></html>
'''
open(OUT + 'wegweiser.html', 'w', encoding='utf-8').write(h)

# =========================================================== Schiefertafel-Preisschilder
PRODUKTE = [
    (0, [('Allerheiligen&shy;striezel', 'klassisch', '5,90'), ('Nuss-Striezel', '', '7,40'), ('Mini-Striezel', '4 Stück', '4,90'), ('Allerseelen&shy;wecken', '', '3,20'), ('Kürbiskernbrot', 'Bio', '5,60')]),
    (1, [('Steirisches Kürbiskernöl', '0,5 l', '16,90'), ('Kürbiskerne', 'geröstet & gesalzen', '5,90'), ('Kürbiskern-Pesto', '', '6,50'), ('Kürbiskern-Krokant', '', '4,90'), ('Kürbis-Chutney', '', '5,40')]),
    (2, [('Schilcher-Sturm', '', '6,90'), ('Steirischer Apfelmost', '', '5,50'), ('Naturtrüber Apfelsaft', '', '3,40'), ('Apfelchips', '', '3,90'), ('Apfel-Balsamessig', '', '8,90')]),
    (3, [('Bergkäse', '', '7,90'), ('Steirerkas', '', '5,20'), ('Hausgeselchter Bauernspeck', '', '9,80'), ('Hirschsalami', '', '8,90'), ('Wildpastete', '', '6,90')]),
]
KREIDE = ['#E9BE6A', '#A9C596', '#E88D83', '#D3A47C']
css = '''
html,body{margin:0;padding:0}
body{background:#d9d2c4;font-family:var(--f-text);color:var(--braun)}
.hinweis{max-width:210mm;margin:14px auto 0;padding:0 8px;font-size:14px;color:var(--braun-weich)}
.hinweis a{color:#8a611a}
.blatt{position:relative;width:210mm;height:297mm;margin:14px auto;background:#fff;box-shadow:0 6px 30px rgba(46,33,24,.3);overflow:hidden}
.blatt *{box-sizing:border-box}
.marken{position:absolute;inset:0;width:100%;height:100%}
.kopfzeile{position:absolute;left:12mm;top:7.5mm;font-size:3mm;letter-spacing:.08em;text-transform:uppercase;color:var(--braun-weich);font-weight:600}
.raster{position:absolute;left:12mm;top:16.5mm;display:grid;grid-template-columns:repeat(3,62mm);grid-template-rows:repeat(4,66mm)}
.tafel{position:relative;width:62mm;height:66mm;background:#9A6A3C;padding:3mm;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.tafel::before{content:"";position:absolute;inset:0;border:.5mm solid #6E4826;pointer-events:none}
.schiefer{position:relative;width:100%;height:100%;border-radius:.8mm;overflow:hidden;color:#F4EEE2;text-align:center;
  background:radial-gradient(ellipse 70% 45% at 28% 22%,rgba(255,255,255,.07),transparent 70%),radial-gradient(ellipse 60% 40% at 78% 80%,rgba(255,255,255,.055),transparent 70%),#2C302F;
  box-shadow:inset 0 0 0 .4mm #1D201F}
.hof{position:absolute;left:0;right:0;top:4.2mm;font-weight:700;font-size:2.5mm;letter-spacing:.2em;text-transform:uppercase;color:var(--k)}
.hof::before{content:"";display:inline-block;width:2.2mm;height:2.2mm;border-radius:50%;background:var(--k);margin-right:1.6mm;vertical-align:-.15mm}
.pname{position:absolute;left:3mm;right:3mm;top:9.2mm;height:20mm;display:flex;flex-direction:column;justify-content:center;font-family:var(--f-hand);font-weight:700;font-size:8.2mm;line-height:.92;hyphens:manual}
.pname small{display:block;font-weight:500;font-size:5.2mm;line-height:1;margin-top:.8mm;color:#D8D2C6}
.strich{position:absolute;left:11mm;right:11mm;top:31mm;height:2.4mm}
.strich svg{display:block;width:100%;height:100%}
.preis{position:absolute;left:0;right:0;top:32.4mm;font-family:var(--f-hand);font-weight:700;font-size:19.5mm;line-height:1;color:#FFFDF7;white-space:nowrap}
.preis i{font-style:normal;font-size:.56em;margin-right:.12em;color:var(--k)}
.messe{position:absolute;left:0;right:0;bottom:2.6mm;font-size:2.1mm;letter-spacing:.18em;text-transform:uppercase;font-weight:600;color:#A7A39A}
.leer .pname{border-bottom:.3mm dashed #777;height:16mm;top:11mm;left:6mm;right:6mm}
@page{size:A4 portrait;margin:0}
@media print{html,body{background:none}.hinweis{display:none}.blatt{margin:0;box-shadow:none;page-break-after:always;break-after:page}.blatt:last-child{page-break-after:auto;break-after:auto}}
'''
STRICH = '<div class="strich"><svg viewBox="0 0 160 10" preserveAspectRatio="none" aria-hidden="true"><path d="M2 6C30 2 52 8 80 5C108 2 130 8 158 4" fill="none" stroke="%s" stroke-width="1.6" stroke-linecap="round"/></svg></div>'
tafeln = []
for hi, liste in PRODUKTE:
    for (n, zusatz, p) in liste:
        tafeln.append('<div class="tafel"><div class="schiefer" style="--k:%s"><div class="hof">%s</div><div class="pname"><span>%s</span>%s</div>%s<div class="preis"><i>€</i>%s</div><div class="messe">Messepreis · Z’sammkommen</div></div></div>' % (
            KREIDE[hi], HOEFE[hi][1], n, '<small>%s</small>' % zusatz.replace('&', '&amp;') if zusatz else '', STRICH % KREIDE[hi], p))
for _ in range(4):
    tafeln.append('<div class="tafel leer"><div class="schiefer" style="--k:#E6B455"><div class="hof">Z’sammkommen</div><div class="pname"></div>%s<div class="preis"><i>€</i>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</div><div class="messe">Reserve · mit Kreidestift beschriften</div></div></div>' % (STRICH % '#E6B455'))
h = HEAD % ('Z’sammkommen – Schiefertafel-Preisschilder (12 pro A4)', css)
h += HINWEIS % 'Preisschilder im Schiefertafel-Look, 62 × 66 mm, 12 pro A4 (20 Produkte + 4 Reserve)'
xs = [12, 74, 136, 198]
ys = [16.5, 82.5, 148.5, 214.5, 280.5]
for s in range(2):
    h += '<section class="blatt">' + marken(xs, ys, 210, 297, 4, 1.5)
    h += '<div class="kopfzeile">Preisschilder Tafel „Der Tisch“ · Blatt %d von 2 · Karton 300 g/m², matt</div><div class="raster">%s</div></section>\n' % (s + 1, ''.join(tafeln[s * 12:(s + 1) * 12]))
h += '</body></html>\n'
open(OUT + 'preisschild-tafel.html', 'w', encoding='utf-8').write(h)

# =========================================================== Uebersicht
css = '''
body{margin:0;background:var(--papier);color:var(--braun);font-family:var(--f-text);line-height:1.5}
main{max-width:1120px;margin:0 auto;padding:36px 24px 64px}
.kopf{display:flex;align-items:center;gap:20px;margin-bottom:6px}
.kopf img{width:86px;height:auto}
.kopf p{margin:0;font-weight:700;font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:#8a611a}
h1{font-family:var(--f-display);font-weight:600;font-size:38px;line-height:1.1;margin:0}
.lead{margin:10px 0 30px;color:var(--braun-weich);max-width:68ch;font-size:18px}
.karten{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.karte{display:flex;flex-direction:column;background:var(--creme);border:1px solid var(--leinen);border-radius:8px;overflow:hidden;color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s}
.karte:hover{transform:translateY(-3px);box-shadow:0 10px 26px rgba(46,33,24,.16)}
.vorschau{height:230px;background:#d9d2c4;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:18px}
.karte .t{padding:16px 18px 18px}
.karte h2{font-family:var(--f-display);font-weight:600;font-size:23px;margin:0 0 4px}
.karte p{margin:0;font-size:15.5px;color:var(--braun-weich)}
.karte em{display:block;font-family:var(--f-hand);font-style:normal;font-size:22px;color:#8a611a;line-height:1.1;margin-top:8px}
.mini-schild{width:230px;height:140px;background:var(--papier);border-radius:3px;box-shadow:0 4px 14px rgba(46,33,24,.25);overflow:hidden;position:relative;transform:rotate(-3deg)}
.mini-schild .b{height:42px;background:var(--braun);display:flex;align-items:center;padding:0 12px}
.mini-schild .b img{height:27px}
.mini-schild b{display:block;font-family:var(--f-display);font-weight:600;font-size:25px;margin:14px 12px 0;line-height:1}
.mini-schild span{display:block;margin:7px 12px 0;font-weight:700;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#8a5a12}
.mini-schild i{position:absolute;left:0;right:0;bottom:0;height:6px;background:linear-gradient(90deg,#C8922E 25%,#2F4A2B 25% 50%,#A8322B 50% 75%,#6B4428 75%)}
.mini-weg{width:270px;height:191px;background:var(--kernoelgruen);box-shadow:0 4px 14px rgba(46,33,24,.25);display:flex;align-items:center;gap:16px;padding:0 20px;color:var(--papier)}
.mini-weg svg{width:96px;height:96px;flex:none}
.mini-weg b{font-family:var(--f-display);font-weight:600;font-size:38px;line-height:1}
.mini-weg span{display:block;font-family:var(--f-hand);font-size:17px;color:#E6B455;font-weight:600;margin-top:4px}
.mini-tafel{width:150px;height:160px;background:#9A6A3C;padding:8px;box-shadow:0 4px 14px rgba(46,33,24,.3);transform:rotate(3deg)}
.mini-tafel div{height:100%;background:#2C302F;color:#fff;text-align:center;font-family:var(--f-hand);font-weight:700;border-radius:2px;padding-top:12px}
.mini-tafel small{display:block;font-family:var(--f-text);font-size:7.5px;letter-spacing:.2em;text-transform:uppercase;color:#E9BE6A}
.mini-tafel b{display:block;font-size:21px;line-height:1;margin-top:10px}
.mini-tafel strong{display:block;font-size:46px;line-height:1.1}
h3{font-family:var(--f-display);font-weight:600;font-size:22px;margin:42px 0 10px}
table{border-collapse:collapse;width:100%;font-size:15.5px}
th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--leinen);vertical-align:top}
th{font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--braun-weich)}
a{color:#8a611a}
@media (max-width:860px){.karten{grid-template-columns:1fr}}
@page{size:A4 portrait;margin:14mm}
@media print{main{padding:0}.karte{break-inside:avoid}}
'''
h = HEAD % ('Z’sammkommen – Schilder für das Event', css)
h += '''<main>
  <div class="kopf"><img src="../../assets/brand/signet.svg" alt="Z’sammkommen Signet"><div><p>Werbung · Schilder</p><h1>Schilder für das Event</h1></div></div>
  <p class="lead">Alles, was am 23. Oktober 2027 in der Seifenfabrik hängt, steht oder angesteckt wird – im Event-Design, zum Selberdrucken. Im Budget: Beschilderung € 40, Namensschilder € 15.</p>
  <div class="karten">
    <a class="karte" href="namensschilder.html"><div class="vorschau"><div class="mini-schild"><div class="b"><img src="../../assets/brand/logo-negativ.svg" alt=""></div><b>Katharina Lang</b><span>Eventleitung</span><i></i></div></div>
      <div class="t"><h2>Namensschilder</h2><p>90 × 55 mm, 8 pro A4 mit Schnittmarken. Eine Seite für das Händler-Team, je eine in den 4 Hoffarben.</p><em>5 Blätter · A4 hoch</em></div></a>
    <a class="karte" href="wegweiser.html"><div class="vorschau"><div class="mini-weg"><svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92" fill="#FBF7EE"/><path d="M146 100H60M92 66L56 100L92 134" fill="none" stroke="#2F4A2B" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg><div><b>Stand 2</b><span>Kernhof Sulmtal</span></div></div></div>
      <div class="t"><h2>Wegweiser</h2><p>Eingang, Stand 1–4 in Hoffarbe mit Logo, Jausenecke, Kinderecke, Kassa &amp; Vorbestellung, Fotopunkt, Aktionsfläche – Pfeilrichtung wählbar.</p><em>10 Blätter · A3 quer</em></div></a>
    <a class="karte" href="preisschild-tafel.html"><div class="vorschau"><div class="mini-tafel"><div><small>Kernhof Sulmtal</small><b>Kürbiskernöl 0,5 l</b><strong>€ 16,90</strong></div></div></div>
      <div class="t"><h2>Preisschilder Schiefertafel</h2><p>Für alle 20 Produkte auf der Tafel „Der Tisch“, 62 × 66 mm, 12 pro A4, plus 4 leere Reserve-Schilder.</p><em>2 Blätter · A4 hoch</em></div></a>
  </div>
  <h3>Wo welches Schild hinkommt</h3>
  <table>
    <tr><th>Schild</th><th>Platz in der Halle</th><th>Stück</th><th>Druck</th></tr>
    <tr><td>Willkommen / Eingang</td><td>Staffelei vor dem Eingang, neben dem großen Plakat</td><td>1</td><td>A3, Karton</td></tr>
    <tr><td>Stand 1–4</td><td>über jeder Verkostungstheke, zusätzlich als Richtungsschild im Rundgang</td><td>je 2</td><td>A3, Karton</td></tr>
    <tr><td>Jausenecke, Kinderecke, Aktionsfläche</td><td>an der jeweiligen Fläche in Augenhöhe</td><td>je 1</td><td>A3</td></tr>
    <tr><td>Kassa &amp; Vorbestellung</td><td>beim Ausgang, gut sichtbar vom Rundgang</td><td>2</td><td>A3</td></tr>
    <tr><td>Fotopunkt #zsammkommen</td><td>an der Stirnseite der Tafel</td><td>1</td><td>A3</td></tr>
    <tr><td>Preisschilder</td><td>bei jedem Produktblock auf der Tafel und an den Ständen</td><td>20 (+4)</td><td>A4, Karton 300 g/m²</td></tr>
    <tr><td>Namensschilder</td><td>5 Personen Händler-Team, je 2 Personen pro Hof</td><td>13</td><td>A4, Karton 250 g/m², Ansteckhülle</td></tr>
  </table>
  <p style="margin-top:34px"><a href="../geschaeft/index.html">Werbung im Geschäft</a> · <a href="../social/index.html">Social-Media-Paket</a> · <a href="../../index.html">Zur Startseite</a></p>
</main>
</body></html>
'''
open(OUT + 'index.html', 'w', encoding='utf-8').write(h)
print('schilder ok')
