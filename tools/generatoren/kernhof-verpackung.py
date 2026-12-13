#!/usr/bin/env python3
# Generator: Siegel, Etiketten, Verpackungen Kernhof Sulmtal
import os, math, random
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT = '/home/claude/marketing-event-heiligabend'
OUT = ROOT + '/site/firmen/kernhof-sulmtal'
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

# ---------- Markenbausteine ----------
def svg(vb, body, label, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">\n<title>{label}</title>\n' + (f'<defs>{defs}</defs>\n' if defs else '') + body + '\n</svg>\n'

def schatten(id_):
    return f'<radialGradient id="{id_}"><stop offset="0" stop-color="#2E2118" stop-opacity=".34"/><stop offset=".6" stop-color="#2E2118" stop-opacity=".16"/><stop offset="1" stop-color="#2E2118" stop-opacity="0"/></radialGradient>'
def zigzag(x0, x1, y, amp, n, rev=False):
    pts = []
    for i in range(2 * n + 1):
        x = x0 + (x1 - x0) * i / (2 * n); pts.append((x, y + (amp if i % 2 else 0)))
    if rev: pts = pts[::-1]
    return ' '.join(f'L{n1(x)} {n1(y)}' for x, y in pts)

# ================= Kernhof Sulmtal =================
GREEN, GREEND, GOLD, GOLDD = '#2F4A2B', '#223620', '#D4912F', '#A66A14'
BIOG = '#55702C'
_n = 0
SEED = 'M0,-49C10,-37 29,-12 29,13C29,33 16,46 0,46C-16,46 -29,33 -29,13C-29,-12 -10,-37 0,-49Z'
DROP = 'M0,-24C7,-12 13,-3 13,6A13,13 0 0 1 -13,6C-13,-3 -7,-12 0,-24Z'
def signet(fill, gap, drop=GOLD):
    """Signet (Radius 96 um 0,0): fill = Kreisflaeche, gap = Linien/Kern (Negativ: fill hell, gap Akzent)."""
    global _n; _n += 1; cid = f'sg{_n}'
    return (f'<g transform="translate(-100,-100)"><clipPath id="{cid}"><circle cx="100" cy="100" r="85"/></clipPath>'
            f'<circle cx="100" cy="100" r="96" fill="{fill}"/><circle cx="100" cy="100" r="87.5" fill="none" stroke="{gap}" stroke-width="2.4"/>'
            f'<g clip-path="url(#{cid})" fill="{gap}"><path d="M0,152C36,135 70,133 104,146C136,158 168,154 200,140V163C170,174 140,176 108,166C72,155 38,158 0,172Z"/><path d="M0,184C40,170 76,170 112,179C144,187 172,186 200,177V200H0Z"/></g>'
            f'<g transform="translate(100 80) scale(1.12)"><path fill="{gap}" d="{SEED}"/><path fill="none" stroke="{fill}" stroke-width="2.6" transform="translate(0 1.5) scale(.79)" d="{SEED}"/><path fill="{drop}" transform="translate(0 13)" d="{DROP}"/></g></g>')
KP = 'M0 -11C7.6 -6 7.4 6.5 0 10.5C-7.4 6.5 -7.6 -6 0 -11Z'
def kern(x, y, r, s=1.0, fill='#4E6230', st='#27341A', hi='#8FA35A', sh=True):
    o = f'<g transform="translate({n1(x)},{n1(y)}) rotate({r}) scale({n1(s)})">'
    if sh: o += f'<path d="{KP}" transform="translate(1.3,1.7)" fill="#1A140A" opacity=".4"/>'
    return o + f'<path d="{KP}" fill="{fill}" stroke="{st}" stroke-width="1"/><path d="M-2.9 -6.4C-5 -2.4 -4.9 3.4 -2.5 6.8" fill="none" stroke="{hi}" stroke-width="1.5" stroke-linecap="round" opacity=".85"/></g>'
def kerne3(col, s=1, filled=False):
    a = f'fill="{col}"' if filled else f'fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round"'
    k = ''.join(f'<g transform="translate({x},{y}) rotate({r})"><path d="M0 -13C7 -8 7 6 0 13C-7 6 -7 -8 0 -13Z"/>' + ('' if filled else '<path d="M0 -7V7"/>') + '</g>' for x, y, r in ((-17, 2, -35), (0, 0, 0), (17, 2, 35)))
    return f'<g transform="scale({s})" {a}>{k}</g>'
def scallop(R, N, fill, stroke, sw=4):
    d = ''
    for i in range(N):
        a0 = 2 * math.pi * i / N; a1 = 2 * math.pi * (i + 1) / N
        d += ('M%s %s' % (n1(R * math.cos(a0)), n1(R * math.sin(a0))) if i == 0 else '') + 'A12 12 0 0 1 %s %s' % (n1(R * math.cos(a1)), n1(R * math.sin(a1)))
    return f'<path d="{d}Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

# ---------- Siegel (Radius 150 um 0,0) ----------
def siegel(kind):
    if kind == 'eigene-presse':
        c = GOLDD
        o = scallop(144, 40, PAPIER, c)
        o += f'<circle r="129" fill="none" stroke="{c}" stroke-width="1.6"/><circle r="87" fill="none" stroke="{c}" stroke-width="1.6"/>'
        o += arc('AUS EIGENER PRESSE', 101, size=16, ls=3.6, fill=c)
        o += arc('ÖLMÜHLE SEIT 1924', 113, size=16, ls=3.6, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*107.5},8) scale(.55)"><path d="{KP}" fill="{c}"/></g>'
        o += f'<g transform="translate(0,-40) scale(1.05)"><path d="{DROP}" fill="{GOLD}" stroke="{GREEN}" stroke-width="2.4"/><path d="M-6 6A6.5 6.5 0 0 0 0 12.5" fill="none" stroke="{PAPIER}" stroke-width="2.2" stroke-linecap="round"/></g>'
        o += T(0, 18, 'Eigene', 'Fraunces-Italic', 600, 31, GREEN) + T(0, 49, 'Presse', 'Fraunces-Italic', 600, 31, GREEN)
        o += f'<path d="M-30 62H30" stroke="{c}" stroke-width="1.6"/>'
        return o
    if kind == 'herkunft':
        c = GREEN
        o = f'<circle r="146" fill="{PAPIER}" stroke="{c}" stroke-width="5"/><circle r="135.5" fill="none" stroke="{c}" stroke-width="1.5"/>'
        o += arc('GESCHÜTZTE HERKUNFT', 104, size=15.5, ls=3.4, fill=c)
        o += arc('100 % STEIRISCHE KERNE', 116, size=15.5, ls=3.2, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*110},10) scale(.55)"><path d="{KP}" fill="{GOLDD}"/></g>'
        o += f'<circle r="92" fill="{c}"/><circle r="85" fill="none" stroke="{GOLD}" stroke-width="1.4"/>'
        o += f'<g transform="translate(0,-50)">{kerne3(GOLD, .82, True)}</g>'
        o += T(0, 0, 'Echt', 'Caveat', 700, 30, CREME) + T(0, 34, 'steirisch', 'Fraunces', 600, 31, CREME)
        o += T(0, 58, 'STEIERMARK', 'SourceSans3', 700, 9.5, GOLD, ls=3)
        return o
    if kind == 'bio':
        c = BIOG
        o = f'<circle r="146" fill="{c}"/><circle r="137" fill="none" stroke="{CREME}" stroke-width="1.5"/>'
        o += arc('KONTROLLIERT BIOLOGISCH', 104, size=15.5, ls=3, fill=CREME)
        o += arc('AUS BIO-LANDWIRTSCHAFT', 115.5, size=15.5, ls=3, fill=CREME, bottom=True)
        for sg in (-1, 1): o += f'<circle cx="{sg*110}" cy="8" r="3.2" fill="{CREME}"/>'
        o += f'<circle r="90" fill="{PAPIER}"/><circle r="83" fill="none" stroke="{c}" stroke-width="1.4"/>'
        o += f'<g transform="translate(0,-34)" fill="{c}"><path d="M0 16V-6" stroke="{c}" stroke-width="2.6" stroke-linecap="round" fill="none"/><path d="M0 -4C-4 -18 -18 -22 -27 -19C-25 -8 -14 0 0 -4Z"/><path d="M1 2C6 -10 17 -13 25 -10C22 0 12 6 1 2Z"/></g>'
        o += T(0, 34, 'BIO', 'Fraunces', 700, 56, c, ls=2)
        o += T(0, 56, 'vom Feld bis ins Glas', 'Caveat', 700, 17, BROWN)
        return o

# ---------- Produkte ----------
P = [
 dict(slug='kuerbiskernoel', name='Steirisches Kürbiskernöl', kurz='Kürbiskernöl', sub='100 % rein · aus Erstpressung', acc=GREEN, acct=GREEN, drop=GOLD, icon='tropfen',
      desc=['Dunkelgrün, dickflüssig und kräftig nussig –', 'schonend geröstet, in der eigenen Mühle gepresst.'], inhalt='0,5 l', seals=['herkunft', 'eigene-presse'],
      zut='100 % Kürbiskernöl aus gerösteten steirischen Kürbiskernen.', all=None, je='100 ml',
      nw='3.404 kJ / 828 kcal · Fett 92 g (ges. 17 g) · Kohlenhydrate 0 g (Zucker 0 g) · Eiweiß 0 g · Salz 0 g',
      halt='Ungeöffnet 12 Monate haltbar. Kühl und dunkel lagern, nicht zum Braten erhitzen.', preis='€ 16,90', vp='dunkle Glasflasche mit Halsanhänger', akz='Kernölgrün'),
 dict(slug='kuerbiskerne', name='Kürbiskerne', kurz='Kürbiskerne geröstet & gesalzen (Bio)', sub='Bio · geröstet & gesalzen', acc='#5E7A34', acct='#4C6628', drop=GOLD, icon='kern',
      desc=['Knackige, schalenlose steirische Kürbiskerne,', 'schonend geröstet und fein gesalzen.'], inhalt='200 g', seals=['bio', 'herkunft'],
      zut='Kürbiskerne* (98,8 %), Steinsalz. *aus biologischer Landwirtschaft. Kann Spuren von Schalenfrüchten enthalten.', all=None, je='100 g',
      nw='2.487 kJ / 600 kcal · Fett 48 g (ges. 9,0 g) · Kohlenhydrate 4,0 g (Zucker 1,1 g) · Eiweiß 35 g · Salz 1,2 g',
      halt='9 Monate haltbar. Trocken, kühl und lichtgeschützt lagern.', preis='€ 5,90', vp='Standbodenbeutel mit Sichtfenster', akz='Blattgrün'),
 dict(slug='kernpesto', name='Kürbiskern-Pesto', kurz='Kürbiskern-Pesto', sub='mit Kernöl & Bergkäse', acc='#7C8B2E', acct='#667420', drop=CREME, icon='moerser',
      desc=['Geröstete Kürbiskerne, grob gemahlen,', 'mit Kernöl, Bergkäse und einem Hauch Knoblauch.'], inhalt='140 g', seals=['herkunft', 'eigene-presse'],
      zut='Kürbiskerne (42 %), Sonnenblumenöl, Kürbiskernöl (14 %), Bergkäse ([Milch]) (10 %), Petersilie, Knoblauch, Meersalz, Zitronensaft, Pfeffer.', all='Milch', je='100 g',
      nw='2.222 kJ / 538 kcal · Fett 52 g (ges. 8,5 g) · Kohlenhydrate 3,5 g (Zucker 1,0 g) · Eiweiß 14 g · Salz 1,6 g',
      halt='Ungeöffnet 8 Monate haltbar. Kühl und dunkel lagern, nach dem Öffnen gekühlt binnen 10 Tagen verbrauchen.', preis='€ 6,50', vp='Schraubglas mit Deckelsiegel', akz='Kräutergrün'),
 dict(slug='kernkrokant', name='Kürbiskern-Krokant', kurz='Kürbiskern-Krokant', sub='in Butterkaramell gebrannt', acc='#B5651D', acct='#9A5314', drop=CREME, icon='krokant',
      desc=['Ganze Kürbiskerne in goldbraunem Karamell,', 'mit Honig gebrannt und knusprig gebrochen.'], inhalt='150 g', seals=['herkunft'],
      zut='Kürbiskerne (50 %), Zucker, [Butter] ([Milch]), Blütenhonig, Salz. Kann Spuren von Schalenfrüchten enthalten.', all='Milch', je='100 g',
      nw='2.107 kJ / 504 kcal · Fett 28 g (ges. 7,5 g) · Kohlenhydrate 45 g (Zucker 43 g) · Eiweiß 18 g · Salz 0,3 g',
      halt='6 Monate haltbar. Trocken und vor Wärme geschützt lagern.', preis='€ 4,90', vp='Faltschachtel mit Sichtfenster', akz='Karamell'),
 dict(slug='kuerbis-chutney', name='Kürbis-Chutney', kurz='Kürbis-Chutney (Bio)', sub='Bio · mit Apfel & Ingwer', acc='#D0692A', acct='#B4551A', drop=CREME, icon='kuerbis',
      desc=['Fruchtig-würzig aus Hokkaido-Kürbis und Äpfeln,', 'langsam im Kessel eingekocht.'], inhalt='200 g', seals=['bio'],
      zut='Kürbis* (48 %), Äpfel*, Zwiebeln*, Rohrzucker*, Apfelessig*, Ingwer*, [Senf]körner*, Salz, Chili*. *aus biologischer Landwirtschaft.', all='Senf', je='100 g',
      nw='506 kJ / 119 kcal · Fett 0,4 g (ges. 0,1 g) · Kohlenhydrate 28 g (Zucker 25 g) · Eiweiß 0,9 g · Salz 0,8 g',
      halt='Ungeöffnet 12 Monate haltbar. Kühl und dunkel lagern, nach dem Öffnen gekühlt binnen 3 Wochen verbrauchen.', preis='€ 5,40', vp='Schraubglas mit Stoffhäubchen', akz='Kürbisorange'),
]
def icon(kind, col):
    a = f'<g fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
    if kind == 'tropfen': return a + '<path d="M0 -16C6 -7 11.5 0 11.5 6A11.5 11.5 0 0 1 -11.5 6C-11.5 0 -6 -7 0 -16Z"/><path d="M-5.5 6.5A5.5 5.5 0 0 0 0 12"/></g>'
    if kind == 'kern': return kerne3(col)
    if kind == 'moerser': return a + '<path d="M-17 -3H17C17 8 9 14 0 14C-9 14 -17 8 -17 -3Z"/><path d="M5 -3L17 -16"/><path d="M-8 14H8"/></g>'
    if kind == 'krokant': return a + '<path d="M-19 -5L-6 -14L15 -10L20 5L3 14L-15 10Z"/><path d="M-7 -5L-2 3M6 -4L10 4M-9 5L-5 8"/></g>'
    if kind == 'kuerbis': return a + '<ellipse cx="-9" cy="2" rx="9" ry="11"/><ellipse cx="9" cy="2" rx="9" ry="11"/><ellipse cx="0" cy="2" rx="6.5" ry="12"/><path d="M0 -10C0 -15 2 -18 6 -18"/></g>'
FW, FH, HH = 440, 380, 100
def front(p, header=True):
    """Schauseite 440x380."""
    o = ''; ink = CREME
    if header: o += f'<rect width="{FW}" height="{HH}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate(220,40) scale(.305)">{signet(ink, p["acc"], p["drop"])}</g>'
    o += T(220, 88, 'KERNHOF SULMTAL', 'SourceSans3', 700, 11.5, ink, ls=3.4)
    o += T(220, 163, p['name'], 'Fraunces', 600, 47, BROWN, maxw=396)
    o += T(220, 201, p['sub'], 'Caveat', 700, 30, p['acct'])
    o += f'<path d="M62 229H176M264 229H378" stroke="{GOLDD}" stroke-width="1.3"/><g transform="translate(220,229)">{icon(p["icon"], p["acct"])}</g>'
    o += T(220, 268, p['desc'][0], 'Fraunces-Italic', 400, 15.5, BROWNW, maxw=400) + T(220, 289, p['desc'][1], 'Fraunces-Italic', 400, 15.5, BROWNW, maxw=400)
    wd = tpath('Fraunces', 600, 20, p['inhalt'])[0] + 44
    o += f'<rect x="{n1(220-wd/2)}" y="311" width="{n1(wd)}" height="36" rx="18" fill="none" stroke="{BROWN}" stroke-width="1.6"/>' + T(220, 336, p['inhalt'], 'Fraunces', 600, 20, BROWN)
    return o
LW = 1200
def etikett(p):
    ink = CREME
    o = f'<rect width="{LW}" height="{FH}" fill="{PAPIER}"/><rect width="{LW}" height="{HH}" fill="{p["acc"]}"/><rect y="{FH-12}" width="{LW}" height="12" fill="{p["acc"]}"/>'
    o += f'<path d="M380 {HH+14}V{FH-26}M820 {HH+14}V{FH-26}" stroke="#CDBE9F" stroke-width="1.2" stroke-dasharray="2 5"/>'
    o += T(190, 46, 'Dunkelgrün. Nussig.', 'Caveat', 700, 27, ink) + T(190, 78, 'Echt steirisch.', 'Caveat', 700, 27, ink)
    n = len(p['seals'])
    for i, k in enumerate(p['seals']):
        o += f'<g transform="translate({190 + (i - (n-1)/2)*156},212) scale(.455)">{siegel(k)}</g>'
    o += T(190, 317, 'Familienbetrieb mit eigener Ölmühle · seit 1924', 'Fraunces-Italic', 400, 14.5, BROWNW)
    o += T(190, 341, 'HERKUNFT: STEIERMARK, ÖSTERREICH', 'SourceSans3', 700, 10, GOLDD, ls=2.2)
    o += f'<g transform="translate(380,0)">{front(p, header=False)}</g>'
    o += T(1010, 62, 'Was drin ist', 'Caveat', 700, 32, ink)
    x = 850
    def block(size):
        lh = size * 1.3; y = 127; b = ''
        b += T(x, y, 'ZUTATEN', 'SourceSans3', 700, 9.5, GOLDD, 's', ls=2.2); y += lh + 1
        r, y = rich(x, y, 322, p['zut'], size, lh); b += r
        if p['all']:
            r, y = rich(x, y, 322, 'Enthält: [' + p['all'] + '].', size, lh); b += r
        y += 6
        b += T(x, y, f'NÄHRWERTE JE {p["je"].upper()}', 'SourceSans3', 700, 9.5, GOLDD, 's', ls=2.2); y += lh + 1
        r, y = rich(x, y, 322, p['nw'], size, lh); b += r; y += 6
        b += T(x, y, 'HALTBARKEIT & LAGERUNG', 'SourceSans3', 700, 9.5, GOLDD, 's', ls=2.2); y += lh + 1
        r, y = rich(x, y, 322, p['halt'] + f' Inhalt: {p["inhalt"]}.', size, lh); b += r
        return b, y - lh
    size = 12.5
    while True:
        b, yend = block(size)
        if yend <= 303 or size < 9: break
        size -= .25
    o += b
    o += f'<path d="M850 314H1172" stroke="#CDBE9F" stroke-width="1.2"/>'
    o += T(x, 333, 'Kernhof Sulmtal · Mühlweg 7 · 8443 Gleinstätten', 'SourceSans3', 700, 12.5, BROWN, 's')
    o += T(x, 350, 'Hergestellt in der Steiermark, Österreich', 'SourceSans3', 400, 12, BROWNW, 's')
    o += f'<rect x=".5" y=".5" width="{LW-1}" height="{FH-1}" fill="none" stroke="#D5C7A9"/>'
    return svg(f'0 0 {LW} {FH}', o, f'Etikett {p["kurz"]} – Kernhof Sulmtal')

# ---------- Verpackungen ----------
KRAFT = dict(b='#D4B585', l='#E2C89E', d='#B59163', dd='#9A784C', inn='#8E6D44')
def cyl(id_, a=.24):
    return (f'<linearGradient id="{id_}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#1A140E" stop-opacity="{a}"/><stop offset=".1" stop-color="#1A140E" stop-opacity="{a*.25}"/>'
            f'<stop offset=".22" stop-color="#FFFFFF" stop-opacity=".12"/><stop offset=".36" stop-color="#FFFFFF" stop-opacity="0"/><stop offset=".86" stop-color="#1A140E" stop-opacity="{a*.2}"/><stop offset="1" stop-color="#1A140E" stop-opacity="{a*1.1}"/></linearGradient>')
def lgrad(id_, stops, vert=False):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{0 if vert else 1}" y2="{1 if vert else 0}">' + ''.join(f'<stop offset="{a}" stop-color="{c}"/>' for a, c in stops) + '</linearGradient>'
def label(p, cx, y, s, u, shade=None, rx=5):
    pw, ph = FW * s, FH * s; lx = cx - pw / 2
    o = f'<rect x="{n1(lx+2)}" y="{n1(y+4)}" width="{n1(pw)}" height="{n1(ph)}" rx="{rx}" fill="#1A140E" opacity=".22"/>'
    o += f'<clipPath id="{u}lc"><rect x="{n1(lx)}" y="{n1(y)}" width="{n1(pw)}" height="{n1(ph)}" rx="{rx}"/></clipPath>'
    o += f'<g clip-path="url(#{u}lc)"><rect x="{n1(lx)}" y="{n1(y)}" width="{n1(pw)}" height="{n1(ph)}" fill="{PAPIER}"/><g transform="translate({n1(lx)},{n1(y)}) scale({s})">{front(p)}<rect y="{FH-12}" width="{FW}" height="12" fill="{p["acc"]}"/></g>'
    if shade: o += f'<rect x="{n1(lx)}" y="{n1(y)}" width="{n1(pw)}" height="{n1(ph)}" fill="url(#{shade})"/>'
    return o + '</g>'
def sticker(kind, x, y, d, rot):
    return f'<g transform="translate({x},{y}) rotate({rot})"><circle r="{d/2+2}" cy="2" fill="#1A140E" opacity=".2"/><g transform="scale({d/300})">{siegel(kind)}</g></g>'

def flasche(p):
    u = 'fl'
    defs = schatten(u + 's') + cyl(u + 'y', .2)
    defs += lgrad(u + 'g', [(0, '#0C120A'), (.1, '#1D2A1A'), (.24, '#3A5034'), (.4, '#1F2C1C'), (.8, '#131C11'), (1, '#090D08')])
    defs += lgrad(u + 'k', [(0, '#8F5A10'), (.2, '#D4912F'), (.36, '#EDB95E'), (.55, '#D4912F'), (1, '#8A5510')])
    body = 'M364 120L364 214C364 266 256 280 256 362L256 724Q256 754 286 754L514 754Q544 754 544 724L544 362C544 280 436 266 436 214L436 120Z'
    defs += f'<clipPath id="{u}c"><path d="{body}"/></clipPath>'
    o = f'<ellipse cx="400" cy="754" rx="215" ry="17" fill="url(#{u}s)"/>'
    o += f'<path d="{body}" fill="url(#{u}g)"/>'
    o += f'<g clip-path="url(#{u}c)"><path d="M256 716H544V760H256Z" fill="#000" opacity=".28"/><path d="M256 706H544" stroke="#5E7A55" stroke-width="1.5" opacity=".35"/>'
    o += f'<path d="M382 224C374 272 286 292 280 366L280 404" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".16"/>'
    o += f'<path d="M424 236C440 274 520 296 526 366" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".08"/>'
    o += f'<rect x="273" y="384" width="13" height="322" rx="6.5" fill="#fff" opacity=".13"/><rect x="524" y="384" width="5" height="322" rx="2.5" fill="#fff" opacity=".08"/></g>'
    o += f'<rect x="375" y="152" width="8" height="62" rx="4" fill="#fff" opacity=".16"/>'
    # Kapsel
    o += f'<rect x="354" y="42" width="92" height="112" rx="9" fill="url(#{u}k)"/><path d="M354 68H446" stroke="#8A5510" stroke-width="1.6" opacity=".7"/>'
    o += f'<rect x="354" y="124" width="92" height="16" fill="{GREEN}"/><path d="M354 124H446M354 140H446" stroke="#F1CC86" stroke-width="1.2"/>'
    o += f'<g transform="translate(400,96) scale(.19)">{signet(GREEN, "#E3A94B", "#F6EFE2")}</g>'
    # Etikett
    o += label(p, 400, 432, .62, u, u + 'y', rx=4)
    # Halsanhaenger
    o += f'<path d="M364 190Q400 207 436 190" fill="none" stroke="#C9A66B" stroke-width="3.6" stroke-linecap="round"/><path d="M364 190Q400 207 436 190" fill="none" stroke="#8E6D44" stroke-width="1" stroke-dasharray="3 4" opacity=".7"/>'
    o += f'<path d="M434 192C452 206 486 222 508 252" fill="none" stroke="#C9A66B" stroke-width="2.6" stroke-linecap="round"/><path d="M430 196C446 222 482 236 506 256" fill="none" stroke="#B8935A" stroke-width="2.2" stroke-linecap="round"/>'
    t = f'<path d="M-36 -16L36 -16L56 6L56 150L-56 150L-56 6Z" transform="translate(3,4)" fill="#1A140E" opacity=".28"/>'
    t += f'<path d="M-36 -16L36 -16L56 6L56 150L-56 150L-56 6Z" fill="{PAPIER}" stroke="#D5C7A9" stroke-width="1"/>'
    t += f'<path d="M-49 9L-33 -9L33 -9L49 9L49 143L-49 143Z" fill="none" stroke="{GOLDD}" stroke-width="1.1"/>'
    t += f'<circle r="7.5" fill="{GOLD}"/><circle r="4" fill="#1D2A1A"/>'
    t += T(0, 38, 'Frisch aus', 'Caveat', 700, 21, GOLDD) + T(0, 64, 'eigener', 'Fraunces-Italic', 600, 23, GREEN) + T(0, 90, 'Presse', 'Fraunces-Italic', 600, 23, GREEN)
    t += f'<g transform="translate(0,114) scale(.62)"><path d="{DROP}" fill="{GOLD}"/></g>'
    t += T(0, 137, 'SEIT 1924', 'SourceSans3', 700, 8.5, BROWNW, ls=2.4)
    o += f'<g transform="translate(508,256) rotate(-9)">{t}</g>'
    return svg('0 0 800 800', o, f'{p["name"]} 0,5 l in der dunklen Glasflasche mit Halsanhänger – Kernhof Sulmtal', defs)

def beutel(p):
    rnd = random.Random(21); u = 'be'; k = KRAFT
    defs = schatten(u + 's') + lgrad(u + 'k', [(0, k['d']), (.07, k['b']), (.45, k['l']), (.93, k['b']), (1, k['d'])])
    defs += lgrad(u + 'h', [(0, GREEND), (.08, GREEN), (.45, '#3B5A36'), (.92, GREEN), (1, GREEND)])
    shape = 'M168 44L632 44L650 716Q651 752 616 752L184 752Q149 752 150 716Z'
    wx, wy, ww, wh = 214, 478, 372, 188
    defs += f'<clipPath id="{u}c"><path d="{shape}"/></clipPath><clipPath id="{u}w"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="{wh/2}"/></clipPath>'
    o = f'<ellipse cx="400" cy="754" rx="300" ry="18" fill="url(#{u}s)"/>'
    o += f'<path d="{shape}" fill="url(#{u}k)"/><g clip-path="url(#{u}c)">'
    o += f'<rect x="140" y="44" width="520" height="62" fill="url(#{u}h)"/>'
    for yy in (52, 59, 66): o += f'<path d="M150 {yy}H650" stroke="#fff" stroke-width="1" opacity=".1"/>'
    o += f'<path d="M150 106H650" stroke="{GOLD}" stroke-width="2.5"/><path d="M150 122H650M150 127H650" stroke="{k["dd"]}" stroke-width="1.1" opacity=".55"/>'
    o += f'<path d="M140 694Q400 742 660 694L660 760L140 760Z" fill="{k["d"]}" opacity=".55"/><path d="M150 694Q400 742 650 694" fill="none" stroke="{k["dd"]}" stroke-width="1.5" opacity=".8"/>'
    o += f'<path d="M176 140C170 300 166 520 164 690" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".14"/></g>'
    o += T(400, 84, 'KERNHOF SULMTAL · ÖLMÜHLE SEIT 1924', 'SourceSans3', 700, 12, CREME, ls=3.6)
    o += f'<circle cx="400" cy="1" r="0" fill="none"/>'
    # Fenster
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="{wh/2}" fill="#2B3619"/><g clip-path="url(#{u}w)">'
    pts = []
    for layer, (cnt, dark) in enumerate(((150, True), (150, False))):
        for _ in range(cnt):
            x, y = rnd.uniform(wx - 5, wx + ww + 5), rnd.uniform(wy - 5, wy + wh + 5)
            f = rnd.choice(['#3F5227', '#465B2B', '#39491F']) if dark else rnd.choice(['#566D33', '#627A3A', '#4E6430', '#6C8440'])
            o += kern(x, y, rnd.randint(0, 180), rnd.uniform(1.45, 1.75), f, '#222D14', '#93A862' if not dark else '#6F8246')
    for _ in range(70):
        x, y = rnd.uniform(wx, wx + ww), rnd.uniform(wy, wy + wh)
        o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{rnd.choice([1.1,1.4,1.7])}" fill="#FBF7EE" opacity=".8"/>'
    o += f'<path d="M{wx} {wy}L{wx+120} {wy}L{wx+10} {wy+wh}L{wx} {wy+wh}Z" fill="#fff" opacity=".13"/><path d="M{wx+190} {wy}L{wx+232} {wy}L{wx+122} {wy+wh}L{wx+80} {wy+wh}Z" fill="#fff" opacity=".09"/></g>'
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="{wh/2}" fill="none" stroke="{k["dd"]}" stroke-width="3"/><rect x="{wx-4}" y="{wy-4}" width="{ww+8}" height="{wh+8}" rx="{wh/2+4}" fill="none" stroke="{k["l"]}" stroke-width="2" opacity=".8"/>'
    o += label(p, 400, 144, .82, u, None, rx=6)
    o += sticker('bio', 586, 150, 112, 12)
    for xx in (178, 622): o += f'<g transform="translate({xx},572)">{kerne3(k["dd"], .8)}</g>'
    return svg('0 0 800 800', o, f'{p["kurz"]} 200 g im Standbodenbeutel mit Sichtfenster – Kernhof Sulmtal', defs)

def glas(u, x0, x1, yt, yb, fill, inhalt):
    """Schraubglas-Koerper: Glas, Inhalt (ab Fuellhoehe), Glanz. Liefert (defs, svg)."""
    gp = f'M{x0+26} {yt}C{x0+26} {yt+30} {x0} {yt+26} {x0} {yt+70}L{x0} {yb-40}Q{x0} {yb} {x0+40} {yb}L{x1-40} {yb}Q{x1} {yb} {x1} {yb-40}L{x1} {yt+70}C{x1} {yt+26} {x1-26} {yt+30} {x1-26} {yt}Z'
    defs = f'<clipPath id="{u}g"><path d="{gp}"/></clipPath>' + cyl(u + 'y', .26)
    o = f'<path d="{gp}" fill="#E4EBE0"/><g clip-path="url(#{u}g)">'
    o += f'<rect x="{x0}" y="{fill}" width="{x1-x0}" height="{yb-fill}" fill="url(#{u}i)"/>' + inhalt
    o += f'<rect x="{x0}" y="{yt}" width="{x1-x0}" height="{yb-yt}" fill="url(#{u}y)"/>'
    o += f'<rect x="{x0}" y="{yb-13}" width="{x1-x0}" height="13" fill="#fff" opacity=".28"/>'
    o += f'<rect x="{x0+17}" y="{yt+84}" width="13" height="{yb-yt-150}" rx="6.5" fill="#fff" opacity=".32"/><rect x="{x1-24}" y="{yt+84}" width="5" height="{yb-yt-150}" rx="2.5" fill="#fff" opacity=".2"/>'
    o += f'<path d="M{x0+34} {yt+18}C{x0+30} {yt+38} {x0+16} {yt+44} {x0+14} {yt+70}" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".35"/></g>'
    o += f'<path d="{gp}" fill="none" stroke="#AEBBA8" stroke-width="3.5"/>'
    return defs, o

def pestoglas(p):
    rnd = random.Random(5); u = 'pe'; x0, x1, yt, yb = 172, 628, 122, 756; fill = 162
    defs = schatten(u + 's') + lgrad(u + 'i', [(0, '#7F8E30'), (1, '#5A6820')], True)
    defs += lgrad(u + 'd', [(0, '#16230F'), (.1, GREEN), (.3, '#46683F'), (.5, GREEN), (.9, GREEND), (1, '#121C0D')])
    inh = ''
    for _ in range(520):
        x, y = rnd.uniform(x0, x1), rnd.uniform(fill + 8, yb)
        if 372 < y < 700 and x0 + 40 < x < x1 - 40: continue
        a = rnd.uniform(3, 9)
        inh += f'<ellipse cx="{n1(x)}" cy="{n1(y)}" rx="{n1(a)}" ry="{n1(a*rnd.uniform(.45,.8))}" transform="rotate({rnd.randint(0,180)} {n1(x)} {n1(y)})" fill="{rnd.choice(["#49591C","#93A23E","#A9B552","#3B4916","#6B7A28","#56661F","#C4CB86"])}" opacity="{rnd.choice([.7,.85,1])}"/>'
    for _ in range(26):
        x, y = rnd.uniform(x0 + 20, x1 - 20), rnd.choice([rnd.uniform(fill + 30, 350), rnd.uniform(712, yb - 14)])
        inh += kern(x, y, rnd.randint(0, 180), rnd.uniform(1.0, 1.3), '#4A5E2A', '#2A3616', '#8FA35A', False)
    inh += f'<path d="M{x0} {fill}H{x1}V{fill+20}Q400 {fill+34} {x0} {fill+20}Z" fill="#2F3B12" opacity=".9"/><path d="M{x0} {fill+2}H{x1}" stroke="#AEBB58" stroke-width="2.5" opacity=".7"/>'
    gd, g = glas(u, x0, x1, yt, yb, fill, inh); defs += gd
    o = f'<ellipse cx="400" cy="758" rx="290" ry="18" fill="url(#{u}s)"/>' + g
    # Deckel
    o += f'<rect x="184" y="44" width="432" height="92" rx="12" fill="url(#{u}d)"/><path d="M184 62H616" stroke="#fff" stroke-width="1.2" opacity=".14"/><path d="M186 120H614" stroke="{GOLD}" stroke-width="3"/><rect x="184" y="126" width="432" height="10" rx="5" fill="#000" opacity=".22"/>'
    for i in range(27):
        xx = 196 + i * 15.7
        o += f'<path d="M{n1(xx)} 74V112" stroke="#000" stroke-width="1.6" opacity=".16"/>'
    # Deckelsiegel
    o += f'<path d="M366 44H434V206L400 226L366 206Z" transform="translate(2,3)" fill="#1A140E" opacity=".22"/><path d="M366 44H434V206L400 226L366 206Z" fill="{PAPIER}"/><path d="M372 44V203L400 219L428 203V44" fill="none" stroke="{GOLDD}" stroke-width="1.1"/>'
    o += f'<g transform="translate(400,180) scale(.52)"><path d="{DROP}" fill="{GOLD}"/></g>'
    o += f'<circle cx="400" cy="94" r="43" fill="#1A140E" opacity=".2" transform="translate(0,3)"/><g transform="translate(400,92) scale(.44)">{signet(PAPIER, p["acc"], GOLD)}</g><circle cx="400" cy="92" r="42.5" fill="none" stroke="{GOLDD}" stroke-width="1.5"/>'
    o += label(p, 400, 366, .9, u, u + 'y')
    o += sticker('eigene-presse', 548, 368, 112, 12)
    return svg('0 0 800 800', o, f'{p["name"]} 140 g im Schraubglas mit Deckelsiegel – Kernhof Sulmtal', defs)

def chutneyglas(p):
    rnd = random.Random(9); u = 'ch'; x0, x1, yt, yb = 188, 612, 150, 756; fill = 190
    defs = schatten(u + 's') + lgrad(u + 'i', [(0, '#E08A32'), (1, '#BC5F1C')], True) + cyl(u + 'z', .3)
    defs += f'<pattern id="{u}p" width="30" height="30" patternUnits="userSpaceOnUse" patternTransform="rotate(8)"><rect width="30" height="30" fill="#FBF3E2"/><rect width="15" height="30" fill="#D0692A" opacity=".55"/><rect width="30" height="15" fill="#D0692A" opacity=".55"/></pattern>'
    inh = ''
    for _ in range(330):
        x, y = rnd.uniform(x0, x1), rnd.uniform(fill + 6, yb)
        if 412 < y < 716 and x0 + 40 < x < x1 - 40: continue
        a = rnd.uniform(9, 22); b = a * rnd.uniform(.6, 1)
        inh += f'<rect x="{n1(x-a/2)}" y="{n1(y-b/2)}" width="{n1(a)}" height="{n1(b)}" rx="{n1(b*.3)}" transform="rotate({rnd.randint(0,180)} {n1(x)} {n1(y)})" fill="{rnd.choice(["#EFA451","#F3B866","#D9742B","#F2CE8C","#C85E1A","#E8923A","#E08A32"])}" opacity="{rnd.choice([.75,.9,1])}"/>'
    for _ in range(120):
        x, y = rnd.uniform(x0, x1), rnd.uniform(fill + 8, yb)
        inh += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{rnd.choice([2.2,2.6,3])}" fill="#F7E2A4" stroke="#C99A3A" stroke-width=".6"/>'
    for _ in range(40):
        x, y = rnd.uniform(x0, x1), rnd.uniform(fill + 8, yb)
        inh += f'<rect x="{n1(x)}" y="{n1(y)}" width="7" height="3" rx="1.5" transform="rotate({rnd.randint(0,180)} {n1(x)} {n1(y)})" fill="#A8322B"/>'
    gd, g = glas(u, x0, x1, yt, yb, fill, inh); defs += gd
    o = f'<ellipse cx="400" cy="758" rx="275" ry="18" fill="url(#{u}s)"/>' + g
    # Stoffhaeubchen: Rock
    n = 11; xa, xb, ye = x0 - 40, x1 + 40, 262
    sk = f'M{x0+10} 166L{x1-10} 166L{xb} {ye-6}'
    w = (xb - xa) / n
    for i in range(n):
        xr = xb - i * w
        sk += f'Q{n1(xr - w/2)} {ye + (16 if i % 2 == 0 else 2)} {n1(xr - w)} {ye - (6 if i < n - 1 else 6)}'
    sk += 'Z'
    defs += f'<clipPath id="{u}k"><path d="{sk}"/></clipPath>'
    o += f'<path d="{sk}" transform="translate(0,7)" fill="#1A140E" opacity=".22"/><path d="{sk}" fill="url(#{u}p)"/><g clip-path="url(#{u}k)">'
    for i in range(n + 1):
        xt = x0 + 10 + (x1 - x0 - 20) * i / n; xe = xa + (xb - xa) * i / n
        o += f'<path d="M{n1(xt)} 166L{n1(xe)} {ye+20}L{n1(xe+w*.45)} {ye+20}Z" fill="#5A2A0C" opacity="{.2 if i % 2 else .09}"/>'
    o += f'<rect x="{xa}" y="166" width="{xb-xa}" height="26" fill="#3A1A08" opacity=".22"/></g>'
    o += f'<path d="{sk}" fill="none" stroke="#B4551A" stroke-width="1.6" opacity=".7"/>'
    # Deckelteil
    top = f'M{x0+8} 170L{x0+4} 96Q{x0+4} 50 {x0+64} 46L{x1-64} 46Q{x1-4} 50 {x1-4} 96L{x1-8} 170Z'
    o += f'<path d="{top}" fill="url(#{u}p)"/><path d="{top}" fill="url(#{u}z)"/><path d="{top}" fill="none" stroke="#B4551A" stroke-width="1.6" opacity=".7"/>'
    o += f'<path d="M{x0+40} 62Q400 50 {x1-40} 62" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".35"/>'
    # Schnur + Masche
    o += f'<rect x="{x0+3}" y="160" width="{x1-x0-6}" height="13" rx="6.5" fill="#C9A66B"/><path d="M{x0+6} 166.5H{x1-6}" stroke="#8E6D44" stroke-width="1.2" stroke-dasharray="5 4" opacity=".8"/>'
    bow = '<path d="M0 0C-22 -26 -56 -22 -52 -2C-49 14 -20 10 0 0Z"/><path d="M0 0C22 -26 56 -22 52 -2C49 14 20 10 0 0Z"/><path d="M-2 2C-10 20 -22 34 -30 46"/><path d="M2 2C10 20 20 32 32 42"/>'
    o += f'<g transform="translate(400,168)"><g fill="none" stroke="#8E6D44" stroke-width="6.5" stroke-linecap="round" opacity=".5" transform="translate(1,3)">{bow}</g><g fill="none" stroke="#D2B079" stroke-width="5" stroke-linecap="round">{bow}</g><circle r="7.5" fill="#C9A66B" stroke="#8E6D44" stroke-width="1.2"/></g>'
    o += label(p, 400, 404, .84, u, u + 'y')
    o += sticker('bio', 536, 408, 108, 12)
    return svg('0 0 800 800', o, f'{p["kurz"]} 200 g im Schraubglas mit Stoffhäubchen – Kernhof Sulmtal', defs)

def schachtel(p):
    rnd = random.Random(13); u = 'kr'; acc = p['acc']
    fx0, fx1, fy0, fy1, dx, dy = 150, 598, 98, 752, 52, 32
    wx, wy, ww, wh = 192, 500, 364, 214
    defs = schatten(u + 's') + lgrad(u + 'c', [(0, '#E6A445'), (.5, '#C97F24'), (1, '#9C5A15')], True)
    defs += lgrad(u + 'r', [(0, '#8C4B12'), (1, '#6E390C')]) + lgrad(u + 't', [(0, '#E9DFCB'), (1, '#D9CCB0')], True)
    defs += f'<clipPath id="{u}w"><rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="34"/></clipPath>'
    defs += f'<linearGradient id="{u}e" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".12" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#1A140E" stop-opacity="0"/><stop offset="1" stop-color="#1A140E" stop-opacity=".1"/></linearGradient>'
    o = f'<ellipse cx="408" cy="754" rx="300" ry="17" fill="url(#{u}s)"/>'
    o += f'<path d="M{fx1} {fy0}L{fx1+dx} {fy0-dy}L{fx1+dx} {fy1-dy}L{fx1} {fy1}Z" fill="url(#{u}r)"/>'
    o += f'<path d="M{fx1} {fy0+100}L{fx1+dx} {fy0+100-dy}L{fx1+dx} {fy1-dy-12}L{fx1} {fy1-12}Z" fill="#D9CCB0"/>'
    o += f'<path d="M{fx0} {fy0}L{fx1} {fy0}L{fx1+dx} {fy0-dy}L{fx0+dx} {fy0-dy}Z" fill="url(#{u}t)"/><path d="M{fx0+26} {fy0-16}L{fx1+26} {fy0-16}" stroke="#BFAE8C" stroke-width="1.2" opacity=".8"/>'
    o += f'<rect x="{fx0}" y="{fy0}" width="{fx1-fx0}" height="{fy1-fy0}" fill="{PAPIER}"/><rect x="{fx0}" y="{fy0}" width="{fx1-fx0}" height="{HH}" fill="{acc}"/><rect x="{fx0}" y="{fy1-12}" width="{fx1-fx0}" height="12" fill="{acc}"/>'
    o += f'<g transform="translate({(fx0+fx1)/2-FW/2},{fy0})">{front(p, header=False)}</g>'
    # Fenster
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="34" fill="#4A2C12"/><g clip-path="url(#{u}w)">'
    cen = []
    for gy in range(4):
        for gx in range(6):
            cen.append((wx + 10 + gx * 70 + rnd.uniform(-14, 14) + (20 if gy % 2 else 0), wy + 8 + gy * 66 + rnd.uniform(-10, 10)))
    rnd.shuffle(cen)
    for cx, cy in cen:
        k = rnd.randint(5, 7); a0 = rnd.uniform(0, 6.28); pts = []
        for i in range(k):
            a = a0 + 6.283 * i / k + rnd.uniform(-.4, .4); r = rnd.uniform(36, 70) if i % 2 else rnd.uniform(52, 74)
            pts.append((cx + r * math.cos(a), cy + r * .86 * math.sin(a)))
        d = 'M' + 'L'.join(f'{n1(x)} {n1(y)}' for x, y in pts) + 'Z'
        o += f'<path d="{d}" transform="translate(3,5)" fill="#2A1606" opacity=".45"/><path d="{d}" fill="url(#{u}c)" stroke="#8A4F12" stroke-width="1.6" stroke-linejoin="round"/>'
        hx = sorted(pts, key=lambda q: q[0] + q[1])[:2]
        o += f'<path d="M{n1(hx[0][0]+5)} {n1(hx[0][1]+6)}L{n1(hx[1][0]+5)} {n1(hx[1][1]+6)}" stroke="#FBE3A8" stroke-width="3.2" stroke-linecap="round" opacity=".75"/>'
        sd = []; t = 0
        while len(sd) < 11 and t < 300:
            t += 1; a = rnd.uniform(0, 6.28); r = 34 * math.sqrt(rnd.random()); q = (cx + r * math.cos(a), cy + r * .82 * math.sin(a))
            if all((q[0]-e[0])**2 + (q[1]-e[1])**2 > 15**2 for e in sd): sd.append(q)
        for x, y in sd:
            o += kern(x, y, rnd.randint(0, 180), rnd.uniform(1.0, 1.2), rnd.choice(['#4F6430', '#5B7135', '#445829']), '#7A440E', '#93A762', False)
        o += f'<path d="{d}" fill="#F6C56A" opacity=".16"/>'
    o += f'<path d="M{wx} {wy}L{wx+130} {wy}L{wx+20} {wy+wh}L{wx} {wy+wh}Z" fill="#fff" opacity=".14"/><path d="M{wx+200} {wy}L{wx+240} {wy}L{wx+130} {wy+wh}L{wx+90} {wy+wh}Z" fill="#fff" opacity=".1"/></g>'
    o += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="34" fill="none" stroke="{GOLDD}" stroke-width="2.5"/><rect x="{wx-6}" y="{wy-6}" width="{ww+12}" height="{wh+12}" rx="40" fill="none" stroke="{acc}" stroke-width="1.2" opacity=".7"/>'
    o += f'<rect x="{fx0}" y="{fy0}" width="{fx1-fx0}" height="{fy1-fy0}" fill="url(#{u}e)"/>'
    o += f'<path d="M{fx0} {fy0}H{fx1}V{fy1}" fill="none" stroke="#fff" stroke-width="1.2" opacity=".35"/>'
    o += sticker('herkunft', 548, 132, 112, 12)
    return svg('0 0 800 800', f'<g transform="translate(0,-9)">{o}</g>', f'{p["name"]} 150 g in der Faltschachtel mit Sichtfenster – Kernhof Sulmtal', defs)

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    assert '<text' not in s and 'font-family' not in s and 'href' not in s
for k, lab in (('bio', 'Siegel Bio – kontrolliert biologisch'), ('herkunft', 'Siegel Geschützte Herkunft – 100 % steirische Kerne'), ('eigene-presse', 'Siegel Aus eigener Presse – Ölmühle seit 1924')):
    write(f'{OUT}/siegel/{k}.svg', svg('0 0 300 300', f'<g transform="translate(150,150)">{siegel(k)}</g>', lab + ' (Kernhof Sulmtal, eigenes Zeichen)'))
FN = dict(zip([p['slug'] for p in P], [flasche, beutel, pestoglas, schachtel, chutneyglas]))
for p in P:
    _n = 0
    write(f'{OUT}/produkte/{p["slug"]}/etikett.svg', etikett(p).replace('geröstet & gesalzen', 'geröstet &amp; gesalzen'))
    _n = 0
    v = FN[p['slug']](p).replace('geröstet & gesalzen', 'geröstet &amp; gesalzen')
    write(f'{OUT}/produkte/{p["slug"]}/verpackung.svg', v)
    print(p['slug'], len(v) // 1024, 'KB')

# ---------- Uebersicht ----------
def esc(t): return t.replace('&', '&amp;')
AKZ = {'kuerbiskernoel': 'Halsanhänger „Frisch aus eigener Presse“', 'kuerbiskerne': 'Bio-Siegel', 'kernpesto': 'Deckelsiegel', 'kernkrokant': 'Sichtfenster', 'kuerbis-chutney': 'Stoffhäubchen, Bio-Siegel'}
karten = ''.join(f'    <div class="karte"><img src="{p["slug"]}/verpackung.svg" alt="{esc(p["kurz"])} – {p["vp"]}"><h3>{esc(p["kurz"])}</h3><p>{p["inhalt"]} · {p["vp"]}</p><p class="preis">{p["preis"]}</p></div>\n' for p in P)
etis = ''.join(f'    <figure><img src="{p["slug"]}/etikett.svg" alt="Etikett {esc(p["kurz"])}"><figcaption>{esc(p["kurz"])} – Akzent {p["akz"]} ({AKZ[p["slug"]]})</figcaption></figure>\n' for p in P)
html = f'''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kernhof Sulmtal – Verpackungen &amp; Etiketten (Übersicht)</title>
<link rel="stylesheet" href="../../../assets/fonts.css">
<link rel="stylesheet" href="../../../assets/brand.css">
<style>
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--creme);color:var(--braun);font-family:var(--f-text);line-height:1.45}}
  main{{max-width:1500px;margin:0 auto;padding:40px 32px 64px}}
  header{{display:flex;align-items:center;gap:24px;margin-bottom:8px}}
  header img{{width:150px;height:auto}}
  h1{{font-family:var(--f-display);font-weight:600;font-size:38px;margin:0;line-height:1.1}}
  .claim{{font-family:var(--f-hand);font-size:26px;color:#A66A14;margin:2px 0 0}}
  h2{{font-family:var(--f-display);font-weight:600;font-size:24px;margin:44px 0 16px;padding-bottom:8px;border-bottom:2px solid #2F4A2B}}
  .reihe{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}}
  .karte{{background:var(--papier);border:1px solid var(--leinen);border-radius:10px;padding:10px 10px 16px;text-align:center}}
  .karte img{{display:block;width:100%;height:auto}}
  .karte h3{{font-family:var(--f-display);font-weight:600;font-size:19px;margin:6px 0 2px}}
  .karte p{{margin:0;font-size:14px;color:var(--braun-weich)}}
  .karte .preis{{font-family:var(--f-display);font-weight:600;font-size:17px;color:var(--braun);margin-top:6px}}
  .etiketten{{display:grid;grid-template-columns:1fr;gap:20px}}
  .etiketten figure{{margin:0}}
  .etiketten img{{display:block;width:100%;height:auto;box-shadow:0 2px 10px rgba(46,33,24,.12)}}
  figcaption{{font-size:14px;color:var(--braun-weich);margin-top:6px}}
  .siegel{{display:flex;gap:40px;flex-wrap:wrap;align-items:flex-start}}
  .siegel figure{{margin:0;width:190px;text-align:center}}
  .siegel img{{width:170px;height:170px}}
  .hinweis{{font-size:13px;color:var(--braun-weich);margin-top:36px}}
  @media (max-width:1000px){{.reihe{{grid-template-columns:repeat(2,1fr)}}}}
  @media print{{body{{background:#fff}}.karte{{break-inside:avoid}}.etiketten figure{{break-inside:avoid}}}}
</style>
</head>
<body>
<main>
  <header>
    <img src="../logo.svg" alt="Kernhof Sulmtal – Kürbiskernöl aus eigener Presse">
    <div>
      <h1>Verpackungen &amp; Etiketten</h1>
      <p class="claim">Dunkelgrün. Nussig. Echt steirisch.</p>
    </div>
  </header>

  <h2>Die fünf Produkte in ihrer Verpackung</h2>
  <div class="reihe">
{karten}  </div>

  <h2>Etiketten (flach)</h2>
  <div class="etiketten">
{etis}  </div>

  <h2>Unsere eigenen Siegel</h2>
  <div class="siegel">
    <figure><img src="../siegel/herkunft.svg" alt="Siegel Geschützte Herkunft"><figcaption>Geschützte Herkunft – 100 % steirische Kerne (Kernöl, Kerne, Pesto, Krokant)</figcaption></figure>
    <figure><img src="../siegel/eigene-presse.svg" alt="Siegel Aus eigener Presse"><figcaption>Aus eigener Presse – Ölmühle seit 1924 (Kernöl und Pesto)</figcaption></figure>
    <figure><img src="../siegel/bio.svg" alt="Siegel Bio"><figcaption>Bio – kontrolliert biologisch (nur Kürbiskerne und Kürbis-Chutney)</figcaption></figure>
  </div>

  <p class="hinweis">Schulprojekt „Z'sammkommen“: Kernhof Sulmtal, alle Produkte und alle Siegel sind frei erfunden und keine echten Gütezeichen.</p>
</main>
</body>
</html>
'''
open(f'{OUT}/produkte/uebersicht.html', 'w', encoding='utf-8').write(html)
