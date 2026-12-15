#!/usr/bin/env python3
# Generator: Siegel, Etiketten, Verpackungen Obsthof Apfelleiten
import os, math, random
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT = '/home/claude/marketing-event-heiligabend'
OUT = ROOT + '/site/firmen/obsthof-apfelleiten'
GOLD, GOLDD, BROWN, BROWNW, CREME, PAPIER, LEINEN = '#C8922E', '#9A6C1A', '#2E2118', '#5A4636', '#F6EFE2', '#FBF7EE', '#E9DFCB'
GREEN = '#3F5A2E'
_f = {}
def font(name, w):
    if (name, w) not in _f:
        f = instantiateVariableFont(TTFont(f'{ROOT}/tools/ttf/{name}.ttf'), {'wght': w})
        _f[(name, w)] = (f.getGlyphSet(), f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
    return _f[(name, w)]
def n1(v): return ('%.1f' % v).rstrip('0').rstrip('.')
def glyphs(name, w, size, text, ls=0):
    gs, cmap, hmtx, upm = font(name, w); s = size / upm; out = []
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None: raise SystemExit('Zeichen fehlt: %r in %s' % (ch, name))
        pen = SVGPathPen(gs, n1); gs[g].draw(TransformPen(pen, (s, 0, 0, -s, 0, 0)))
        out.append((hmtx[g][0] * s + ls, pen.getCommands()))
    return out
def tpath(name, w, size, text, ls=0):
    gs, cmap, hmtx, upm = font(name, w); s = size / upm; x = 0.0; d = []
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None: raise SystemExit('Zeichen fehlt: %r in %s' % (ch, name))
        pen = SVGPathPen(gs, n1); gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        c = pen.getCommands()
        if c: d.append(c)
        x += hmtx[g][0] * s + ls
    return x - ls, ' '.join(d)
def T(x, y, text, name='SourceSans3', w=400, size=12, fill=BROWN, anchor='m', ls=0, maxw=None, extra=''):
    wd, d = tpath(name, w, size, text, ls)
    if maxw and wd > maxw:
        size = size * maxw / wd; wd, d = tpath(name, w, size, text, ls)
    ox = x - wd / 2 if anchor == 'm' else (x - wd if anchor == 'e' else x)
    return f'<path transform="translate({n1(ox)},{n1(y)})" fill="{fill}" d="{d}"{extra}/>'
def arc(text, r, name='SourceSans3', w=700, size=15, ls=2.5, fill=BROWN, bottom=False):
    gl = glyphs(name, w, size, text, ls); W = sum(a for a, _ in gl) - ls; t = 0; o = []
    for a, d in gl:
        b = (t - W / 2) / r; deg = math.degrees(b)
        if d:
            if not bottom: o.append(f'<path transform="rotate({n1(deg)}) translate(0,{-r})" d="{d}"/>')
            else: o.append(f'<path transform="rotate({n1(-deg)}) translate(0,{r})" d="{d}"/>')
        t += a
    return f'<g fill="{fill}">' + ''.join(o) + '</g>'
def rich(x, y, w, text, size=12.5, lh=16.5, fill=BROWN):
    """[..] = fett. Liefert (svg, y_naechste_zeile)."""
    words = []; cur = []; buf = ''; bold = False
    def flush_seg():
        nonlocal buf
        if buf: cur.append((buf, bold)); buf = ''
    for ch in text:
        if ch == '[': flush_seg(); bold = True
        elif ch == ']': flush_seg(); bold = False
        elif ch == ' ':
            flush_seg()
            if cur: words.append(cur); cur = []
        else: buf += ch
    flush_seg()
    if cur: words.append(cur)
    sp = tpath('SourceSans3', 400, size, 'a a')[0] - 2 * tpath('SourceSans3', 400, size, 'a')[0]
    meas = []
    for wd in words:
        segs = [(tpath('SourceSans3', 700 if b else 400, size, t)) for t, b in wd]
        meas.append((sum(s[0] for s in segs), segs))
    out = []; cx = 0
    for tw, segs in meas:
        if cx > 0 and cx + tw > w: y += lh; cx = 0
        px = cx
        for sw, d in segs:
            out.append(f'<path transform="translate({n1(x + px)},{n1(y)})" d="{d}"/>'); px += sw
        cx += tw + sp
    return f'<g fill="{fill}">' + ''.join(out) + '</g>', y + lh


# ---------- Markenbausteine Obsthof ----------
RED, REDD, BLATT, BLATTD = '#A8322B', '#86241F', '#5E7A34', '#4A6328'
LINE = '#CDBE9F'
APPLE = 'M100 65C89 51 62 46 45 62C26 80 27 119 43 147C55 168 75 182 92 176C97 174 103 174 108 176C125 182 145 168 157 147C173 119 174 80 155 62C138 46 111 51 100 65Z'
LEAF = 'M111 48C117 28 139 19 159 24C156 44 134 56 111 48Z'
STEM = 'M100 67C100 53 103 43 109.5 33'
def signet(fill, gap, leaf=None):
    """Apfel-Signet, zentriert um 0,0 (Kasten 200x200). gap = Hintergrundfarbe (Hanglinien)."""
    o = f'<path d="{APPLE}" fill="{fill}"/>'
    o += f'<g fill="none" stroke="{gap}" stroke-width="6.5"><path d="M30 148.5C78 143 125 124 172 94"/><path d="M38 171C90 168 135 151 168 130"/></g>'
    o += f'<path d="{STEM}" fill="none" stroke="{fill}" stroke-width="6.5" stroke-linecap="round"/><path d="{LEAF}" fill="{leaf or fill}"/>'
    return f'<g transform="translate(-100,-100)">{o}</g>'
def blatt(col, s=1, rot=0):
    return f'<path transform="rotate({rot}) scale({s})" d="M0 9C-7 3 -7 -6 0 -12C7 -6 7 3 0 9Z" fill="{col}"/>'
def tropfen(col, s=1, sw=2.1):
    return f'<path transform="scale({s})" d="M0 -15C6 -6 11 0 11 6A11 11 0 0 1 -11 6C-11 0 -6 -6 0 -15Z" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linejoin="round"/>'

# ---------- Siegel (Radius 150 um 0,0) ----------
def siegel(kind):
    if kind == 'direktsaft':
        c = RED; N = 40; R = 144; d = ''
        for i in range(N):
            a0 = 2 * math.pi * i / N; a1 = 2 * math.pi * (i + 1) / N
            x0, y0 = R * math.cos(a0), R * math.sin(a0); x1, y1 = R * math.cos(a1), R * math.sin(a1)
            d += ('M%s %s' % (n1(x0), n1(y0)) if i == 0 else '') + 'A12 12 0 0 1 %s %s' % (n1(x1), n1(y1))
        o = f'<path d="{d}Z" fill="{PAPIER}" stroke="{c}" stroke-width="4"/>'
        o += f'<circle r="129" fill="none" stroke="{c}" stroke-width="1.6"/><circle r="87" fill="none" stroke="{c}" stroke-width="1.6"/>'
        o += arc('FRISCH GEPRESST · NICHT AUS KONZENTRAT', 101, size=13.6, ls=2.2, fill=c)
        o += arc('OHNE ZUCKERZUSATZ', 112.5, size=15.5, ls=3.2, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*107.5},22)">{blatt(BLATT, .95, sg*90)}</g>'
        o += f'<g transform="translate(0,-52)">{tropfen(c, 1.05, 2.6)}</g>'
        o += T(0, 16, '100 %', 'Fraunces', 700, 46, c)
        o += T(0, 47, 'Direktsaft', 'Fraunces-Italic', 600, 28, BROWN)
        o += f'<path d="M-30 62H30" stroke="{c}" stroke-width="1.6"/>'
        return o
    if kind == 'steiermark':
        c = BROWN
        o = f'<circle r="146" fill="{PAPIER}" stroke="{c}" stroke-width="5"/><circle r="135.5" fill="none" stroke="{c}" stroke-width="1.5"/>'
        o += arc('OBST VOM EIGENEN HANG', 104, size=15, ls=2.8, fill=c)
        o += arc('OBSTHOF APFELLEITEN', 115.5, size=15, ls=2.8, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*110},20)">{blatt(BLATT, 1, sg*90)}</g>'
        o += f'<circle r="92" fill="{RED}"/><circle r="85" fill="none" stroke="{CREME}" stroke-width="1.4" opacity=".75"/>'
        o += f'<g transform="translate(0,-47) scale(.33)">{signet(CREME, RED)}</g>'
        o += T(0, 6, 'Aus der', 'Caveat', 600, 27, CREME) + T(0, 38, 'Steiermark', 'Fraunces', 600, 27.5, CREME)
        o += T(0, 60, 'ÖSTERREICH', 'SourceSans3', 700, 9.5, '#F0C9A8', ls=3)
        return o
    if kind == 'bio':
        c = BLATTD
        o = f'<circle r="146" fill="{c}"/><circle r="137" fill="none" stroke="{CREME}" stroke-width="1.5"/>'
        o += arc('KONTROLLIERT BIOLOGISCH', 104, size=15.5, ls=3, fill=CREME)
        o += arc('AUS BIO-OBSTBAU', 115.5, size=15.5, ls=3, fill=CREME, bottom=True)
        for sg in (-1, 1): o += f'<circle cx="{sg*110}" cy="8" r="3.2" fill="{CREME}"/>'
        o += f'<circle r="90" fill="{PAPIER}"/><circle r="83" fill="none" stroke="{c}" stroke-width="1.4"/>'
        o += f'<g transform="translate(0,-36)" fill="{c}"><path d="M0 14C-3 2 -1 -8 4 -16" stroke="{c}" stroke-width="2.6" stroke-linecap="round" fill="none"/><path d="M-1 0C-5 -14 -19 -18 -28 -15C-26 -4 -15 4 -1 0Z"/><path d="M4 -8C9 -20 20 -23 28 -20C25 -10 15 -4 4 -8Z"/></g>'
        o += T(0, 34, 'BIO', 'Fraunces', 700, 56, c, ls=2)
        o += T(0, 56, 'vom Hang, ganz natürlich', 'Caveat', 600, 17, BROWN, maxw=128)
        return o
def svg(vb, body, label, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">\n<title>{label}</title>\n' + (f'<defs>{defs}</defs>\n' if defs else '') + body + '\n</svg>\n'

# ---------- Produkte ----------
F, FI = 'Fraunces', 'Fraunces-Italic'
P = [
 dict(slug='schilcher-sturm', name='Schilcher-Sturm', lines=[('Schilcher-', F, 600, 45), ('Sturm', F, 600, 45)], sub='nur im Herbst · prickelnd', acc='#C9566B', acct='#A83D55', ink=CREME, icon='traube', fw=340,
      claim='Vom Hang ins Glas.', desc=['Teilweise gegorener Traubenmost', 'vom Blauen Wildbacher – trüb & süß-herb.'], inhalt='1 Liter · 4–6 % vol.', seals=['steiermark'],
      zut='Teilweise gegorener Traubenmost (Blauer Wildbacher).', enth='Enthält [Sulfite]. Alkohol: ca. 4–6 % vol. (gärt weiter, vorhandener Alkohol mind. 1 % vol.). Abgabe erst ab 16 Jahren.',
      lag='Gekühlt (4–8 °C) und [immer aufrecht lagern] – die Flasche ist nicht dicht verschlossen. Nicht schütteln, nicht fest verschließen. Gekühlt ca. 10 Tage haltbar. Inhalt: 1 l.', kat='Schilcher-Sturm in der Glasflasche mit losem Gärverschluss'),
 dict(slug='apfelmost', name='Steirischer Apfelmost', lines=[('Steirischer', FI, 500, 25), ('Apfelmost', F, 600, 50)], sub='trocken · aus Streuobst', acc=BLATT, acct=BLATTD, ink=CREME, icon='apfel', fw=340,
      claim='Vom Hang ins Glas.', desc=['Obstwein aus alten steirischen', 'Apfelsorten – fruchtig-herb, feinperlig.'], inhalt='0,75 l · 6,5 % vol.', seals=['steiermark'],
      zut='Apfelwein aus steirischen Äpfeln, Antioxidationsmittel: [Schwefeldioxid].', enth='Enthält [Sulfite]. Alkohol: 6,5 % vol. Abgabe erst ab 16 Jahren.',
      lag='Kühl und dunkel lagern. Ungeöffnet 18 Monate haltbar, geöffnet gekühlt 3–4 Tage. Am besten bei 8–10 °C servieren. Inhalt: 0,75 l.', kat='Steirischer Apfelmost in der grünen Glasflasche'),
 dict(slug='apfelsaft', name='Naturtrüber Apfelsaft', lines=[('Naturtrüber', FI, 500, 25), ('Apfelsaft', F, 600, 50)], sub='Bio · 100 % Direktsaft', acc='#C8922E', acct='#9A6C1A', ink=BROWN, icon='tropfen', fw=340,
      claim='Vom Hang ins Glas.', desc=['Frisch gepresst aus handgepflückten', 'Äpfeln. Ohne Zuckerzusatz.'], inhalt='1 Liter', seals=['bio', 'direktsaft', 'steiermark'],
      zut='Apfelsaft* (100 % Direktsaft). *aus biologischer Landwirtschaft. Ohne Zuckerzusatz – enthält von Natur aus Zucker. Nicht aus Konzentrat.', enth=None,
      lag='Kühl und dunkel lagern. Naturtrüb – vor dem Öffnen schütteln. Ungeöffnet 12 Monate haltbar, geöffnet gekühlt 5 Tage. Mehrweg-Pfandflasche. Inhalt: 1 l.', kat='Naturtrüber Bio-Apfelsaft in der Mehrweg-Glasflasche'),
 dict(slug='apfelchips', name='Apfelchips', lines=[('Apfelchips', F, 600, 52)], sub='Bio · knusprig getrocknet', acc=RED, acct=RED, ink=CREME, icon='ring', fw=440,
      claim='Vom Hang ins Sackerl.', desc=['Hauchdünne Apfelringe, schonend getrocknet.', 'Nicht frittiert, ohne Zuckerzusatz.'], inhalt='80 g', seals=['bio', 'steiermark'],
      zut='Äpfel* (100 %). *aus biologischer Landwirtschaft. Ohne Zucker- und Fettzusatz, ungeschwefelt. 80 g entsprechen rund 800 g frischen Äpfeln.', enth=None,
      lag='Trocken lagern, nach dem Öffnen gut verschließen. 9 Monate haltbar. Inhalt: 80 g.', kat='Bio-Apfelchips im Standbodenbeutel mit Sichtfenster'),
 dict(slug='apfel-balsamessig', name='Apfel-Balsamessig', lines=[('Apfel-', FI, 500, 25), ('Balsamessig', F, 600, 46)], sub='3 Jahre im Eichenfass', acc='#5A1F24', acct='#5A1F24', ink=CREME, icon='fass', fw=340,
      claim='Vom Hang ins Glas.', desc=['Aus eingekochtem Apfelmost –', 'dunkel, sämig, mild süß-sauer.'], inhalt='250 ml', seals=['steiermark'],
      zut='Apfelessig, eingedickter Apfelsaft. 5 % Säure. Drei Jahre im Eichenfass gereift.', enth=None,
      lag='Bei Raumtemperatur, dunkel und gut verschlossen lagern. 5 Jahre haltbar. Inhalt: 250 ml.', kat='Apfel-Balsamessig in der schlanken Flasche mit Korken'),
]
def icon(kind, col):
    g = f'<g fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
    if kind == 'traube':
        c = ''.join(f'<circle cx="{x}" cy="{y}" r="4.6"/>' for x, y in ((-10, -5), (0, -5), (10, -5), (-5, 3.5), (5, 3.5), (0, 12)))
        return g + c + '<path d="M0 -10V-16M0 -14C4 -19 9 -19 12 -17"/></g>'
    if kind == 'apfel':
        return g + '<path d="M0 -6C-4 -11 -13 -10 -15 -2C-17 6 -11 15 -4 14C-2 13 2 13 4 14C11 15 17 6 15 -2C13 -10 4 -11 0 -6Z"/><path d="M0 -6C0 -10 1 -13 3 -16"/><path d="M4 -12C7 -18 13 -19 17 -17C15 -12 9 -9 4 -12Z"/></g>'
    if kind == 'tropfen': return tropfen(col, .95)
    if kind == 'ring':
        s = ''.join(f'<path transform="rotate({a})" d="M0 -1.5C-2 -4 -2 -6.5 0 -8.5C2 -6.5 2 -4 0 -1.5Z"/>' for a in range(0, 360, 72))
        return g + '<circle r="15"/>' + s + '</g>'
    if kind == 'fass':
        return g + '<path d="M-17 -9C-17 -12 17 -12 17 -9C20 -3 20 3 17 9C17 12 -17 12 -17 9C-20 3 -20 -3 -17 -9Z"/><path d="M-8 -11C-10 -4 -10 4 -8 11M8 -11C10 -4 10 4 8 11M-19 0H19"/></g>'
FH, HH = 380, 100
def front(p):
    """Schauseite fw x 380 (ohne Hintergrund; Kopfstreifen zeichnet der Aufrufer)."""
    fw = p['fw']; c = fw / 2; mw = fw - 44; L = p['lines']
    o = f'<g transform="translate({c},42) scale(.36)">{signet(p["ink"], p["acc"])}</g>'
    o += T(c, 88, 'OBSTHOF APFELLEITEN', 'SourceSans3', 700, 11.5, p['ink'], ls=3.2)
    if fw >= 400:
        o += T(c, 165, L[0][0], L[0][1], L[0][2], L[0][3], BROWN, maxw=mw)
        ys, yr, yd, dl, ds, yp = 202, 230, 266, 21, 15.5, 309
    else:
        if L[0][3] < 30: o += T(c, 141, L[0][0], L[0][1], L[0][2], L[0][3], p['acct']) + T(c, 190, L[1][0], L[1][1], L[1][2], L[1][3], BROWN, maxw=mw)
        else: o += T(c, 150, L[0][0], L[0][1], L[0][2], L[0][3], BROWN, maxw=mw) + T(c, 194, L[1][0], L[1][1], L[1][2], L[1][3], BROWN, maxw=mw)
        ys, yr, yd, dl, ds, yp = 224, 248, 278, 18, 13.6, 310
    o += T(c, ys, p['sub'], 'Caveat', 700, 28 if fw >= 400 else 26, p['acct'], maxw=mw)
    o += f'<path d="M{c-150 if fw>=400 else c-128} {yr}H{c-34}M{c+34} {yr}H{c+150 if fw>=400 else c+128}" stroke="{p["acct"]}" stroke-width="1.3" opacity=".7"/><g transform="translate({c},{yr}) scale(.82)">{icon(p["icon"], p["acct"])}</g>'
    o += T(c, yd, p['desc'][0], FI, 400, ds, BROWNW, maxw=mw) + T(c, yd + dl, p['desc'][1], FI, 400, ds, BROWNW, maxw=mw)
    fs = 20 if fw >= 400 else 18.5; wd = tpath(F, 600, fs, p['inhalt'])[0] + 40
    o += f'<rect x="{n1(c-wd/2)}" y="{yp}" width="{n1(wd)}" height="34" rx="17" fill="none" stroke="{BROWN}" stroke-width="1.6"/>' + T(c, yp + 23.5, p['inhalt'], F, 600, fs, BROWN)
    return o
LW = 1200
def etikett(p):
    fw = p['fw']; xa = (LW - fw) / 2; xb = xa + fw; lc = xa / 2
    o = f'<rect width="{LW}" height="{FH}" fill="{PAPIER}"/><rect width="{LW}" height="{HH}" fill="{p["acc"]}"/><rect y="{FH-12}" width="{LW}" height="12" fill="{p["acc"]}"/>'
    o += f'<path d="M{xa} {HH+14}V{FH-26}M{xb} {HH+14}V{FH-26}" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="2 5"/>'
    o += T(lc, 62, p['claim'], 'Caveat', 700, 34, p['ink'])
    n = len(p['seals']); sc = .455 if n < 3 else .40; gap = 156 if n < 3 else 132
    for i, k in enumerate(p['seals']):
        o += f'<g transform="translate({n1(lc + (i - (n-1)/2) * gap)},212) scale({sc})">{siegel(k)}</g>'
    o += T(lc, 317, 'Obstbau-Familie am Hang · seit 1962', FI, 400, 14.5, BROWNW)
    o += T(lc, 341, 'HERKUNFT: STEIERMARK, ÖSTERREICH', 'SourceSans3', 700, 10, p['acct'], ls=2.2)
    o += f'<g transform="translate({xa},0)">{front(p)}</g>'
    x = xb + 30; w = LW - x - 28
    o += T((xb + LW) / 2, 62, 'Was drin ist', 'Caveat', 700, 34, p['ink'])
    y = 128
    o += T(x, y, 'ZUTATEN', 'SourceSans3', 700, 10, p['acct'], 's', ls=2.2); y += 18
    r, y = rich(x, y, w, p['zut']); o += r; y += 4
    if p['enth']: r, y = rich(x, y, w, p['enth']); o += r; y += 4
    y += 5
    o += T(x, y, 'LAGERUNG & HALTBARKEIT', 'SourceSans3', 700, 10, p['acct'], 's', ls=2.2); y += 18
    r, y = rich(x, y, w, p['lag']); o += r
    assert y < 312, (p['slug'], y)
    o += f'<path d="M{x} 314H{LW-28}" stroke="{LINE}" stroke-width="1.2"/>'
    o += T(x, 333, 'Obsthof Apfelleiten · Leitenweg 12 · 8182 Puch bei Weiz', 'SourceSans3', 700, 12.5, BROWN, 's', maxw=w)
    o += T(x, 350, 'Abgefüllt am Hof in der Steiermark, Österreich' if fw < 400 else 'Hergestellt am Hof in der Steiermark, Österreich', 'SourceSans3', 400, 12, BROWNW, 's')
    o += f'<rect x=".5" y=".5" width="{LW-1}" height="{FH-1}" fill="none" stroke="#D5C7A9"/>'
    return svg(f'0 0 {LW} {FH}', o, f'Etikett {p["name"]} – Obsthof Apfelleiten')

# ---------- Verpackungen ----------
def schatten(id_):
    return f'<radialGradient id="{id_}"><stop offset="0" stop-color="#2E2118" stop-opacity=".36"/><stop offset=".6" stop-color="#2E2118" stop-opacity=".16"/><stop offset="1" stop-color="#2E2118" stop-opacity="0"/></radialGradient>'
def hgrad(id_, stops):
    return f'<linearGradient id="{id_}" x1="0" x2="1" y1="0" y2="0">' + ''.join(f'<stop offset="{a}" stop-color="{c}"' + (f' stop-opacity="{op}"' if op is not None else '') + '/>' for a, c, op in stops) + '</linearGradient>'
def sticker(kind, x, y, d, rot):
    return f'<g transform="translate({x},{y}) rotate({rot})"><circle r="{d/2+2}" cy="2" fill="#2E2118" opacity=".2"/><g transform="scale({d/300})">{siegel(kind)}</g></g>'
CX = 400
def bpath(b):
    nw, bw, yt, yn, ys, yb, r = b['nw'], b['bw'], b['yt'], b['yn'], b['ys'], b['yb'], b.get('r', 16)
    k1, k2 = b.get('k1', .5), b.get('k2', .6); sh = ys - yn
    return (f'M{CX-nw} {yt}H{CX+nw}V{yn}C{CX+nw} {n1(yn+sh*k1)} {CX+bw} {n1(ys-sh*k2)} {CX+bw} {ys}V{yb-r}Q{CX+bw} {yb} {CX+bw-r} {yb}H{CX-bw+r}Q{CX-bw} {yb} {CX-bw} {yb-r}'
            f'V{ys}C{CX-bw} {n1(ys-sh*k2)} {CX-nw} {n1(yn+sh*k1)} {CX-nw} {yn}Z')
def label_on(p, b, y0, u):
    """Rundum-Etikett auf dem Flaschenkörper, leicht gewölbt."""
    bw = b['bw']; x0, x1 = CX - bw + 2, CX + bw - 2; s = (2 * bw - 6) / p['fw']; h = FH * s; y1 = y0 + h; c = 7; hs = HH * s
    cp = f'M{x0} {n1(y0)}Q{CX} {n1(y0+2*c)} {x1} {n1(y0)}V{n1(y1)}Q{CX} {n1(y1+2*c)} {x0} {n1(y1)}Z'
    defs = f'<clipPath id="{u}lb"><path d="{cp}"/></clipPath>' + hgrad(u + 'le', [(0, '#2E2118', .34), (.1, '#2E2118', .12), (.3, '#2E2118', 0), (.72, '#2E2118', 0), (.9, '#2E2118', .12), (1, '#2E2118', .34)])
    o = f'<path d="{cp}" transform="translate(0,3)" fill="#2E2118" opacity=".2"/>'
    o += f'<g clip-path="url(#{u}lb)"><rect x="{x0}" y="{n1(y0-5)}" width="{x1-x0}" height="{n1(h+30)}" fill="{PAPIER}"/>'
    o += f'<path d="M{x0} {n1(y0-5)}H{x1}V{n1(y0+hs)}Q{CX} {n1(y0+hs+2*c)} {x0} {n1(y0+hs)}Z" fill="{p["acc"]}"/>'
    o += f'<path d="M{x0} {n1(y1-12*s)}Q{CX} {n1(y1-12*s+2*c)} {x1} {n1(y1-12*s)}V{n1(y1+30)}H{x0}Z" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(CX-p["fw"]*s/2)},{n1(y0+c*.85)}) scale({s:.4f})">{front(p)}</g>'
    o += f'<rect x="{x0}" y="{n1(y0-5)}" width="{x1-x0}" height="{n1(h+30)}" fill="url(#{u}le)"/>'
    o += f'<rect x="{n1(CX-bw*.62)}" y="{n1(y0-5)}" width="{n1(bw*.16)}" height="{n1(h+30)}" fill="#fff" opacity=".1"/>'
    o += f'<path d="M{x0} {n1(y0+4)}Q{CX} {n1(y0+4+2*c)} {x1} {n1(y0+4)}M{x0} {n1(y1-4)}Q{CX} {n1(y1-4+2*c)} {x1} {n1(y1-4)}" fill="none" stroke="{CREME}" stroke-width="1.6" opacity=".8"/></g>'
    return defs, o, y1
def flasche(p, b, liq, glass, lab_y, closure, extra_under='', extra_over='', bubbles=0, foam=False, fill=None):
    u = p['slug'][:2] + p['slug'][-1]; rnd = random.Random(p['slug'])
    nw, bw, yt, yn, ys, yb = b['nw'], b['bw'], b['yt'], b['yn'], b['ys'], b['yb']
    bp = bpath(b); fy = fill or (yn - 22)
    defs = schatten(u + 's') + f'<clipPath id="{u}b"><path d="{bp}"/></clipPath>'
    defs += hgrad(u + 'q', [(0, liq[0], None), (.16, liq[1], None), (.42, liq[2], None), (.8, liq[1], None), (1, liq[0], None)])
    defs += hgrad(u + 'g', [(0, glass[1], None), (.2, glass[0], None), (.5, glass[2], None), (.85, glass[0], None), (1, glass[1], None)])
    o = f'<ellipse cx="{CX}" cy="{yb+1}" rx="{bw+62}" ry="15" fill="url(#{u}s)"/>'
    o += f'<path d="{bp}" fill="url(#{u}g)" opacity="{glass[3]}"/>'
    o += f'<g clip-path="url(#{u}b)">'
    o += extra_under
    o += f'<rect x="{CX-bw}" y="{fy}" width="{2*bw}" height="{yb-fy}" fill="url(#{u}q)" opacity="{liq[3]}"/>'
    o += f'<ellipse cx="{CX}" cy="{fy}" rx="{nw-1}" ry="4.5" fill="{liq[2]}"/>'
    if foam:
        for i in range(26):
            x = CX + rnd.uniform(-nw + 4, nw - 4); y = fy + rnd.uniform(-7, 7); r = rnd.uniform(3, 6.5)
            o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(r)}" fill="#FFF3F0" opacity="{rnd.choice([.75,.9,1])}"/>'
    for i in range(bubbles):
        x = CX + rnd.uniform(-bw + 16, bw - 16); y = rnd.uniform(fy + 16, yb - 14); r = rnd.uniform(1.6, 4.2)
        hw = bw if y > ys else nw + (bw - nw) * max(0, (y - yn) / (ys - yn)) ** 1.6
        if abs(x - CX) > hw - 9: continue
        o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(r)}" fill="none" stroke="#fff" stroke-width="1.2" opacity="{rnd.choice([.45,.6,.8])}"/>'
    # dicker Glasboden + Glanz
    o += f'<path d="M{CX-bw} {yb-13}Q{CX} {yb-25} {CX+bw} {yb-13}V{yb}H{CX-bw}Z" fill="{glass[2]}" opacity=".5"/>'
    o += f'<rect x="{CX-bw+13}" y="{ys+6}" width="15" height="{yb-ys-34}" rx="7.5" fill="#fff" opacity=".38"/><rect x="{CX-bw+36}" y="{ys+22}" width="5" height="{yb-ys-70}" rx="2.5" fill="#fff" opacity=".24"/>'
    o += f'<rect x="{CX+bw-24}" y="{ys+10}" width="9" height="{yb-ys-40}" rx="4.5" fill="#fff" opacity=".2"/>'
    o += f'<rect x="{CX-nw+5}" y="{yt+26}" width="{max(5, nw*.22):.1f}" height="{yn-yt-30}" rx="3" fill="#fff" opacity=".42"/><rect x="{CX+nw-10}" y="{yt+30}" width="4" height="{yn-yt-40}" rx="2" fill="#fff" opacity=".22"/>'
    sh = ys - yn
    o += f'<path d="M{CX-nw+9} {yn+6}C{CX-nw+9} {n1(yn+sh*.5)} {CX-bw+20} {n1(ys-sh*.55)} {CX-bw+20} {ys-4}" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".34"/>'
    o += '</g>'
    ld, lo, ly1 = label_on(p, b, lab_y, u); defs += ld; o += lo
    o += f'<path d="{bp}" fill="none" stroke="{glass[4]}" stroke-width="4" opacity=".75" stroke-linejoin="round"/>'
    o += extra_over + closure
    return svg('0 0 800 800', o, f'{p["kat"]} – Obsthof Apfelleiten', defs)
def lippe(b, glass, h=15, ex=5):
    return f'<rect x="{CX-b["nw"]-ex}" y="{b["yt"]}" width="{2*(b["nw"]+ex)}" height="{h}" rx="6" fill="{glass[0]}" stroke="{glass[4]}" stroke-width="3"/>'
def rillen(x0, x1, y0, y1, n, col, op=.35):
    return ''.join(f'<path d="M{n1(x0+(x1-x0)*(i+.5)/n)} {y0}V{y1}" stroke="{col}" stroke-width="2" opacity="{op}"/>' for i in range(n))
CLEAR = ('#E3EBE4', '#B9C9C0', '#F4F8F4', .62, '#7F968C')
GREENG = ('#9BB574', '#6B8845', '#BDD197', .9, '#34491C')

def sturm(p):
    b = dict(nw=31, bw=114, yt=92, yn=236, ys=336, yb=752)
    liq = ('#C9647A', '#E58C9A', '#F3B4B8', 1)
    # loser Gärverschluss: Kappe mit Schlitzen, sitzt locker
    x0, x1 = CX - 41, CX + 41
    cl = lippe(b, CLEAR)
    cl += f'<path d="M{x0} 96V58Q{x0} 44 {x0+14} 44H{x1-14}Q{x1} 44 {x1} 58V96Z" fill="{p["acc"]}" stroke="{p["acct"]}" stroke-width="3" stroke-linejoin="round"/>'
    cl += f'<path d="M{x0+8} 56Q{x0+8} 51 {x0+14} 51H{x1-22}" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".4"/>'
    cl += ''.join(f'<rect x="{CX-27+i*14.5:.1f}" y="66" width="6" height="22" rx="3" fill="{p["acct"]}" opacity=".85"/>' for i in range(5))
    cl += f'<path d="M{x0} 96H{x1}" stroke="{p["acct"]}" stroke-width="3" stroke-linecap="round"/>'
    # Anhänger
    tg = f'<path d="M{CX-33} 196Q{CX} 207 {CX+33} 196" fill="none" stroke="#8A6A45" stroke-width="2.6" stroke-linecap="round"/><path d="M{CX+26} 199C{CX+50} 214 {CX+74} 222 {CX+96} 246" fill="none" stroke="#8A6A45" stroke-width="2.2" stroke-linecap="round"/>'
    t = f'<path d="M-52 -58L-34 -78H34L52 -58V78H-52Z" transform="translate(4,4)" fill="#2E2118" opacity=".2"/>'
    t += f'<path d="M-52 -58L-34 -78H34L52 -58V78H-52Z" fill="{PAPIER}" stroke="{p["acct"]}" stroke-width="2.4" stroke-linejoin="round"/><circle cy="-62" r="5.5" fill="#8A6A45" opacity=".85"/><circle cy="-62" r="8.5" fill="none" stroke="{p["acct"]}" stroke-width="1.6"/>'
    t += f'<path d="M0 -22V-44M-9 -35L0 -45L9 -35" fill="none" stroke="{p["acct"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    t += T(0, 2, 'Aufrecht', 'Caveat', 700, 27, p['acct']) + T(0, 27, 'lagern!', 'Caveat', 700, 27, p['acct'])
    t += f'<path d="M-30 37H30" stroke="{LINE}" stroke-width="1.2"/>'
    t += T(0, 52, 'GÄRT NOCH –', 'SourceSans3', 700, 8.8, BROWN, ls=1.2) + T(0, 65, 'NICHT DICHT', 'SourceSans3', 700, 8.8, BROWN, ls=1.2)
    tg += f'<g transform="translate(511,318) rotate(9)">{t}</g>'
    return flasche(p, b, liq, CLEAR, 446, cl, extra_over=tg, bubbles=90, foam=True, fill=262)
def most(p):
    b = dict(nw=27, bw=100, yt=64, yn=232, ys=404, yb=752, k1=.42, k2=.5)
    liq = ('#33491A', '#4C6628', '#6C8838', .97)
    # Kapsel
    x0, x1 = CX - 31, CX + 31
    cl = f'<path d="M{x0} 150V52Q{x0} 44 {x0+8} 44H{x1-8}Q{x1} 44 {x1} 52V150Z" fill="{RED}"/>'
    cl += f'<path d="M{x0} 150V52Q{x0} 44 {x0+8} 44H{x0+16}V150Z" fill="{REDD}" opacity=".55"/><rect x="{x0+20}" y="50" width="7" height="96" rx="3.5" fill="#fff" opacity=".22"/>'
    cl += f'<rect x="{x0-2}" y="60" width="{x1-x0+4}" height="9" rx="3" fill="{REDD}"/><rect x="{x0}" y="136" width="{x1-x0}" height="5" fill="{CREME}" opacity=".85"/>'
    cl += f'<g transform="translate({CX+3},104) scale(.2)">{signet(CREME, RED)}</g>'
    st = sticker('steiermark', 444, 372, 92, 10)
    return flasche(p, b, liq, GREENG, 458, cl, extra_over=st)
def saft(p):
    b = dict(nw=52, bw=120, yt=84, yn=176, ys=282, yb=752, k1=.55, k2=.62)
    liq = ('#C98A22', '#E0A940', '#EFC465', 1)
    x0, x1 = CX - 60, CX + 60
    cl = f'<path d="M{x0} 96V56Q{x0} 44 {x0+12} 44H{x1-12}Q{x1} 44 {x1} 56V96Q{x1} 100 {x1-4} 100H{x0+4}Q{x0} 100 {x0} 96Z" fill="{RED}"/>'
    cl += f'<path d="M{x0} 96V56Q{x0} 44 {x0+12} 44H{x0+22}V100H{x0+4}Q{x0} 100 {x0} 96Z" fill="{REDD}" opacity=".5"/>'
    cl += rillen(x0 + 4, x1 - 4, 62, 96, 17, REDD, .6) + f'<path d="M{x0+10} 52H{x1-26}" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".35"/>'
    # Mehrweg-Optik: Reliefringe + Prägung
    un = ''
    ov = ''.join(f'<path d="M{CX-120} {y}Q{CX} {y+12} {CX+120} {y}" fill="none" stroke="#fff" stroke-width="{w}" opacity="{op}"/>' for y, w, op in ((300, 3, .5), (310, 2, .35), (712, 3, .5), (722, 2, .35)))
    ov += f'<g opacity=".7">{T(CX, 702, "MEHRWEG · PFANDFLASCHE", "SourceSans3", 700, 11.5, "#FFF6DC", ls=3.2)}</g>'
    ov += sticker('bio', 470, 340, 84, 10)
    return flasche(p, b, liq, CLEAR, 400, cl, extra_over=ov, fill=150)
def essig(p):
    b = dict(nw=26, bw=100, yt=104, yn=262, ys=352, yb=752, k1=.5, k2=.6, r=12)
    liq = ('#1C0B0A', '#3A1512', '#62261C', 1)
    un = f'<rect x="{CX-22}" y="104" width="44" height="46" fill="#C9A36B"/>' + ''.join(f'<circle cx="{CX-14+i*9}" cy="{116+(i*13)%28}" r="1.6" fill="#9A7748"/>' for i in range(4))
    x0, x1 = CX - 34, CX + 34
    cl = lippe(b, CLEAR, 14, 5)
    cl += f'<path d="M{x0} 104V58Q{x0} 44 {x0+14} 44H{x1-14}Q{x1} 44 {x1} 58V104Z" fill="{p["acc"]}"/><path d="M{x0} 104V58Q{x0} 44 {x0+14} 44H{x0+20}V104Z" fill="#000" opacity=".25"/>'
    cl += f'<rect x="{x0+24}" y="52" width="6" height="44" rx="3" fill="#fff" opacity=".22"/><rect x="{x0}" y="92" width="{x1-x0}" height="4" fill="#C8922E"/>'
    ov = f'<rect x="{CX-b["bw"]+2}" y="{446-22}" width="{2*b["bw"]-4}" height="3" fill="#C8922E" opacity=".0"/>'
    return flasche(p, b, liq, CLEAR, 452, cl, extra_under=un, extra_over=ov, fill=232)
def apfelring(rnd, r=37):
    sq = rnd.uniform(.72, 1); rot = rnd.randint(0, 180)
    o = f'<ellipse cx="3" cy="5" rx="{r+2}" ry="{n1((r+2)*sq)}" transform="rotate({rot})" fill="#2E2118" opacity=".3"/>'
    o += f'<g transform="rotate({rot}) scale(1,{n1(sq)})"><circle r="{r}" fill="url(#chf)" stroke="{rnd.choice(["#B9432E","#C4582F","#A8322B","#C98B2E"])}" stroke-width="3.6"/>'
    o += f'<circle r="{n1(r*.7)}" fill="none" stroke="#D9B878" stroke-width="1.2" opacity=".7"/><circle r="{n1(r*.33)}" fill="#E2C083" opacity=".65"/>'
    o += ''.join(f'<path transform="rotate({a})" d="M0 -2C-3.4 -6 -3.4 -10 0 -13.5C3.4 -10 3.4 -6 0 -2Z" fill="#8A6236"/>' for a in range(0, 360, 72))
    o += f'<path d="M{n1(-r*.75)} {n1(-r*.3)}A{n1(r*.82)} {n1(r*.82)} 0 0 1 {n1(-r*.2)} {n1(-r*.8)}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".5"/></g>'
    return o
def chips(p):
    u = 'ch'; rnd = random.Random(5); x0, x1 = 176, 624
    bag = f'M{x0+8} 44H{x1-8}L{x1} 92C{x1+9} 300 {x1+9} 600 {x1+2} 728Q{x1} 752 {x1-24} 752H{x0+24}Q{x0} 752 {x0-2} 728C{x0-9} 600 {x0-9} 300 {x0} 92Z'
    wt = 'translate(400,238) scale(1.5) translate(-100,-100)'
    defs = schatten(u + 's') + f'<clipPath id="{u}b"><path d="{bag}"/></clipPath><clipPath id="{u}w"><path d="{APPLE}" transform="{wt}"/></clipPath>'
    defs += hgrad(u + 'k', [(0, '#D6C7A8', None), (.08, '#EDE2CC', None), (.45, '#F8F1E2', None), (.92, '#EDE2CC', None), (1, '#D2C2A2', None)])
    defs += hgrad(u + 'e', [(0, '#2E2118', .24), (.07, '#2E2118', .04), (.3, '#2E2118', 0), (.93, '#2E2118', .04), (1, '#2E2118', .24)])
    defs += '<radialGradient id="chf"><stop offset="0" stop-color="#EBD097"/><stop offset=".55" stop-color="#F6E6BC"/><stop offset="1" stop-color="#EACB8C"/></radialGradient>'
    defs += f'<linearGradient id="{u}i" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#5E4526"/><stop offset="1" stop-color="#94734A"/></linearGradient>'
    s = .9; y0 = 386; h = FH * s; pw = p['fw'] * s
    o = f'<ellipse cx="400" cy="753" rx="290" ry="17" fill="url(#{u}s)"/>'
    o += f'<path d="{bag}" fill="url(#{u}k)"/><g clip-path="url(#{u}b)">'
    # Siegelnaht + Zip
    o += f'<rect x="150" y="44" width="500" height="44" fill="{p["acc"]}"/>' + ''.join(f'<path d="M150 {y}H650" stroke="{REDD}" stroke-width="1.6" opacity=".6"/>' for y in range(50, 88, 6))
    o += f'<rect x="{400-22}" y="57" width="44" height="14" rx="7" fill="#F6EFE2" opacity=".0"/>'
    o += f'<path d="M150 102H650M150 108H650" stroke="#CDBE9F" stroke-width="1.6"/>'
    # Druck: Kopfstreifen, Schauseite, Bodenstreifen
    o += f'<rect x="150" y="{y0}" width="500" height="{HH*s}" fill="{p["acc"]}"/><path d="M150 {n1(y0+h-12*s)}H650V760H150Z" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(400-pw/2)},{y0}) scale({s})">{front(p)}</g>'
    # Blatt + Stiel gedruckt
    o += f'<g transform="{wt}"><path d="{STEM}" fill="none" stroke="#6B4428" stroke-width="6" stroke-linecap="round"/><path d="{LEAF}" fill="{BLATT}"/><path d="M116 46C128 40 142 32 154 26" fill="none" stroke="{BLATTD}" stroke-width="1.6" stroke-linecap="round"/></g>'
    # Fenster
    o += f'<path d="{APPLE}" transform="{wt}" fill="url(#{u}i)"/><g clip-path="url(#{u}w)">'
    pts = [(x, y) for y in (176, 224, 272, 320, 352) for x in (300, 352, 404, 456, 506)]
    rnd.shuffle(pts)
    for x, y in pts:
        o += f'<g transform="translate({x + rnd.randint(-12, 12)},{y + rnd.randint(-10, 10)})">{apfelring(rnd, rnd.uniform(33, 39))}</g>'
    o += f'<path d="M280 150L372 150L290 330L280 330Z" fill="#fff" opacity=".16"/><path d="M405 150L436 150L330 370L306 370Z" fill="#fff" opacity=".11"/></g>'
    o += f'<path d="{APPLE}" transform="{wt}" fill="none" stroke="#B7A482" stroke-width="2.4"/><path d="{APPLE}" transform="translate(400,238) scale(1.56) translate(-100,-100.5)" fill="none" stroke="#fff" stroke-width="1.6" opacity=".8"/>'
    # Schattierung, Standboden
    o += f'<rect x="150" y="40" width="500" height="720" fill="url(#{u}e)"/>'
    o += f'<path d="M{x0+4} 716Q400 762 {x1-4} 716" fill="none" stroke="#2E2118" stroke-width="2" opacity=".28"/><path d="M{x0+4} 719Q400 765 {x1-4} 719" fill="none" stroke="#fff" stroke-width="1.5" opacity=".3"/>'
    o += f'<rect x="{x0+16}" y="120" width="10" height="250" rx="5" fill="#fff" opacity=".35"/></g>'
    o += f'<path d="{bag}" fill="none" stroke="#B7A482" stroke-width="2"/>'
    o += f'<rect x="{400-24}" y="58" width="48" height="15" rx="7.5" fill="#fff" opacity="0"/>'
    o += sticker('bio', 566, 176, 100, 12)
    return svg('0 0 800 800', o, f'{p["kat"]} – Obsthof Apfelleiten', defs)

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    assert '<text' not in s and 'font-family' not in s and 'href' not in s
SIEGEL = (('bio', 'Siegel Bio – kontrolliert biologisch'), ('steiermark', 'Siegel Aus der Steiermark – Obst vom eigenen Hang'), ('direktsaft', 'Siegel 100 % Direktsaft – ohne Zuckerzusatz'))
for k, lab in SIEGEL:
    write(f'{OUT}/siegel/{k}.svg', svg('0 0 300 300', f'<g transform="translate(150,150)">{siegel(k)}</g>', lab + ' (Obsthof Apfelleiten, eigenes Zeichen)'))
FN = {'schilcher-sturm': sturm, 'apfelmost': most, 'apfelsaft': saft, 'apfelchips': chips, 'apfel-balsamessig': essig}
for p in P:
    write(f'{OUT}/produkte/{p["slug"]}/etikett.svg', etikett(p))
    v = FN[p['slug']](p)
    write(f'{OUT}/produkte/{p["slug"]}/verpackung.svg', v)
    print(p['slug'], len(v) // 1024, 'KB')
