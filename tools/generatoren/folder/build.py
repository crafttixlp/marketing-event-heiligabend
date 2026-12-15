import re, sys
sys.path.insert(0,'/tmp/folder')
from illus import *
OUT='/home/claude/marketing-event-heiligabend/site/werbung/folder/'
URL='https://zsammkommen.example'

def U(css):  # 12u -> calc(12*var(--u))
    return re.sub(r'(?<![\w#.])(-?\d*\.?\d+)u\b', r'calc(\1*var(--u))', css)

HOEFE=[
 dict(slug='backhof-kornblum', name='Backhof Kornblum', kurz='Backhof', farbe='#C8922E', var='weizengold', hell=True,
      prod=['Allerheiligenstriezel klassisch','Nuss-Striezel','Mini-Striezel, 4 Stück','Allerseelenwecken','Kürbiskernbrot (Bio)']),
 dict(slug='kernhof-sulmtal', name='Kernhof Sulmtal', kurz='Kernhof', farbe='#2F4A2B', var='kernoelgruen', hell=False,
      prod=['Steirisches Kürbiskernöl 0,5 l','Kürbiskerne geröstet &amp; gesalzen','Kürbiskern-Pesto','Kürbiskern-Krokant','Kürbis-Chutney']),
 dict(slug='obsthof-apfelleiten', name='Obsthof Apfelleiten', kurz='Obsthof', farbe='#A8322B', var='apfelrot', hell=False,
      prod=['Schilcher-Sturm','Steirischer Apfelmost','Naturtrüber Apfelsaft','Apfelchips','Apfel-Balsamessig']),
 dict(slug='almgrund', name='Almgrund Hofkäserei &amp; Selcherei', kurz='Almgrund', farbe='#6B4428', var='holzbraun', hell=False,
      prod=['Bergkäse','Steirerkas','Hausgeselchter Bauernspeck','Hirschsalami','Wildpastete']),
]

qr, qrn = qr_svg(URL)

# ---------------------------------------------------------------- Bausteine
def pass_vorne(extra=''):
    felder=''.join(f'''<li style="--hf:{h['farbe']}"><div class="stempel"><img src="../../firmen/{h['slug']}/signet.svg" alt=""><b>{i+1}</b></div><span>{h['kurz']}</span></li>''' for i,h in enumerate(HOEFE))
    return f'''<section class="panel p-pass {extra}">
  <header class="pass-kopf">
    <img class="pass-signet" src="../../assets/brand/signet.svg" alt="">
    <p class="pass-vor">Z’sammkommen · 23. Oktober 2027</p>
    <h2>Genuss-Pass</h2>
    <p class="pass-claim">Kosten. Stempeln. Gewinnen.</p>
  </header>
  <ol class="stempelfelder">{felder}</ol>
  <div class="pass-regel">
    <p><b>Sammeln:</b> bei jedem Hof kosten – 4 Stempel holen.</p>
    <p><b>Abgeben:</b> vollen Pass bei der Kassa einwerfen.</p>
    <p><b>Gewinnen:</b> 1 von 3 Jausenpaketen · Verlosung 16:30 Uhr.</p>
  </div>
  <div class="pass-form">
    <p class="zeile"><span>Name</span><i></i></p>
    <p class="zeile"><span>E-Mail</span><i></i></p>
    <p class="haken"><i></i><span>Ja, ich möchte den Newsletter.</span></p>
    <p class="dsgvo">Datenschutz: Wir verwenden Ihre Daten nur für die Verlosung und, wenn angekreuzt, für den Newsletter. Keine Weitergabe an Dritte. Widerruf jederzeit möglich.</p>
  </div>
</section>'''

PROGRAMM=[
 ('10:00','Einlass und Begrüßung','Der Händler stellt die 4 Höfe vor.',''),
 ('10:30–17:00','Verkostung und Verkauf','Durchgehend an allen Ständen.',''),
 ('11:00','Schau-Flechten','Der Bäcker flicht live einen Striezel – flechten Sie mit.','#8a5a12'),
 ('13:00','Kernöl-Verkostung','Woran man echtes Kernöl erkennt.','#2F4A2B'),
 ('15:00','Käse &amp; Most','Was zusammenpasst.','#A8322B'),
 ('16:30','Verlosung','3 Jausenpakete unter allen vollen Genuss-Pässen.',''),
 ('17:00','Ende',' ',''),
]

def p_titel():
    return f'''<section class="panel p-titel">
  <div class="t-logo"><img src="../../assets/brand/logo.svg" alt="Z’sammkommen"></div>
  <p class="t-slogan">4 Höfe. 20 Schätze. 1 Tisch.</p>
  <div class="t-bild">{tafel_svg()}</div>
  <div class="t-fuss">
    <p class="t-datum">Samstag, 23. Oktober 2027</p>
    <p class="t-ort"><span>10–17 Uhr</span><span>Seifenfabrik Graz</span></p>
  </div>
</section>'''

def p_rueck():
    return f'''<section class="panel p-rueck">
  <p class="kicker">Messe-Angebot · nur am 23. Oktober</p>
  <h2>Allerheiligen-<br>Jausenpaket</h2>
  <div class="korb">{korb_svg()}<div class="preis"><small>nur</small><b>€&nbsp;39,–</b></div></div>
  <p class="inhalt">Striezel, Speck, Käse, Kernöl und Most<br>im Holzkorb.</p>
  <div class="vorbestellen">
    <h3>Vorbestellen und abholen</h3>
    <p>Am Messetag bei der Kassa vorbestellen und den Vorbestell-Rabatt sichern. Abholung am <b>29. und 30. Oktober</b> im Geschäft.</p>
  </div>
  <div class="anfahrt">
    <div>
      <h3>Anfahrt</h3>
      <p><b>Seifenfabrik Graz</b><br>Angergasse 43, 8010 Graz<br>Parkplätze am Gelände,<br>mit dem Rad über den Murradweg.</p>
    </div>
    <figure class="qr">{qr}<figcaption>Programm und Vorbestellung<br><b>zsammkommen.example</b></figcaption></figure>
  </div>
  <p class="veranstalter"><b>Veranstalter:</b> Ihr Lebensmittel-Einzelhändler mit Backhof Kornblum, Kernhof Sulmtal, Obsthof Apfelleiten und Almgrund. Eintritt frei. Sturm und Most ab 16 Jahren.<br>Schulprojekt (LBS, VFW) von Tobias Konrad und Gabriel Kainbacher – alle Firmen sind frei erfunden.</p>
</section>'''

def p_einladung():
    prog=''.join(f'<li><time{f" style=\"color:{c}\"" if c else ""}>{t}</time><div><b>{a}</b><span>{b}</span></div></li>' for t,a,b,c in PROGRAMM)
    return f'''<section class="panel p-einladung">
  <p class="hand">Herzlich eingeladen</p>
  <h2>Ein Tisch für die<br>ganze Familie.</h2>
  <p class="text">Allerheiligen ist die Zeit, in der die Familie zusammenkommt. Wir bringen das Beste aus der Steiermark auf einen Tisch: 20 Schätze von 4 Höfen – zum Kosten, Kennenlernen und Mitnehmen. Kommen Sie vorbei, der Eintritt ist frei.</p>
  <h3><span>Programm</span></h3>
  <ol class="programm">{prog}</ol>
  <p class="kostprobe">Zur Begrüßung: Striezel mit Butter.</p>
</section>'''

def hof(i):
    h=HOEFE[i]
    return f'''<article class="hof{' hell' if h['hell'] else ''}" style="--hf:{h['farbe']}">
    <div class="hof-kopf"><img src="../../firmen/{h['slug']}/logo-negativ.svg" alt="{h['name']}"><p class="stand"><span>Stand</span><b>{i+1}</b></p></div>
    <ul>{''.join(f'<li>{p}</li>' for p in h['prod'])}</ul>
  </article>'''

def p_hoefe(a,b,leiste,cls):
    return f'''<section class="panel p-hoefe {cls}">
  {hof(a)}
  {hof(b)}
  <div class="leiste">{leiste}</div>
</section>'''

L1=f'<p>{ICONS["jause"]}<span><b>Jausenecke</b>Brettl, Suppe, Maroni</span></p><p>{ICONS["kinder"]}<span><b>Kinderecke</b>Mini-Striezel flechten</span></p>'
L2=f'<p class="breit">{ICONS["foto"]}<span><b>Fotopunkt bei der Tafel</b><em>#zsammkommen</em></span></p>'

def raumplan():
    return f'''<div class="plan">
    <svg viewBox="0 0 166 124" aria-hidden="true">
      <rect x="1" y="1" width="164" height="122" rx="5" fill="{PAPIER}" stroke="{BRAUN}" stroke-width="1.6"/>
      <rect x="66" y="119" width="34" height="6" fill="{CREME}"/>
      <path d="M40 96 C18 84 18 40 40 28 M126 28 C148 40 148 84 126 96" fill="none" stroke="{BRAUN}" stroke-width="1" stroke-dasharray="2.5 3" opacity=".55"/>
      <rect x="47" y="54" width="72" height="16" rx="3" fill="{HOLZ}"/><rect x="47" y="59.500" width="72" height="5" fill="{LEINEN}"/>
      <rect x="62" y="7" width="42" height="13" rx="2.5" fill="{LEINEN}" stroke="{BRAUN}" stroke-width=".8"/>
      <rect x="14" y="78" width="34" height="20" rx="3" fill="{GOLD}"/>
      <rect x="14" y="26" width="34" height="20" rx="3" fill="{GRUEN}"/>
      <rect x="118" y="26" width="34" height="20" rx="3" fill="{ROT}"/>
      <rect x="118" y="78" width="34" height="20" rx="3" fill="{HOLZ}"/>
      <path d="M83 122 V106 M78.500 110.500 L83 105.500 L87.500 110.500" fill="none" stroke="{BRAUN}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
    <b class="n n1">1</b><b class="n n2">2</b><b class="n n3">3</b><b class="n n4">4</b>
    <span class="l l-tisch">Der Tisch</span><span class="l l-buehne">Aktionsfläche</span>
    <span class="l l-ein">Eingang</span><span class="l l-kassa">Kassa</span><span class="l l-kinder">Kinder</span><span class="l l-jause">Jause</span>
  </div>'''

def pass_hinten():
    leg=''.join(f'<li style="--hf:{h["farbe"]}"><b>{i+1}</b>{h["kurz"] if i<3 else "Almgrund"}</li>' for i,h in enumerate(HOEFE))
    zeiten=[('11:00','Schau-Flechten','Stand 1'),('13:00','Kernöl-Verkostung','Stand 2'),('15:00','Käse &amp; Most','Stand 3 + 4'),('16:30','Verlosung','Aktionsfläche')]
    z=''.join(f'<li><time>{t}</time><b>{a}</b><span>{o}</span></li>' for t,a,o in zeiten)
    return f'''<section class="panel p-pass-r">
  <p class="hand">Ihr Rundgang</p>
  <h2>4 Stände,<br>1 Tisch in der Mitte.</h2>
  {raumplan()}
  <ol class="legende">{leg}</ol>
  <h3><span>Nicht verpassen</span></h3>
  <ol class="zeiten">{z}</ol>
  <div class="r-fuss"><img src="../../assets/brand/logo-negativ.svg" alt="Z’sammkommen – 4 Höfe. 20 Schätze. 1 Tisch."><p>Sa 23.10.2027<br>10–17 Uhr<br>Seifenfabrik Graz</p></div>
</section>'''

# ---------------------------------------------------------------- CSS
CSS = U(r'''/* Z'sammkommen – Folder (DIN lang, Wickelfalz) und Genuss-Pass.
   Alle Maße in Millimetern über --u (Bildschirm: skaliert, Druck: 1 mm). */
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:#d9d2c4;font-family:var(--f-text);color:var(--braun);--u:min(1mm,calc((100vw - 32px)/297))}
.hinweis{max-width:980px;margin:18px auto 0;padding:12px 18px;background:var(--papier);border-left:5px solid var(--weizengold);border-radius:4px;font-size:15px;line-height:1.45;box-shadow:0 1px 6px rgba(46,33,24,.15)}
.hinweis b{font-family:var(--f-display)}
.blattname{max-width:980px;margin:22px auto 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--braun-weich);text-align:center}
.bogen{position:relative;display:flex;width:297u;height:210u;margin:0 auto 26px;background:var(--creme);overflow:hidden;box-shadow:0 6px 30px rgba(46,33,24,.35)}
.panel{position:relative;flex:none;width:100u;height:210u;overflow:hidden;font-size:3.25u;line-height:1.38}
.panel p,.panel h2,.panel h3,.panel ol,.panel ul,.panel figure{margin:0;padding:0;list-style:none}
.panel img,.panel svg{display:block}
.schmal{width:97u}
/* Falzmarken */
.falz{position:absolute;top:0;bottom:0;width:0;pointer-events:none}
.falz::before,.falz::after{content:"";position:absolute;left:0;height:4u;border-left:.25u dashed #9a8870}
.falz::before{top:0}.falz::after{bottom:0}
.perfo{position:absolute;top:0;bottom:0;width:0;border-left:.3u dotted rgba(46,33,24,.75);pointer-events:none}
.perfo::before{content:"";position:absolute;left:-.3u;top:0;height:43u;border-left:.3u dotted rgba(246,239,226,.8)}
.perfo svg{position:absolute;left:-2.5u;top:47u;width:5u;height:5u;transform:rotate(90deg);background:var(--creme);border-radius:50%}

/* ---------- Titelseite */
.p-titel{background:var(--creme)}
.t-logo{position:absolute;left:14u;top:15u;width:72u;height:23.2u;overflow:hidden}
.t-logo img{width:100%}
.t-slogan{position:absolute;left:0;right:0;top:44u;text-align:center;font-family:var(--f-display);font-style:italic;font-weight:500;font-size:5.5u;line-height:1;white-space:nowrap;letter-spacing:-.005em}
.t-bild{position:absolute;left:10u;top:63u;width:80u;height:98u}
.t-bild svg{width:100%;height:100%}
.t-fuss{position:absolute;left:0;right:0;top:161u;bottom:0;background:var(--braun);color:var(--creme);text-align:center;padding-top:11.5u}
.t-datum{font-family:var(--f-display);font-weight:700;font-size:6.4u;line-height:1;color:#E6B455;white-space:nowrap;letter-spacing:-.01em}
.t-ort{margin-top:5u !important;font-weight:600;font-size:4.6u;line-height:1;display:flex;justify-content:center;gap:3.2u;white-space:nowrap}
.t-ort span+span{border-left:.3u solid rgba(246,239,226,.45);padding-left:3.2u}

/* ---------- Rückseite */
.p-rueck{background:var(--papier);padding:13u 10u 0}
.kicker{font-weight:700;font-size:2.55u;letter-spacing:.15em;text-transform:uppercase;color:var(--apfelrot)}
.p-rueck h2{font-family:var(--f-display);font-weight:700;font-size:8.6u;line-height:1.02;letter-spacing:-.012em;margin-top:2.6u}
.korb{position:relative;width:60u;margin:5u 0 0 5u}
.korb svg{width:100%}
.preis{position:absolute;right:-17u;top:1u;width:26u;height:26u;border-radius:50%;background:var(--apfelrot);color:var(--papier);display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(8deg)}
.preis small{font-family:var(--f-hand);font-size:4.4u;line-height:.8}
.preis b{font-family:var(--f-display);font-weight:700;font-size:7u;line-height:1.05;white-space:nowrap}
.inhalt{margin-top:3.5u !important;font-family:var(--f-display);font-style:italic;font-size:3.9u;line-height:1.25}
.p-rueck h3{font-family:var(--f-display);font-weight:700;font-size:4.2u;line-height:1.1;margin-bottom:1.2u}
.vorbestellen{margin-top:6u;padding:4u 4.5u 4.4u;background:var(--creme);border-left:1u solid var(--weizengold);font-size:3.15u}
.anfahrt{margin-top:7u;display:flex;justify-content:space-between;gap:3u;font-size:3.05u}
.qr{flex:none;width:30u;text-align:center}
.qr svg{width:27u;height:27u;margin:0 auto;border:.3u solid var(--leinen)}
.qr figcaption{font-size:2.35u;line-height:1.3;margin-top:1.2u;color:var(--braun-weich)}
.qr figcaption b{color:var(--braun);font-size:2.6u}
.veranstalter{position:absolute;left:10u;right:10u;bottom:8u;padding-top:2.6u !important;border-top:.25u solid rgba(46,33,24,.3);font-size:2.2u;line-height:1.4;color:var(--braun-weich)}
.veranstalter b{color:var(--braun)}

/* ---------- Genuss-Pass (Klappe und Einzelkarte) */
.p-pass{background:var(--creme)}
.pass-kopf{position:relative;height:43u;background:var(--braun);color:var(--creme);padding:9u 9u 0}
.pass-signet{position:absolute;right:9u;top:6.5u;width:9.5u}
.pass-vor{font-size:2.3u;font-weight:600;letter-spacing:.13em;text-transform:uppercase;color:#cbbfa9}
.pass-kopf h2{font-family:var(--f-display);font-weight:800;font-size:11u;line-height:1;letter-spacing:-.015em;margin-top:4u}
.pass-claim{font-family:var(--f-hand);font-weight:600;font-size:6.4u;line-height:1;color:#E6B455;margin-top:1.6u !important}
.stempelfelder{display:grid;grid-template-columns:1fr 1fr;gap:4.5u 5u;padding:8u 12u 0 !important}
.stempelfelder li{text-align:center}
.stempel{position:relative;width:31u;height:31u;margin:0 auto;border-radius:50%;border:.55u dashed var(--hf);background:var(--papier);display:flex;align-items:center;justify-content:center}
.stempel img{width:17u;height:17u;object-fit:contain;opacity:.2}
.stempel b{position:absolute;left:-.5u;top:-.5u;width:7.4u;height:7.4u;border-radius:50%;background:var(--hf);color:var(--papier);font-family:var(--f-display);font-weight:700;font-size:4.3u;line-height:7.2u}
.stempelfelder span{display:block;margin-top:1.5u;font-family:var(--f-display);font-weight:700;font-size:3.5u;line-height:1;color:var(--hf)}
.stempelfelder li:first-child span{color:#8a5a12}
.pass-regel{margin:7u 9u 0;font-size:3u;line-height:1.36}
.pass-regel p+p{margin-top:.8u}
.pass-regel b{font-family:var(--f-display);font-weight:700}
.pass-form{position:absolute;left:9u;right:9u;bottom:8u}
.zeile{display:flex;align-items:flex-end;gap:2u;height:8.6u}
.zeile span{font-size:2.5u;font-weight:600;letter-spacing:.1em;text-transform:uppercase;width:13u;flex:none;line-height:1;padding-bottom:.6u}
.zeile i{flex:1;border-bottom:.3u solid var(--braun)}
.haken{display:flex;align-items:center;gap:2.4u;margin-top:4.2u !important;font-weight:600;font-size:3.2u}
.haken i{flex:none;width:4.6u;height:4.6u;border:.35u solid var(--braun);border-radius:.6u;background:var(--papier)}
.dsgvo{margin-top:2.8u !important;font-size:2.15u;line-height:1.36;color:var(--braun-weich)}

/* ---------- Innen links: Einladung + Programm */
.p-einladung{background:var(--creme);padding:14u 11u 0}
.hand{font-family:var(--f-hand);font-weight:600;font-size:7.2u;line-height:1;color:#8a5a12}
.p-einladung h2,.p-pass-r h2{font-family:var(--f-display);font-weight:700;font-size:8.2u;line-height:1.04;letter-spacing:-.012em;margin-top:2u}
.text{margin-top:5u !important;font-size:3.4u;line-height:1.42}
.panel h3:has(span){display:flex;align-items:center;gap:3u;font-size:2.6u;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.panel h3:has(span)::after{content:"";flex:1;border-top:.25u solid rgba(46,33,24,.35)}
.p-einladung h3{margin-top:9u}
.programm{margin-top:3.6u !important}
.programm li{display:flex;gap:3u;padding:1.75u 0;border-bottom:.2u solid rgba(46,33,24,.14);align-items:baseline}
.programm li:last-child{border-bottom:0}
.programm time{flex:none;width:17u;font-family:var(--f-display);font-weight:700;font-size:3.7u;line-height:1.1;white-space:nowrap}
.programm li:nth-child(2) time{font-size:2.95u;letter-spacing:-.02em}
.programm b{display:block;font-weight:700;font-size:3.4u;line-height:1.15}
.programm span{display:block;font-size:2.85u;line-height:1.25;color:var(--braun-weich)}
.kostprobe{position:absolute;left:11u;right:11u;bottom:10u;font-family:var(--f-hand);font-weight:600;font-size:5.6u;line-height:1;color:#8a5a12;transform:rotate(-2deg)}

/* ---------- Innen Mitte/rechts: die 4 Höfe */
.p-hoefe{display:flex;flex-direction:column;background:var(--braun)}
.hof{flex:1;background:var(--hf);color:var(--papier);padding:8.5u 10u 0}
.hof.hell{color:var(--braun)}
.hof-kopf{display:flex;justify-content:space-between;align-items:flex-start;height:35u}
.hof.hell .hof-kopf img{filter:brightness(0);opacity:.84}
.hof-kopf img{height:32u;width:auto;max-width:50u;object-fit:contain;object-position:left top}
.stand{text-align:center;border:.35u solid currentColor;border-radius:50%;width:19u;height:19u;display:flex;flex-direction:column;align-items:center;justify-content:center}
.stand span{font-size:2.1u;font-weight:700;letter-spacing:.14em;text-transform:uppercase;line-height:1}
.stand b{font-family:var(--f-display);font-weight:700;font-size:9u;line-height:.95}
.hof ul{margin-top:3.5u !important}
.hof li{font-weight:600;font-size:3.45u;line-height:1;padding:2.25u 0 2.35u;border-top:.2u solid rgba(251,247,238,.32)}
.hof.hell li{border-top-color:rgba(46,33,24,.3)}
.leiste{flex:none;height:22u;background:var(--braun);color:var(--creme);display:flex;align-items:center;padding:0 10u;gap:5u}
.leiste p{flex:1;display:flex;align-items:center;gap:2.2u;font-size:2.45u;line-height:1.25;color:#cbbfa9;white-space:nowrap}
.leiste svg{flex:none;width:7.5u;height:7.5u}
.leiste b{display:block;font-family:var(--f-display);font-weight:700;font-size:3.5u;color:var(--creme)}
.leiste em{display:block;font-style:normal;font-family:var(--f-hand);font-weight:600;font-size:5.6u;line-height:.9;color:#E6B455}
.leiste .breit svg{width:9u;height:9u}
.leiste .breit{gap:3.4u}
.leiste .breit b{font-size:3.7u}

/* ---------- Genuss-Pass Rückseite (Einzelkarte) */
.karte{width:99u}
.p-pass-r{background:var(--creme);padding:12u 9u 0}
.plan{position:relative;width:81u;height:60.5u;margin-top:6u}
.plan svg{width:100%;height:100%}
.plan .n{position:absolute;width:7u;height:7u;margin:-3.5u 0 0 -3.5u;border-radius:50%;background:var(--papier);color:var(--braun);font-family:var(--f-display);font-weight:700;font-size:4.2u;line-height:6.9u;text-align:center}
.n1{left:15.1u;top:42.9u}.n2{left:15.1u;top:17.6u}.n3{left:65.9u;top:17.6u}.n4{left:65.9u;top:42.9u}
.plan .l{position:absolute;transform:translate(-50%,-50%);font-size:2.05u;font-weight:700;letter-spacing:.08em;text-transform:uppercase;white-space:nowrap;line-height:1}
.l-tisch{left:40.5u;top:30.3u;font-size:1.75u !important}.l-buehne{left:40.5u;top:6.6u}
.l-ein{left:29.5u;top:55u}.l-kassa{left:55u;top:55u}.l-kinder{left:8.5u;top:30.3u}.l-jause{left:73.5u;top:30.3u}
.legende{display:grid;grid-template-columns:1fr 1fr;gap:1.6u 3u;margin-top:4u !important;font-weight:600;font-size:3.1u}
.legende li{display:flex;align-items:center;gap:1.8u}
.legende b{flex:none;width:5.4u;height:5.4u;border-radius:50%;background:var(--hf);color:var(--papier);font-family:var(--f-display);font-size:3.2u;line-height:5.3u;text-align:center}
.p-pass-r h3{margin-top:7u}
.zeiten{margin-top:2.4u !important}
.zeiten li{display:flex;align-items:baseline;gap:2.5u;padding:1.5u 0;border-bottom:.2u solid rgba(46,33,24,.14);font-size:3.2u;line-height:1.1}
.zeiten li:last-child{border:0}
.zeiten time{flex:none;width:11.5u;font-family:var(--f-display);font-weight:700;font-size:3.6u}
.zeiten b{flex:1;font-weight:700}
.zeiten span{font-size:2.6u;color:var(--braun-weich)}
.r-fuss{position:absolute;left:0;right:0;bottom:0;height:30u;background:var(--braun);color:var(--creme);display:flex;align-items:center;gap:4u;padding:0 9u}
.r-fuss img{width:38u;flex:none}
.r-fuss p{white-space:nowrap;font-size:2.75u;line-height:1.4;font-weight:600;border-left:.3u solid #E6B455;padding-left:3.4u}
.schnitt{position:absolute;top:0;bottom:0;width:0;pointer-events:none}
.schnitt::before,.schnitt::after{content:"";position:absolute;left:-.1u;height:3.5u;border-left:.2u solid #000;box-shadow:.2u 0 0 #fff}
.schnitt::before{top:0}.schnitt::after{bottom:0}

@page{size:A4 landscape;margin:0}
@media print{
  html,body{width:297mm;background:none}
  body{--u:1mm}
  .hinweis,.blattname{display:none !important}
  .bogen{margin:0;box-shadow:none;break-inside:avoid;page-break-inside:avoid;break-after:page;page-break-after:always;-webkit-print-color-adjust:exact;print-color-adjust:exact}
  .bogen:last-of-type{break-after:auto;page-break-after:auto}
}
''')

KOPF='''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="../../assets/fonts.css">
<link rel="stylesheet" href="../../assets/brand.css">
<link rel="stylesheet" href="folder.css">
{extra}</head>
<body>
'''
SCHERE=schere_svg()

folder = KOPF.format(title='Z’sammkommen – Einladungs-Folder mit Genuss-Pass (DIN lang, Wickelfalz)', extra='') + f'''<!-- Einladungs-Folder DIN lang, Wickelfalz, 6 Seiten. Druckbogen A4 quer (297 × 210 mm), 2 Druckseiten.
     Außen: Genuss-Pass-Klappe 97 mm | Rückseite 100 mm | Titelseite 100 mm.
     Innen: Einladung 100 mm | Höfe 1–2 100 mm | Höfe 3–4 97 mm (= Rückseite der Klappe).
     Drucken: A4 Querformat, Ränder „keine“, Hintergrundgrafiken an, beidseitig, an der kurzen Kante wenden. -->
<p class="hinweis"><b>Druckhinweis:</b> Beidseitig drucken, an der kurzen Kante wenden, zweimal falzen. Im Druckdialog: A4 Querformat, Ränder „keine“, Hintergrundgrafiken ein. Zuerst die linke Klappe (Genuss-Pass) nach innen falzen, dann die Titelseite darüber. Der Genuss-Pass wird an der gepunkteten Linie abgetrennt.</p>

<p class="blattname">Druckseite 1 · außen: Genuss-Pass (Klappe) – Rückseite – Titelseite</p>
<main class="bogen aussen">
{pass_vorne('schmal')}
{p_rueck()}
{p_titel()}
  <i class="perfo" style="left:calc(97*var(--u))">{SCHERE}</i>
  <i class="falz" style="left:calc(97*var(--u))"></i><i class="falz" style="left:calc(197*var(--u))"></i>
</main>

<p class="blattname">Druckseite 2 · innen: Einladung und Programm – die 4 Höfe</p>
<main class="bogen innen">
{p_einladung()}
{p_hoefe(0,1,L1,'')}
{p_hoefe(2,3,L2,'schmal')}
  <i class="falz" style="left:calc(100*var(--u))"></i><i class="falz" style="left:calc(200*var(--u))"></i>
</main>
</body>
</html>
'''
open(OUT+'folder.css','w').write(CSS)
open(OUT+'folder.html','w').write(folder)

schnitt='<i class="schnitt" style="left:calc(99*var(--u))"></i><i class="schnitt" style="left:calc(198*var(--u))"></i>'
gp = KOPF.format(title='Z’sammkommen – Genuss-Pass (Karte 99 × 210 mm, 3 Stück pro A4)', extra='') + f'''<!-- Genuss-Pass als Einzelkarte 99 × 210 mm, 3 Stück pro A4 quer. Seite 1 = Vorderseiten, Seite 2 = Rückseiten.
     Drucken: A4 Querformat, Ränder „keine“, Hintergrundgrafiken an, beidseitig (kurze Kante). An den Schnittmarken schneiden. -->
<p class="hinweis"><b>Druckhinweis:</b> 3 Genuss-Pässe pro A4-Blatt. Beidseitig drucken, an der kurzen Kante wenden (A4 Querformat, Ränder „keine“, Hintergrundgrafiken ein). An den Schnittmarken oben und unten in drei Karten zu 99 × 210 mm schneiden.</p>

<p class="blattname">Druckseite 1 · Vorderseite (3 ×)</p>
<main class="bogen">
{(pass_vorne('karte')+chr(10))*3}  {schnitt}
</main>

<p class="blattname">Druckseite 2 · Rückseite (3 ×)</p>
<main class="bogen">
{(pass_hinten().replace('p-pass-r','p-pass-r karte')+chr(10))*3}  {schnitt}
</main>
</body>
</html>
'''
open(OUT+'genuss-pass.html','w').write(gp)

# ---------------------------------------------------------------- Vorschau (Mockup)
VCSS = U('''<style>
  html,body{height:100%}
  body{--u:calc(min(100vw, 100vh*1.6)/470);background:#E9DFCB;display:flex;align-items:center;justify-content:center;overflow:hidden}
  .buehne{position:relative;width:470u;height:293.75u;overflow:hidden;background:radial-gradient(ellipse 75% 60% at 50% 38%,#FBF7EE 0%,#F1E8D6 45%,#E0D3BA 100%)}
  .buehne::before{content:"";position:absolute;left:0;right:0;bottom:0;height:74u;background:linear-gradient(#d3c3a5,#c9b795)}
  .buehne::after{content:"";position:absolute;left:0;right:0;bottom:74u;height:10u;background:linear-gradient(rgba(46,33,24,0),rgba(46,33,24,.13))}
  .szene{position:absolute;inset:0;z-index:2;perspective:900u;perspective-origin:50% 42%}
  .obj{position:absolute;transform-style:preserve-3d}
  .obj .panel{position:absolute;top:0;backface-visibility:hidden}
  .obj .panel::after{content:"";position:absolute;inset:0;pointer-events:none}
  /* offener Folder: Innenseite, Zickzack */
  .offen{left:52u;top:36u;width:297u;height:210u;transform:rotateX(2deg) rotateY(9deg)}
  .offen .mitte{left:100u}
  .offen .links{left:0;transform-origin:100% 50%;transform:rotateY(24deg)}
  .offen .rechts{left:200u;transform-origin:0 50%;transform:rotateY(-27deg)}
  .offen .links::after{background:linear-gradient(90deg,rgba(46,33,24,.02),rgba(46,33,24,.16))}
  .offen .mitte::after{background:linear-gradient(90deg,rgba(46,33,24,.12),rgba(46,33,24,0) 22%,rgba(46,33,24,0) 80%,rgba(46,33,24,.1))}
  .offen .rechts::after{background:linear-gradient(90deg,rgba(255,255,255,.1),rgba(255,255,255,0) 60%)}
  .schatten{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(46,33,24,.42),rgba(46,33,24,0));filter:blur(.6u)}
  /* geschlossener Folder: Titel vorne */
  .zu{left:318u;top:66u;width:100u;height:210u;transform:rotateY(-19deg) rotateX(1deg)}
  .zu .p-titel{left:0;box-shadow:0 0 0 .15u rgba(46,33,24,.12),-4u 3u 12u rgba(46,33,24,.28)}
  .zu .p-titel::after{background:linear-gradient(90deg,rgba(46,33,24,.13),rgba(46,33,24,0) 14%,rgba(255,255,255,.07) 100%)}
  .zu .kante{position:absolute;left:100u;top:0;width:2.2u;height:210u;background:linear-gradient(90deg,#d8ccb4,#efe6d4);transform-origin:0 50%;transform:rotateY(78deg)}
  /* Genuss-Pass, abgetrennt */
  .pass{left:6u;top:72u;width:97u;height:210u;transform:rotateZ(-6deg) rotateY(16deg) scale(.66);transform-origin:50% 100%}
  .pass .panel{left:0;box-shadow:0 0 0 .15u rgba(46,33,24,.12),0 3u 9u rgba(46,33,24,.3)}
  .pass .panel::after{background:linear-gradient(100deg,rgba(255,255,255,.1),rgba(46,33,24,.07))}
  .titelzeile{position:absolute;left:0;right:0;bottom:8u;text-align:center;font-family:var(--f-text);font-weight:600;font-size:3.4u;letter-spacing:.2em;text-transform:uppercase;color:#5A4636}
  @media print{body{--u:calc(297mm/470)}.buehne{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style>
''')
vor = KOPF.format(title='Z’sammkommen – Folder-Vorschau (Mockup)', extra=VCSS) + f'''<!-- Mockup des gefalzten Folders: offen (Innenseite), geschlossen (Titelseite) und abgetrennter Genuss-Pass.
     Reine HTML/CSS-Darstellung aus denselben Bausteinen wie folder.html. Als Bild: folder-vorschau.png -->
<div class="buehne">
  <div class="schatten" style="left:calc(40*var(--u));top:calc(234*var(--u));width:calc(330*var(--u));height:calc(26*var(--u))"></div>
  <div class="schatten" style="left:calc(302*var(--u));top:calc(266*var(--u));width:calc(130*var(--u));height:calc(18*var(--u))"></div>
  <div class="schatten" style="left:calc(14*var(--u));top:calc(270*var(--u));width:calc(84*var(--u));height:calc(18*var(--u))"></div>
  <div class="szene">
    <div class="obj offen">
{p_einladung().replace('p-einladung"','p-einladung links"')}
{p_hoefe(0,1,L1,'mitte')}
{p_hoefe(2,3,L2,'schmal rechts')}
    </div>
    <div class="obj zu">
{p_titel()}
      <i class="kante"></i>
    </div>
    <div class="obj pass">
{pass_vorne('schmal')}
    </div>
  </div>
  <p class="titelzeile">Einladungs-Folder DIN lang · Wickelfalz · mit abtrennbarem Genuss-Pass</p>
</div>
</body>
</html>
'''
# doppelte clipPath-IDs vermeiden (Tafel-SVG kommt pro Datei nur einmal vor)
open(OUT+'vorschau.html','w').write(vor)
print('ok', qrn)
