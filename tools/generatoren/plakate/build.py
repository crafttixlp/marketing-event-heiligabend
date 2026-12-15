import os,sys
sys.path.insert(0,'/tmp/plakate')
from lib import *
from tafel import tafel
from korb import korb
D='/home/claude/marketing-event-heiligabend/site/werbung/plakate/'
def u(v): return f'calc({v}*var(--u))'
HEAD='''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/brand.css">
<link rel="stylesheet" href="plakate.css">
<style>
%s
</style>
</head>
<body>
'''
import re
def css(s):  # "12u" -> calc(12*var(--u))
    return re.sub(r'(?<![\w.#])(-?(?:\d+\.?\d*|\.\d+))u\b', lambda m:f'calc({m.group(1)}*var(--u))', s)
QR='''<svg viewBox="0 0 100 100" role="img" aria-label="Platzhalter für den QR-Code zur Event-Seite">
<rect x="1.5" y="1.5" width="97" height="97" rx="4" fill="none" stroke="#2E2118" stroke-width="1.6" stroke-dasharray="4 3"/>
<g fill="none" stroke="#2E2118" stroke-width="5"><rect x="10.5" y="10.5" width="20" height="20"/><rect x="69.5" y="10.5" width="20" height="20"/><rect x="10.5" y="69.5" width="20" height="20"/></g>
<g fill="#2E2118"><rect x="16.5" y="16.5" width="8" height="8"/><rect x="75.5" y="16.5" width="8" height="8"/><rect x="16.5" y="75.5" width="8" height="8"/>
<rect x="40" y="10" width="6" height="6"/><rect x="52" y="16" width="6" height="6"/><rect x="40" y="24" width="6" height="6"/><rect x="10" y="40" width="6" height="6"/><rect x="22" y="52" width="6" height="6"/><rect x="84" y="40" width="6" height="6"/><rect x="78" y="52" width="6" height="6"/><rect x="40" y="84" width="6" height="6"/><rect x="52" y="78" width="6" height="6"/><rect x="72" y="72" width="6" height="6"/><rect x="84" y="84" width="6" height="6"/><rect x="72" y="84" width="6" height="6"/><rect x="84" y="72" width="6" height="6"/></g>
<g transform="translate(50,50) scale(.2) translate(-100,-100)"><circle cx="100" cy="100" r="118" fill="#FBF7EE"/>
<path d="M22.38 80.65 A80 80 0 0 1 80.65 22.38" fill="none" stroke="#C8922E" stroke-width="19" stroke-linecap="round"/><path d="M119.35 22.38 A80 80 0 0 1 177.62 80.65" fill="none" stroke="#2F4A2B" stroke-width="19" stroke-linecap="round"/><path d="M177.62 119.35 A80 80 0 0 1 119.35 177.62" fill="none" stroke="#A8322B" stroke-width="19" stroke-linecap="round"/><path d="M80.65 177.62 A80 80 0 0 1 22.38 119.35" fill="none" stroke="#6B4428" stroke-width="19" stroke-linecap="round"/><circle cx="100" cy="100" r="42" fill="none" stroke="#2E2118" stroke-width="18"/><circle cx="100" cy="100" r="20" fill="#2E2118"/></g>
</svg>'''
HOEFE='''<div class="hoefe">
    <img src="../../firmen/backhof-kornblum/logo.svg" alt="Backhof Kornblum – Steirische Backtradition">
    <img src="../../firmen/kernhof-sulmtal/logo.svg" alt="Kernhof Sulmtal – Kürbiskernöl aus eigener Presse">
    <img src="../../firmen/obsthof-apfelleiten/logo.svg" alt="Obsthof Apfelleiten – Most, Saft, Sturm vom Hang">
    <img src="../../firmen/almgrund/logo.svg" alt="Almgrund – Hofkäserei &amp; Selcherei">
  </div>'''
TAFEL=f'<svg viewBox="0 100 1000 660" role="img" aria-label="Lange gedeckte Holztafel mit Striezel, Brot, Kürbissen, Kernöl, Kerzen, Most, Äpfeln, Käse und Speck; vier Tischläufer in den Farben der vier Höfe">{tafel()}</svg>'
KORB=f'<svg viewBox="40 10 920 900" role="img" aria-label="Holzkorb mit Striezel, Kernöl, Most, Käse, Speck und Apfel">{korb()}</svg>'

# ---------------- 1 Hauptplakat ----------------
st=css('''
  .logo-kurz{left:50%;top:17u;width:172u;height:55.6u;transform:translateX(-50%)}
  h1{top:80u;font-family:var(--f-display);font-weight:700;font-size:19.5u;line-height:1;letter-spacing:-.012em}
  h1 i{font-style:normal}
  .unter{top:104.5u;font-family:var(--f-hand);font-weight:600;font-size:13u;line-height:1;color:var(--holzbraun)}
  .bild{left:7u;top:121u;width:283u}
  .bild svg{width:100%}
  .info{left:0;right:0;top:314u;height:71u;background:var(--braun);color:var(--creme)}
  .datum{left:21u;top:9.5u;font-family:var(--f-display);font-weight:700;font-size:17.6u;line-height:1;color:#E6B455;letter-spacing:-.012em}
  .ort{left:21u;top:31.5u;font-weight:600;font-size:9.6u;line-height:1.1}
  .frei{left:21u;top:47u;display:flex;align-items:center;gap:6u}
  .frei .pille{background:var(--weizengold);color:var(--braun);font-size:9.4u;padding:2.4u 6u 3u}
  .frei span.hand{font-size:9.6u;font-weight:600;line-height:1;color:#E9DFCB}
  .qr{right:21u;top:7.5u;width:47u;height:47u}
  .qrtext{right:21u;top:57.5u;width:47u;text-align:center;white-space:nowrap;font-size:4.3u;font-weight:600;letter-spacing:.04em;color:#cbbfa9;line-height:1.15}
  .hoefe{height:35u;padding:0 24u}
  .hoefe img{height:27u}
''')
html=HEAD%('Z’sammkommen – Hauptplakat A3',st)+f'''<!-- Event-Hauptplakat A2/A3 hoch (angelegt 297 × 420 mm; A2 = 141 % vergrößert). Drucken: A3, Hochformat, Ränder „keine“, Hintergrundgrafiken an. -->
<main class="blatt">
  <div class="abs logo-kurz"><img src="../../assets/brand/logo.svg" alt="Z’sammkommen"></div>
  <h1 class="abs mitte nw">4 Höfe. 20 Schätze. 1 Tisch.</h1>
  <p class="abs mitte unter nw">Die Genuss-Messe zu Allerheiligen</p>

  <div class="abs bild">
{TAFEL}
  </div>

  <div class="abs info">
    <p class="abs datum nw">Sa, 23. Oktober 2027</p>
    <p class="abs ort nw">10–17 Uhr · Seifenfabrik Graz</p>
    <p class="abs frei"><span class="pille">Eintritt frei</span><span class="hand nw">Kosten, kaufen, z’sammkommen.</span></p>
    <div class="abs qr">{QR}</div>
    <p class="abs qrtext">QR zur Event-Seite</p>
  </div>
  {HOEFE}
</main>
</body>
</html>
'''
open(D+'hauptplakat.html','w').write(html)

# ---------------- 2 Angebotsplakat ----------------
st=css('''
  .blatt{background:var(--kernoelgruen);color:var(--creme)}
  .logo-kurz{left:50%;top:14u;width:92u;height:29.7u;transform:translateX(-50%)}
  .vor{top:53u;font-family:var(--f-hand);font-weight:600;font-size:14u;line-height:1;color:#E6B455}
  h1{top:68u;font-family:var(--f-display);font-weight:700;font-size:33u;line-height:.98;letter-spacing:-.015em}
  h1 span{display:block}
  .bild{left:50%;top:139u;width:178u;transform:translateX(-50%)}
  .bild svg{width:100%}
  .preis{left:193u;top:228u;width:84u;height:84u;border-radius:50%;background:var(--apfelrot);border:1.2u solid var(--creme);color:var(--papier);transform:rotate(-8deg);text-align:center;box-shadow:0 1.2u 0 rgba(0,0,0,.25)}
  .preis small{display:block;font-family:var(--f-hand);font-weight:600;font-size:11u;line-height:1;margin-top:13u}
  .preis b{display:block;font-family:var(--f-display);font-weight:700;font-size:27u;line-height:1;letter-spacing:-.02em;white-space:nowrap;margin-top:1u}
  .preis em{display:block;font-style:normal;font-weight:600;font-size:5u;letter-spacing:.08em;text-transform:uppercase;margin-top:3.5u}
  .drin{top:318u;font-family:var(--f-display);font-weight:600;font-size:11.6u;line-height:1}
  .drin i{font-style:normal;display:inline-block;width:2.6u;height:2.6u;border-radius:50%;margin:0 3.2u;vertical-align:middle;background:#E6B455}
  .unten{left:0;right:0;top:340u;bottom:0;background:var(--creme);color:var(--braun)}
  .nur{top:9u;font-family:var(--f-display);font-weight:700;font-size:25u;line-height:1;color:var(--apfelrot);letter-spacing:-.012em}
  .wo{top:38.5u;font-weight:600;font-size:7.6u;line-height:1}
  .hol{top:51u;left:22u;right:22u;display:flex;justify-content:center;gap:5u}
  .hol span{display:block;background:var(--papier);border:.5u solid var(--holzbraun);border-radius:3u;padding:2.2u 5u 2.6u;font-size:6.4u;line-height:1.15;white-space:nowrap}
  .hol b{font-family:var(--f-display);font-weight:700;color:var(--holzbraun)}
  .fuss{bottom:4.5u;font-size:3.9u;letter-spacing:.03em;color:var(--braun-weich)}
''')
html=HEAD%('Z’sammkommen – Angebotsplakat Jausenpaket A3',st)+f'''<!-- Angebotsplakat „Allerheiligen-Jausenpaket“ A3 hoch (297 × 420 mm). Drucken: A3, Hochformat, Ränder „keine“, Hintergrundgrafiken an. -->
<main class="blatt">
  <div class="abs logo-kurz"><img src="../../assets/brand/logo-negativ.svg" alt="Z’sammkommen"></div>
  <p class="abs mitte vor nw">Unser Messe-Angebot</p>
  <h1 class="abs mitte nw"><span>Allerheiligen-</span><span>Jausenpaket</span></h1>

  <div class="abs bild">
{KORB}
  </div>
  <div class="abs preis"><small>nur</small><b>€ 39,–</b><em>im Holzkorb</em></div>

  <p class="abs mitte drin nw">Striezel<i></i>Speck<i></i>Käse<i></i>Kernöl<i></i>Most</p>

  <div class="abs unten">
    <p class="abs mitte nur nw">Nur am 23. Oktober</p>
    <p class="abs mitte wo nw">Genuss-Messe Z’sammkommen · 10–17 Uhr · Seifenfabrik Graz</p>
    <p class="abs hol"><span><b>Vorbestellen</b> am Messetag bei der Kassa</span><span><b>Abholen</b> am 29. und 30. Oktober im Geschäft</span></p>
    <p class="abs mitte fuss nw">Solange der Vorrat reicht · Most ab 16 Jahren, auf Wunsch mit naturtrübem Apfelsaft</p>
  </div>
</main>
</body>
</html>
'''
open(D+'angebotsplakat.html','w').write(html)

# ---------------- 3 Programmplakat ----------------
def icon(inner,vb='-30 -30 60 60'): return f'<svg viewBox="{vb}" aria-hidden="true">{inner}</svg>'
W='#FBF7EE'
ic_fork=f'<g fill="none" stroke="{W}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M-9 -19V19M-15 -19V-9Q-15 -3 -9 -3Q-3 -3 -3 -9V-19"/><path d="M9 19V-19C17 -14 17 -1 9 3"/></g>'
ic_braid=''.join(f'<ellipse cx="{x}" cy="{y}" rx="9.5" ry="6" fill="{W}" stroke="#C8922E" stroke-width="2.2" transform="rotate({r} {x} {y})"/>' for x,y,r in [(-14,-4,40),(-3,-4,40),(8,-4,40),(-8,4,-40),(3,4,-40),(14,4,-40)])
ic_km=f'<g transform="translate(-9,2) scale(.62)">{ic_cheese(W,"#6B4428")}</g><g transform="translate(13,0) scale(.5)">{ic_apple(W)}</g>'
ic_star=f'<path d="M0 -21L6.2 -6.6L21 -6.5L9.5 3.4L13 19L0 10.5L-13 19L-9.5 3.4L-21 -6.5L-6.2 -6.6Z" fill="{W}"/>'
ic_house=f'<path d="M-19 0L0 -18L19 0M-13 -4V17H13V-4" fill="none" stroke="{W}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M-4 17V6H4V17" fill="none" stroke="{W}" stroke-width="3" stroke-linejoin="round"/>'
ic_door=f'<path d="M-13 19V-19H13V19M-19 19H19" fill="none" stroke="{W}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6.5" cy="1" r="2.6" fill="{W}"/>'
rows=[
 ('10:00','', 'var(--braun)', icon(ic_door), 'Einlass und Begrüßung', 'Der Händler begrüßt Sie und stellt die 4 Höfe vor.', 'Eingang', 'var(--braun-weich)'),
 ('10:30','bis 17:00','var(--braun-weich)', icon(ic_fork), 'Verkosten und kaufen', 'Durchgehend an allen vier Ständen und an der Tafel.', 'Alle Höfe', 'var(--braun-weich)'),
 ('11:00','', 'var(--weizengold)', icon(ic_braid), 'Schau-Flechten', 'Der Bäcker flicht live einen Striezel – flechten Sie mit!', 'Backhof Kornblum', '#8a5a12'),
 ('13:00','', 'var(--kernoelgruen)', icon(f'<g transform="scale(.82) translate(0,2)">{ic_drop(W)}</g>'), 'Kernöl-Verkostung', 'Echtes Kernöl erkennen – auf Vanilleeis, Brot und Salat.', 'Kernhof Sulmtal', 'var(--kernoelgruen)'),
 ('15:00','', 'linear-gradient(90deg,var(--holzbraun) 50%,var(--apfelrot) 50%)', icon(ic_km), 'Käse &amp; Most', 'Was zusammenpasst – zum Kosten und Nachmachen.', 'Almgrund + Obsthof Apfelleiten', 'var(--holzbraun)'),
 ('16:30','', 'var(--braun)', icon(ic_star), 'Verlosung', '3 Jausenpakete unter allen vollen Genuss-Pässen.', 'Aktionsfläche', 'var(--braun-weich)'),
 ('17:00','', 'var(--braun-weich)', icon(ic_house), 'Ende', 'Danke fürs Z’sammkommen!', '', 'var(--braun-weich)'),
]
st=css('''
  .blatt{background:var(--papier)}
  .logo-kurz{left:22u;top:18u;width:84u;height:27.1u}
  h1{right:22u;top:13u;text-align:right;font-family:var(--f-display);font-weight:700;font-size:30u;line-height:1;letter-spacing:-.015em}
  .tag{right:22u;top:47u;text-align:right;font-family:var(--f-hand);font-weight:600;font-size:11u;line-height:1;color:var(--holzbraun)}
  .strich{left:22u;right:22u;top:66u;height:.8u;background:var(--braun)}
  .zeit{left:0;right:0;top:78u}
  .zeit:before{content:"";position:absolute;left:93.3u;top:10u;bottom:14u;width:1.4u;background:var(--leinen)}
  .zeile{position:relative;height:33u}
  .zeile.kurz{height:26u}
  .uhr{position:absolute;left:22u;width:54u;top:2.6u;text-align:right;font-family:var(--f-display);font-weight:700;font-size:17u;line-height:1;letter-spacing:-.01em}
  .uhr small{display:block;font-family:var(--f-text);font-weight:600;font-size:5.6u;letter-spacing:.02em;color:var(--braun-weich);margin-top:1.2u}
  .punkt{position:absolute;left:83u;top:0;width:22u;height:22u;border-radius:50%;border:1.2u solid var(--papier);box-sizing:content-box!important;margin:-1.2u 0 0 -1.2u}
  .punkt svg{width:100%;height:100%}
  .was{position:absolute;left:115u;right:20u;top:.6u}
  .was h2{font-family:var(--f-display);font-weight:700;font-size:12.6u;line-height:1.05;letter-spacing:-.01em}
  .was p{font-size:6.2u;line-height:1.25;margin-top:1.6u!important}
  .was em{display:block;font-style:normal;font-weight:700;font-size:4.6u;letter-spacing:.12em;text-transform:uppercase;margin-top:1.6u}
  .immer{left:22u;right:22u;top:308u;height:43u;background:var(--creme);border-radius:4u;padding:6.5u 9u 0;display:flex;gap:9u}
  .immer h3{flex:0 0 62u;white-space:nowrap;font-family:var(--f-hand);font-weight:700;font-size:12.5u;line-height:.98;color:var(--holzbraun);padding-top:2u}
  .immer ul{list-style:none;flex:1;display:grid;grid-template-columns:1.12fr 1fr;column-gap:6u;row-gap:3.4u}
  .immer li{font-size:5u;line-height:1.2;white-space:nowrap}
  .immer li b{display:block;font-family:var(--f-display);font-weight:700;font-size:6.6u}
  .pass{left:0;right:0;top:360u;bottom:0;background:var(--braun);color:var(--creme)}
  .stempel{left:22u;top:11.5u;display:flex;gap:4u}
  .stempel span{display:block;width:25u;height:25u;border-radius:50%;border:.9u dashed #cbbfa9;padding:2.2u}
  .stempel span i{display:block;width:100%;height:100%;border-radius:50%}
  .stempel svg{width:100%;height:100%}
  .stempeltext{left:22u;width:112u;top:39.5u;text-align:center;font-size:4.2u;letter-spacing:.1em;text-transform:uppercase;color:#cbbfa9}
  .passname{left:142u;top:9.5u;font-family:var(--f-display);font-weight:700;font-size:16.5u;line-height:1;color:#E6B455;letter-spacing:-.01em}
  .passtext{left:142u;right:18u;top:29.5u;font-weight:600;font-size:5.7u;line-height:1.28}
  .passhand{left:142u;top:46.5u;font-family:var(--f-hand);font-weight:600;font-size:9u;line-height:1;color:#E9DFCB}
''')
zeilen=''
for i,(t,t2,bg,ic,h,p,tag,tc) in enumerate(rows):
    zeilen+=f'''    <div class="zeile{' kurz' if i==6 else ''}"><p class="uhr">{t}{f'<small>{t2}</small>' if t2 else ''}</p><span class="punkt" style="background:{bg}">{ic}</span><div class="was"><h2>{h}</h2><p>{p}</p>{f'<em style="color:{tc}">{tag}</em>' if tag else ''}</div></div>\n'''
stamps=''.join(f'<span><i style="background:{c}">{icon(i_)}</i></span>' for c,i_ in [('var(--weizengold)',f'<g transform="scale(.7)">{ic_ear(W)}</g>'),('#4E6B45',f'<g transform="scale(.7) translate(0,2)">{ic_drop(W)}</g>'),('var(--apfelrot)',f'<g transform="scale(.7)">{ic_apple(W)}</g>'),('#8A5A2E',f'<g transform="scale(.7)">{ic_cheese(W,"#8A5A2E")}</g>')])
html=HEAD%('Z’sammkommen – Programmplakat A3',st)+f'''<!-- Programmplakat A3 hoch für den Eingang (297 × 420 mm). Drucken: A3, Hochformat, Ränder „keine“, Hintergrundgrafiken an. -->
<main class="blatt">
  <div class="abs logo-kurz"><img src="../../assets/brand/logo.svg" alt="Z’sammkommen"></div>
  <h1 class="abs nw">Programm</h1>
  <p class="abs tag nw">Samstag, 23. Oktober 2027 · Seifenfabrik Graz</p>
  <div class="abs strich"></div>

  <div class="abs zeit">
{zeilen}  </div>

  <div class="abs immer">
    <h3>Den ganzen Tag<br>für Sie da</h3>
    <ul>
      <li><b>Willkommens-Kostprobe</b>Striezel mit Butter am Eingang</li>
      <li><b>Jausenecke</b>Jausenbrettl, Suppe, Maroni, Most</li>
      <li><b>Kinderecke</b>Mini-Striezel flechten</li>
      <li><b>Fotopunkt</b>an der Tafel · #zsammkommen</li>
    </ul>
  </div>

  <div class="abs pass">
    <p class="abs stempel">{stamps}</p>
    <p class="abs stempeltext nw">4 Höfe · 4 Stempel</p>
    <p class="abs passname nw">Ihr Genuss-Pass</p>
    <p class="abs passtext">An jedem Stand kosten und Stempel holen.<br>Ein voller Pass ist Ihr Los für die Verlosung um 16:30 Uhr.</p>
    <p class="abs passhand nw">Den Pass gibt’s gleich hier am Eingang.</p>
  </div>
</main>
</body>
</html>
'''
open(D+'programmplakat.html','w').write(html)
# eigenstaendige Illustration
open(D+'tafel-illustration.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 100 1000 660" role="img" aria-label="Gedeckte Tafel mit den Produkten der vier Höfe">\n<title>Z’sammkommen – Die gedeckte Tafel (Schlüsselbild)</title>\n'+tafel()+'\n</svg>\n')
