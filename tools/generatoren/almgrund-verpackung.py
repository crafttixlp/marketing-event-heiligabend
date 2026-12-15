#!/usr/bin/env python3
# Generator: Siegel, Etiketten, Verpackungen Almgrund Hofkäserei & Selcherei
import os, math, random
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT = '/home/claude/marketing-event-heiligabend'
OUT = ROOT + '/site/firmen/almgrund'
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


# ====================== ALMGRUND ======================
HOLZ, HOLZD, KAESE, KAESED = '#6B4428', '#4E3019', '#E3B23C', '#A87A14'
GRUEN = '#4A6238'
LINE = '#CDBE9F'
def svg(vb, body, label, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">\n<title>{label}</title>\n' + (f'<defs>{defs}</defs>\n' if defs else '') + body + '\n</svg>\n'
def schatten(id_):
    return f'<radialGradient id="{id_}"><stop offset="0" stop-color="#2E2118" stop-opacity=".34"/><stop offset=".6" stop-color="#2E2118" stop-opacity=".16"/><stop offset="1" stop-color="#2E2118" stop-opacity="0"/></radialGradient>'
def lg(id_, stops, horiz=False):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a is not None else '') + '/>' for o, c, a in [(t + (None,))[:3] for t in stops])
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{1 if horiz else 0}" y2="{0 if horiz else 1}">{s}</linearGradient>'
def P_(pts): return ' '.join(f'{n1(x)} {n1(y)}' for x, y in pts)
def smooth(pts, first='M'):
    d = f'{first}{n1(pts[0][0])} {n1(pts[0][1])}'
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    a = m(pts[0], pts[1]); d += f'L{n1(a[0])} {n1(a[1])}'
    for i in range(1, len(pts) - 1):
        b = m(pts[i], pts[i + 1]); d += f'Q{n1(pts[i][0])} {n1(pts[i][1])} {n1(b[0])} {n1(b[1])}'
    return d + f'L{n1(pts[-1][0])} {n1(pts[-1][1])}'
def blob(rnd, x, y, r, n=7, j=.28, sy=1.0):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-.2, .2); q = r * (1 + rnd.uniform(-j, j))
        pts.append((x + q * math.cos(a), y + q * math.sin(a) * sy))
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    s = m(pts[-1], pts[0]); d = f'M{n1(s[0])} {n1(s[1])}'
    for i in range(n):
        b = m(pts[i], pts[(i + 1) % n]); d += f'Q{n1(pts[i][0])} {n1(pts[i][1])} {n1(b[0])} {n1(b[1])}'
    return d + 'Z'

# ---------- Markenbausteine ----------
def signet(ink, bg, cheese=KAESE):
    """Negativ-Signet (Raute, Kaeselaib als Sonne, Berge, Hof) nach logo-negativ.svg; 200x200 um 0,0."""
    o = f'<polygon points="100,8 192,100 100,192 8,100" fill="none" stroke="{ink}" stroke-width="7" stroke-linejoin="round"/>'
    o += f'<polygon points="100,20.5 179.5,100 100,179.5 20.5,100" fill="none" stroke="{ink}" stroke-width="2.8" stroke-linejoin="round"/>'
    o += f'<path d="M98,73 L117.5,65.1 A21,21 0 1 1 102.4,52.5 Z M102.2,68.0 L106.5,47.5 A21,21 0 0 1 121.6,60.2 Z" fill="{cheese}" stroke="{cheese}" stroke-width="1.6" stroke-linejoin="round"/>'
    o += f'<circle cx="88" cy="70" r="4" fill="{bg}"/><circle cx="98" cy="86" r="3" fill="{bg}"/><circle cx="110" cy="80" r="2.4" fill="{bg}"/>'
    o += f'<path d="M40.4,109.9 L68,91 L95,117 L129,80 L159.2,110.2 L100,169.5 Z" fill="{ink}"/>'
    o += f'<path d="M129,80 L135,101 L126,110 L135.7,133.8 L159.2,110.2Z M68,91 L73,107 L67,115 L80,133 L95,117Z" fill="{bg}" opacity=".36"/>'
    o += f'<path d="M85,146 L100,134 L115,146 L111.5,146 L111.5,157 L88.5,157 L88.5,146Z" fill="{bg}"/><path d="M97,157 V149.5 H103 V157Z" fill="{ink}"/>'
    return f'<g transform="translate(-100,-100)">{o}</g>'
def raute(fill, s=1):
    return f'<g transform="scale({s})"><path d="M0 -9L9 0L0 9L-9 0Z" fill="none" stroke="{fill}" stroke-width="1.8" stroke-linejoin="round"/><path d="M0 -3.4L3.4 0L0 3.4L-3.4 0Z" fill="{fill}"/></g>'
def blume(fill, s=1):
    p = ''.join(f'<ellipse cy="-7.5" rx="3.3" ry="5.2" transform="rotate({a})"/>' for a in range(0, 360, 72))
    return f'<g fill="{fill}" transform="scale({s})">{p}<circle r="2.4"/></g>'

# ---------- Siegel (Radius 150 um 0,0) ----------
def siegel(kind):
    if kind == 'heumilch':
        c = KAESED; N = 40; R = 144; d = ''
        for i in range(N):
            a0 = 2 * math.pi * i / N; a1 = 2 * math.pi * (i + 1) / N
            x0, y0 = R * math.cos(a0), R * math.sin(a0); x1, y1 = R * math.cos(a1), R * math.sin(a1)
            d += ('M%s %s' % (n1(x0), n1(y0)) if i == 0 else '') + 'A12 12 0 0 1 %s %s' % (n1(x1), n1(y1))
        o = f'<path d="{d}Z" fill="{PAPIER}" stroke="{c}" stroke-width="4"/>'
        o += f'<circle r="129" fill="none" stroke="{c}" stroke-width="1.6"/><circle r="87" fill="{KAESE}" opacity=".2"/><circle r="87" fill="none" stroke="{c}" stroke-width="1.6"/>'
        o += arc('VON DER EIGENEN ALM', 101, size=15.5, ls=3.4, fill=c)
        o += arc('OHNE SILAGE · SEIT 1987', 112.5, size=15.5, ls=3.2, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*107.5},10)">{blume(c, .78)}</g>'
        # Milchkanne mit Graesern
        o += f'<g transform="translate(0,-45)" fill="none" stroke="{HOLZ}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 24V2C-12 -5 -6.5 -7 -6.5 -13V-17H6.5V-13C6.5 -7 12 -5 12 2V24Z" fill="{PAPIER}"/><path d="M-8.5 -17H8.5M-12 9H12"/><path d="M-6.5 -13C-15 -13 -17 -4 -12 2M6.5 -13C15 -13 17 -4 12 2" stroke-width="2"/>'
        o += f'<path d="M-23 24C-24 15 -27 10 -31 6M-21 24C-20 14 -19 9 -16.5 5M23 24C24 15 27 10 31 6M21 24C20 14 19 9 16.5 5M-36 24H36" stroke="{c}" stroke-width="2.2"/></g>'
        o += T(0, 16, 'Heumilch', 'Fraunces-Italic', 600, 31, BROWN) + T(0, 45, 'aus Gras & Heu', 'Caveat', 700, 22, HOLZ)
        o += f'<path d="M-30 58H30" stroke="{c}" stroke-width="1.6"/>'
        return o
    if kind == 'buchenholz':
        c = HOLZD
        o = f'<circle r="146" fill="{PAPIER}" stroke="{c}" stroke-width="5"/><circle r="135.5" fill="none" stroke="{c}" stroke-width="1.5"/>'
        o += arc('ÜBER BUCHENHOLZ GESELCHT', 104, size=15, ls=2.8, fill=c)
        o += arc('ALMGRUND SELCHEREI', 115.5, size=15, ls=2.8, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*110},22)">{raute(HOLZ, .75)}</g>'
        o += f'<circle r="92" fill="{c}"/><circle r="85" fill="none" stroke="{KAESE}" stroke-width="1.4"/>'
        # Scheite mit Rauch
        o += f'<g transform="translate(0,-40)" fill="none" stroke="{KAESE}" stroke-width="2.6" stroke-linecap="round"><path d="M-9 4C-15 -3 -3 -8 -9 -16C-13 -21 -9 -25 -7 -27M1 3C-5 -5 7 -10 1 -19C-2 -24 1 -28 3 -31M11 4C5 -3 17 -8 11 -16C8 -20 10 -23 12 -25"/>'
        o += f'<g fill="{KAESE}" stroke="{c}" stroke-width="2"><rect x="-25" y="9" width="50" height="10.5" rx="5.2" transform="rotate(14 0 14)"/><rect x="-25" y="9" width="50" height="10.5" rx="5.2" transform="rotate(-14 0 14)"/></g></g>'
        o += T(0, 13, 'Über Buchenholz', 'Caveat', 700, 26, CREME) + T(0, 45, 'geselcht', 'Fraunces', 600, 31, CREME)
        o += T(0, 66, 'KALT · LANGSAM', 'SourceSans3', 700, 9.5, KAESE, ls=3)
        return o
    if kind == 'bio':
        c = GRUEN
        o = f'<circle r="146" fill="{c}"/><circle r="137" fill="none" stroke="{CREME}" stroke-width="1.5"/>'
        o += arc('KONTROLLIERT BIOLOGISCH', 104, size=15.5, ls=3, fill=CREME)
        o += arc('AUS BIO-LANDWIRTSCHAFT', 115.5, size=15.5, ls=3, fill=CREME, bottom=True)
        for sg in (-1, 1): o += f'<circle cx="{sg*110}" cy="8" r="3.2" fill="{CREME}"/>'
        o += f'<circle r="90" fill="{PAPIER}"/><circle r="83" fill="none" stroke="{c}" stroke-width="1.4"/>'
        # Berg mit Blatt
        o += f'<g transform="translate(0,-36)" fill="{c}"><path d="M-30 14L-9 -12L1 0L11 -10L30 14Z"/><path d="M-9 -12L-4 -1L-10 3L-2 14H-30Z" fill="{PAPIER}" opacity=".3"/><path d="M11 -15C12 -26 21 -31 30 -30C30 -21 23 -14 11 -15Z"/></g>'
        o += T(0, 34, 'BIO', 'Fraunces', 700, 56, c, ls=2)
        o += T(0, 56, 'von der Alm bis zum Laib', 'Caveat', 700, 14.5, BROWN)
        return o
SIEGEL = {'bio': ('Siegel Bio – kontrolliert biologisch', 'Bio – kontrolliert biologisch (nur Bergkäse)'),
          'heumilch': ('Siegel Heumilch von der eigenen Alm', 'Heumilch von der eigenen Alm (Bergkäse, Steirerkas)'),
          'buchenholz': ('Siegel Über Buchenholz geselcht', 'Über Buchenholz geselcht (Bauernspeck, Hirschsalami)')}

# ---------- Produkte ----------
P = [
 dict(slug='bergkaese', name='Bergkäse', sub='6 Monate gereift · Bio', acc=KAESE, acct=KAESED, ink=BROWN, icon='kaese',
      desc=['Würziger Hartkäse aus Bio-Heumilch,', 'im Felsenkeller auf Fichtenholz gereift.'], inhalt='250 g', seals=['bio', 'heumilch'], sticker='bio',
      zut='[Heumilch]* (Rohmilch, Kuh), Speisesalz, Lab, Milchsäurekulturen. *aus biologischer Landwirtschaft. Mind. 45 % Fett i. Tr. Rinde nicht zum Verzehr geeignet.',
      all='Enthält: [Milch].', lager='Gekühlt bei +2 bis +6 °C im Wachspapier lagern. 6 Wochen haltbar.',
      kurz='250 g · Käsekeil in Wachspapier mit Banderole', preis='€ 7,90', titel='Bergkäse, 6 Monate gereift (Bio)', farbe='Käsegelb',
      alt='Bergkäse-Keil in Wachspapier mit Banderole'),
 dict(slug='steirerkas', name='Steirerkas', sub='bröselig & würzig', acc='#6E7F4A', acct='#55653A', ink=CREME, icon='kas',
      desc=['Steirischer Sauermilchkäse aus Heumilch-', 'Topfen: kräftig, würzig, von Natur aus mager.'], inhalt='200 g', seals=['heumilch'], sticker='heumilch',
      zut='Magermilch-[Topfen] (aus pasteurisierter Heumilch, Kuh), Speisesalz, Kümmel, Pfeffer.',
      all='Enthält: [Milch].', lager='Gekühlt bei +2 bis +6 °C lagern. 3 Wochen haltbar, nach dem Öffnen binnen 5 Tagen verbrauchen.',
      kurz='200 g · Holzspanschale mit Papierdeckel', preis='€ 5,20', titel='Steirerkas', farbe='Almgrün',
      alt='Steirerkas in der Holzspanschale mit Papierdeckel'),
 dict(slug='bauernspeck', name='Bauernspeck', sub='hausgeselcht', acc='#9A3B2E', acct='#9A3B2E', ink=CREME, icon='speck',
      desc=['Von Hand gesurt, über Buchenholz kalt', 'geselcht und 10 Wochen luftgetrocknet.'], inhalt='300 g', seals=['buchenholz'], sticker='buchenholz',
      zut='Schweinefleisch (Bauch), Speisesalz, Gewürze (Pfeffer, Wacholder, Knoblauch, Lorbeer), Zucker, Konservierungsstoff: Natriumnitrit, Buchenholzrauch. 100 g Speck aus 135 g Schweinefleisch.',
      all='Enthält keine kennzeichnungspflichtigen Allergene.', lager='Gekühlt bei +2 bis +6 °C lagern. 8 Wochen haltbar.',
      kurz='300 g · Metzgerpapier mit Kordel und Anhänger', preis='€ 9,80', titel='Hausgeselchter Bauernspeck', farbe='Selchrot',
      alt='Hausgeselchter Bauernspeck in Metzgerpapier mit Kordel und Anhänger'),
 dict(slug='hirschsalami', name='Hirschsalami', sub='luftgetrocknet', acc='#6F2A2E', acct='#6F2A2E', ink=CREME, icon='salami',
      desc=['Rohwurst mit Hirsch aus den Sölktälern,', 'mild geselcht und 5 Wochen gereift.'], inhalt='200 g', seals=['buchenholz'], sticker='buchenholz',
      zut='Hirschfleisch (55 %), Schweinefleisch, Schweinespeck, Speisesalz, Gewürze (Pfeffer, Wacholder, Knoblauch), Traubenzucker, Rotwein, Reifekulturen, Konservierungsstoff: Natriumnitrit, Buchenholzrauch. 100 g Salami aus 140 g Fleisch. Hülle nicht essbar.',
      all='Enthält: [Sulfite] (aus Rotwein).', lager='Gekühlt bei +2 bis +6 °C, trocken und luftig lagern. 8 Wochen haltbar.',
      kurz='200 g · Banderole und Kordelschlaufe', preis='€ 8,90', titel='Hirschsalami', farbe='Wildrot',
      alt='Hirschsalami mit Banderole und Kordelschlaufe'),
 dict(slug='wildpastete', name='Wildpastete', sub='mit Preiselbeeren', acc='#3F5A46', acct='#3F5A46', ink=CREME, icon='wild',
      desc=['Feine Pastete aus Hirsch und Reh, mit', 'Wacholder gewürzt und im Glas gegart.'], inhalt='130 g', seals=[], sticker=None,
      zut='Wildfleisch (Hirsch, Reh; 45 %), Schweinefleisch, Schweinespeck, [Schlagobers], [Eier], Zwiebeln, Preiselbeeren (4 %), Portwein, Speisesalz, [Senf], [Sellerie], Gewürze.',
      all='Enthält: [Milch, Ei, Senf, Sellerie, Sulfite].', lager='Gekühlt bei +2 bis +6 °C lagern. Ungeöffnet 6 Monate haltbar, geöffnet binnen 3 Tagen verbrauchen.',
      kurz='130 g · Schraubglas mit Deckelsiegel', preis='€ 6,90', titel='Wildpastete', farbe='Tannengrün',
      alt='Wildpastete im Schraubglas mit Etikett und Deckelsiegel'),
]
def geweih(col, sw=2.1):
    h = 'M3 13C3 4 9 1 12 -6C13 -9 13 -12 12 -14M8 1C13 1 17 -2 19 -6M11.5 -5C15 -7 16 -10 16 -13'
    return f'<g fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"><path d="{h}"/><path transform="scale(-1,1)" d="{h}"/></g>'
def icon(kind, col):
    g = f'<g fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">'
    if kind == 'kaese':
        return g + '<path d="M-25 3L13 -13L25 -5V12H-25Z"/><path d="M-25 3L25 -5"/><circle cx="-8" cy="6.5" r="2.6"/><circle cx="7" cy="3.5" r="1.9"/><circle cx="15" cy="7.5" r="1.5"/></g>'
    if kind == 'kas':
        return g + '<path d="M-22 1H22C22 10 13 14 0 14C-13 14 -22 10 -22 1Z"/><path d="M-15 1C-13 -6 -7 -8 -3 -5C0 -11 8 -11 10 -5C14 -6 16 -3 16 1"/><path d="M-6 -1.5H-5.9M4 -3H4.1M9 -.5H9.1"/></g>'
    if kind == 'speck':
        return g + '<rect x="-26" y="-12" width="52" height="24" rx="6"/><path d="M-26 -4C-16 -8 -8 0 2 -4C12 -8 18 -2 26 -5M-26 5C-17 1 -9 8 1 4C11 0 18 6 26 3"/></g>'
    if kind == 'salami':
        return g + '<g transform="rotate(-12)"><rect x="-24" y="-8.5" width="48" height="17" rx="8.5"/><path d="M-24 0H-31M24 0H31M-10 -8.5L-14 8.5M2 -8.5L-2 8.5M14 -8.5L10 8.5"/></g></g>'
    if kind == 'wild':
        return f'<g transform="translate(0,1)">{geweih(col)}</g>'
FW, FH, HH = 440, 380, 100
def front(p, header=True):
    """Schauseite 440x380 (ohne Hintergrund-Papier; Header optional)."""
    o = ''
    if header: o += f'<rect width="{FW}" height="{HH}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate(220,39) scale(.32)">{signet(p["ink"], p["acc"], p["ink"] if p["acc"] == KAESE else KAESE)}</g>'
    o += T(220, 89, 'ALMGRUND', 'SourceSans3', 700, 12.5, p['ink'], ls=5)
    o += T(220, 163, p['name'], 'Fraunces', 600, 47, BROWN, maxw=392)
    o += T(220, 201, p['sub'], 'Caveat', 700, 30, p['acct'])
    o += f'<path d="M62 229H172M268 229H378" stroke="{HOLZ}" stroke-width="1.3"/><g transform="translate(220,229)">{icon(p["icon"], p["acct"])}</g>'
    o += T(220, 266, p['desc'][0], 'Fraunces-Italic', 400, 15.5, BROWNW) + T(220, 287, p['desc'][1], 'Fraunces-Italic', 400, 15.5, BROWNW)
    wd = tpath('Fraunces', 600, 20, p['inhalt'])[0] + 44
    o += f'<rect x="{n1(220-wd/2)}" y="309" width="{n1(wd)}" height="36" rx="18" fill="none" stroke="{BROWN}" stroke-width="1.6"/>' + T(220, 334, p['inhalt'], 'Fraunces', 600, 20, BROWN)
    return o
LW = 1200
def etikett(p):
    o = f'<rect width="{LW}" height="{FH}" fill="{PAPIER}"/><rect width="{LW}" height="{HH}" fill="{p["acc"]}"/><rect y="{FH-12}" width="{LW}" height="12" fill="{p["acc"]}"/>'
    o += f'<path d="M380 {HH+14}V{FH-26}M820 {HH+14}V{FH-26}" stroke="{LINE}" stroke-width="1.2" stroke-dasharray="2 5"/>'
    # links
    o += T(190, 46, 'Gereift auf der Alm.', 'Caveat', 700, 27, p['ink']) + T(190, 78, 'Geselcht über Buchenholz.', 'Caveat', 700, 27, p['ink'])
    n = len(p['seals'])
    if n == 2:
        for i, k in enumerate(p['seals']): o += f'<g transform="translate({112 + i*156},212) scale(.455)">{siegel(k)}</g>'
    elif n == 1:
        o += f'<g transform="translate(118,212) scale(.47)">{siegel(p["seals"][0])}</g>'
        if p['seals'][0] == 'heumilch': l1, l2, l3 = 'Milch von unseren', 'Kühen auf der', 'eigenen Alm.'
        else: l1, l2, l3 = 'Kalt geselcht,', 'langsam gereift –', 'ohne Eile.'
        for i, l in enumerate((l1, l2, l3)): o += T(204, 192 + i * 29, l, 'Caveat', 700, 26, p['acct'], 's')
    else:
        o += f'<g transform="translate(190,170) scale(2.3)">{geweih(p["acct"], 1.5)}</g>'
        o += T(190, 240, 'Wild aus den Sölktälern', 'Caveat', 700, 30, p['acct']) + T(190, 268, 'von Jägern aus der Nachbarschaft', 'Fraunces-Italic', 400, 14.5, BROWNW)
    o += T(190, 317, 'Bergbauernhof in Kleinsölk · seit 1987', 'Fraunces-Italic', 400, 14.5, BROWNW)
    o += T(190, 341, 'HERKUNFT: STEIERMARK, ÖSTERREICH', 'SourceSans3', 700, 10, HOLZ, ls=2.2)
    # mitte
    o += f'<g transform="translate(380,0)">{front(p, header=False)}</g>'
    # rechts
    o += T(1010, 62, 'Was drin ist', 'Caveat', 700, 32, p['ink'])
    x = 850; y = 127
    o += T(x, y, 'ZUTATEN', 'SourceSans3', 700, 10, HOLZ, 's', ls=2.2); y += 17
    r, y = rich(x, y, 322, p['zut'], 12, 15.6); o += r; y += 4
    r, y = rich(x, y, 322, p['all'], 12, 15.6); o += r; y += 7
    o += T(x, y, 'LAGERUNG', 'SourceSans3', 700, 10, HOLZ, 's', ls=2.2); y += 17
    r, y = rich(x, y, 322, p['lager'] + f' Inhalt: {p["inhalt"]}.', 12, 15.6); o += r
    assert y <= 318, (p['slug'], y)
    o += f'<path d="M850 312H1172" stroke="{LINE}" stroke-width="1.2"/>'
    o += T(x, 331, 'Almgrund Hofkäserei & Selcherei · Almgrund 3 · 8961 Kleinsölk', 'SourceSans3', 700, 12.5, BROWN, 's', maxw=322)
    o += T(x, 348, 'Hergestellt in der Steiermark, Österreich', 'SourceSans3', 400, 12, BROWNW, 's')
    o += f'<rect x=".5" y=".5" width="{LW-1}" height="{FH-1}" fill="none" stroke="#D5C7A9"/>'
    return svg(f'0 0 {LW} {FH}', o, f'Etikett {p["titel"]} – Almgrund Hofkäserei &amp; Selcherei')

# ---------- Verpackungen ----------
def sticker(kind, x, y, d, rot):
    return f'<g transform="translate({x},{y}) rotate({rot})"><circle r="{d/2+2}" cy="2" fill="#2E2118" opacity=".18"/><g transform="scale({d/300})">{siegel(kind)}</g></g>'
def band(p, x0, x1, y0, s, cx=400):
    """Flaches Papier x0..x1 mit Akzent-Kopf und -Fuss, Schauseite zentriert."""
    h = FH * s; pw = FW * s
    o = f'<rect x="{x0}" y="{n1(y0)}" width="{x1-x0}" height="{n1(h)}" fill="{PAPIER}"/><rect x="{x0}" y="{n1(y0)}" width="{x1-x0}" height="{n1(HH*s)}" fill="{p["acc"]}"/><rect x="{x0}" y="{n1(y0+h-12*s)}" width="{x1-x0}" height="{n1(12*s)}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(cx-pw/2)},{n1(y0)}) scale({s})">{front(p, header=False)}</g>'
    for xx in ((x0 + cx - pw / 2) / 2, (x1 + cx + pw / 2) / 2):
        if (cx - pw / 2 - x0) > 40:
            ym = y0 + (HH * s + h) / 2
            o += f'<g transform="translate({n1(xx)},{n1(ym)})" opacity=".8">{raute(HOLZ, 1.15)}</g><path d="M{n1(xx)} {n1(y0+HH*s+26*s)}V{n1(ym-22)}M{n1(xx)} {n1(ym+22)}V{n1(y0+h-38*s)}" stroke="{HOLZ}" stroke-width="1" opacity=".5"/>'
    return o
def wrapband(p, u, cx, s, yt, yb, bulge=8):
    """Banderole um ein liegendes Produkt (wie Papierschleife im Muster)."""
    pw = FW * s; ph = FH * s; bx0, bx1 = cx - pw / 2 - 4, cx + pw / 2 + 4; py = (yt + yb) / 2 - ph / 2
    bp = f'M{n1(bx0)} {yt+bulge}Q{cx} {yt-bulge} {n1(bx1)} {yt+bulge}L{n1(bx1)} {yb-bulge+2}Q{cx} {yb+bulge} {n1(bx0)} {yb-bulge+2}Z'
    defs = f'<clipPath id="{u}b"><path d="{bp}"/></clipPath>' + lg(u + 'e', [(0, '#2E2118', .22), (.12, '#2E2118', 0), (.85, '#2E2118', 0), (1, '#2E2118', .3)])
    o = f'<path d="{bp}" transform="translate(5,3)" fill="#2E2118" opacity=".24"/>'
    o += f'<g clip-path="url(#{u}b)"><rect x="{n1(bx0)}" y="{yt-12}" width="{n1(bx1-bx0)}" height="{yb-yt+30}" fill="{PAPIER}"/>'
    o += f'<rect x="{n1(bx0)}" y="{yt-12}" width="{n1(bx1-bx0)}" height="{n1(py-yt+12+HH*s)}" fill="{p["acc"]}"/><rect x="{n1(bx0)}" y="{n1(py+ph-12*s)}" width="{n1(bx1-bx0)}" height="{n1(yb-py-ph+12*s+20)}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(cx-pw/2)},{n1(py)}) scale({s})">{front(p, header=False)}</g>'
    o += f'<rect x="{n1(bx0)}" y="{yt-12}" width="{n1(bx1-bx0)}" height="{yb-yt+30}" fill="url(#{u}e)"/></g>'
    return o, defs
def kordel(d, w=7, col='#C9A46C', dk='#8A6A3C'):
    return f'<path d="{d}" fill="none" stroke="#2E2118" stroke-width="{w+2}" stroke-linecap="round" opacity=".22" transform="translate(1.5,3)"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{dk}" stroke-width="{w}" stroke-dasharray="2.2 5.2" opacity=".75"/><path d="{d}" fill="none" stroke="#F1DDB4" stroke-width="{n1(w*.28)}" stroke-linecap="round" opacity=".5" transform="translate(0,{n1(-w*.22)})"/>'

def bergkaese(p):
    rnd = random.Random(3); u = 'bk'; RIND, RINDD = '#C48A34', '#8A5A1E'
    defs = schatten(u + 's') + lg(u + 'f', [(0, '#F8DC84'), (.6, '#F1CB62'), (1, '#E7B94C')]) + lg(u + 't', [(0, '#B07A2C'), (1, '#D7A24C')])
    defs += lg(u + 'p', [(0, '#FBF5E6'), (.55, '#F1E7D0'), (1, '#E4D7BB')], True)
    TOP = 'M60 330L617 194Q735 235 740 330Z'
    defs += f'<clipPath id="{u}c"><path d="{TOP}"/></clipPath><clipPath id="{u}r"><path d="M60 330H740V592Q740 600 732 600H68Q60 600 60 592Z"/></clipPath>'
    defs += f'<clipPath id="{u}k"><path d="M292 334V266L622 184Q746 226 752 334Z"/></clipPath>'
    o = f'<ellipse cx="400" cy="606" rx="378" ry="26" fill="url(#{u}s)"/>'
    # Oberseite (Rinde)
    o += f'<path d="{TOP}" fill="url(#{u}t)" stroke="{RINDD}" stroke-width="5" stroke-linejoin="round"/><g clip-path="url(#{u}c)">'
    for i in range(1, 8):
        k = i / 8; o += f'<path d="M{n1(60+557*k)} {n1(330-136*k)}Q{n1(60+675*k)} {n1(330-95*k)} {n1(60+680*k)} 330" fill="none" stroke="#8A5A1E" stroke-width="2" opacity=".22"/>'
    o += f'<path d="M60 330L740 330L738 316L120 322Z" fill="#F0C776" opacity=".55"/></g>'
    # Schnittflaeche
    o += f'<path d="M60 330H740V592Q740 600 732 600H68Q60 600 60 592Z" fill="url(#{u}f)" stroke="{RINDD}" stroke-width="5" stroke-linejoin="round"/>'
    o += f'<g clip-path="url(#{u}r)"><rect x="60" y="330" width="680" height="11" fill="{RIND}"/><rect x="60" y="588" width="680" height="12" fill="{RIND}"/><rect x="60" y="341" width="680" height="5" fill="#E2AE48" opacity=".7"/><rect x="60" y="582" width="680" height="6" fill="#D9A23E" opacity=".7"/>'
    o += f'<path d="M60 346H300V470Q180 520 60 500Z" fill="#FBE6A0" opacity=".35"/>'
    for x, y, r in ((112, 398, 15), (176, 462, 9), (232, 392, 6), (148, 540, 12), (222, 520, 19), (96, 478, 6), (270, 452, 8), (196, 366, 5), (268, 556, 6), (118, 560, 4), (286, 388, 10), (330, 500, 12), (360, 420, 7)):
        ry = r * .86
        o += f'<g transform="translate({x},{y}) rotate({rnd.randint(-20, 20)})"><ellipse rx="{r}" ry="{n1(ry)}" fill="#B9801F"/><ellipse cy="{n1(r*.22)}" rx="{n1(r*.9)}" ry="{n1(ry*.78)}" fill="#DCA83A"/><path d="M{n1(-r*.8)} {n1(ry*.55)}Q0 {n1(ry*1.25)} {n1(r*.8)} {n1(ry*.55)}" fill="none" stroke="#FCEBB0" stroke-width="1.8" stroke-linecap="round"/></g>'
    o += '</g>'
    # Wachspapier
    PAP = 'M296 322L290 266L622 184Q746 226 753 326L753 606L298 607L305 546L294 474L304 398Z'
    o += f'<path d="M286 326L280 400L286 474L282 546L290 600L298 607L305 546L294 474L304 398Z" fill="#2E2118" opacity=".14"/>'
    o += f'<path d="{PAP}" fill="url(#{u}p)" opacity=".95" stroke="#C9B994" stroke-width="2" stroke-linejoin="round"/>'
    o += f'<path d="M292 330L290 266L622 184Q746 226 753 330Z" fill="#C9B487" opacity=".34"/>'
    o += f'<path d="M753 330L753 606L684 470Z" fill="#FFFDF6" opacity=".7"/><path d="M753 330L684 470L753 606M684 470L640 606M684 470L662 330" fill="none" stroke="#C4B48F" stroke-width="1.6" stroke-linejoin="round"/>'
    o += f'<path d="M296 330H753" stroke="#FFFDF6" stroke-width="2.5" opacity=".8"/><path d="M322 334L316 604M304 398L330 420M294 474L326 500" fill="none" stroke="#C4B48F" stroke-width="1.3" opacity=".8"/>'
    o += f'<path d="M330 334L352 334L338 604L318 604Z" fill="#FFFFFF" opacity=".35"/>'
    # Banderole
    s = .7; cx = 498; pw = FW * s; ph = FH * s; bx0, bx1 = cx - pw / 2 - 4, cx + pw / 2 + 4; py = 336
    o += f'<g clip-path="url(#{u}k)"><rect x="{n1(bx0+5)}" y="170" width="{n1(bx1-bx0)}" height="166" fill="#2E2118" opacity=".2"/><rect x="{n1(bx0)}" y="170" width="{n1(bx1-bx0)}" height="166" fill="{p["acc"]}"/><rect x="{n1(bx0)}" y="170" width="{n1(bx1-bx0)}" height="166" fill="#7A4A10" opacity=".2"/></g>'
    bp = f'M{n1(bx0)} 330H{n1(bx1)}V604Q{cx} 612 {n1(bx0)} 604Z'
    defs += f'<clipPath id="{u}b"><path d="{bp}"/></clipPath>' + lg(u + 'e', [(0, '#FFFFFF', .3), (.05, '#2E2118', 0), (.86, '#2E2118', 0), (1, '#2E2118', .26)])
    o += f'<path d="{bp}" transform="translate(5,2)" fill="#2E2118" opacity=".22"/><g clip-path="url(#{u}b)"><rect x="{n1(bx0)}" y="326" width="{n1(bx1-bx0)}" height="290" fill="{PAPIER}"/>'
    o += f'<rect x="{n1(bx0)}" y="326" width="{n1(bx1-bx0)}" height="{n1(py-326+HH*s)}" fill="{p["acc"]}"/><rect x="{n1(bx0)}" y="{n1(py+ph-12*s)}" width="{n1(bx1-bx0)}" height="40" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(cx-pw/2)},{py}) scale({s})">{front(p, header=False)}</g><rect x="{n1(bx0)}" y="326" width="{n1(bx1-bx0)}" height="290" fill="url(#{u}e)"/></g>'
    o += sticker('bio', 700, 318, 112, 12)
    return svg('0 0 800 800', f'<g transform="translate(0,6)">{o}</g>', f'{p["alt"]} – Almgrund', defs)

WOOD = dict(l='#EFD9AE', b='#E0C28C', d='#C09C63', dd='#9E7B49', inn='#8A683C')
def steirerkas(p):
    rnd = random.Random(21); u = 'sk'; k = WOOD
    defs = schatten(u + 's') + lg(u + 'f', [(0, k['l']), (1, k['b'])])
    defs += lg(u + 'e', [(0, '#2E2118', .2), (.05, '#2E2118', 0), (.95, '#2E2118', 0), (1, '#2E2118', .2)], True)
    o = f'<ellipse cx="400" cy="716" rx="350" ry="24" fill="url(#{u}s)"/>'
    o += f'<path d="M120 150L680 150L730 610L70 610Z" fill="{k["d"]}"/>'
    o += f'<path d="M146 196L654 196L700 590L100 590Z" fill="{k["inn"]}"/>'
    o += f'<path d="M120 150L680 150L654 196L146 196Z" fill="{k["dd"]}"/>'
    for i in range(1, 12):
        xa = 120 + 560 * i / 12; xb = 146 + 508 * i / 12
        o += f'<path d="M{n1(xa)} 150L{n1(xb)} 196" stroke="{k["inn"]}" stroke-width="1.6" opacity=".7"/>'
    o += f'<path d="M120 150L146 196L100 590L70 610Z" fill="#2E2118" opacity=".1"/>'
    # Steirerkas: broeselige Stuecke
    defs += f'<clipPath id="{u}c"><path d="M112 120L688 120L726 600L74 600Z"/></clipPath>'
    o += f'<g clip-path="url(#{u}c)"><path d="M132 232Q400 150 668 232L700 600L100 600Z" fill="#DCCB9C"/>'
    cols = ['#F4EBCB', '#EEE2BA', '#E8DAAC', '#F8F1DA', '#EADDB2']
    bl = []
    for _ in range(330):
        y = rnd.uniform(182, 372); t = (y - 150) / 460; xl = 120 - 50 * t + 26; x = rnd.uniform(xl, 800 - xl)
        top = 232 - 62 * (1 - ((x - 400) / 280) ** 2)
        if y < top - 6: continue
        bl.append((y, x, rnd.choice([9, 11, 13, 16, 20, 25, 30]) * rnd.uniform(.85, 1.1)))
    for y, x, r in sorted(bl):
        d = blob(rnd, x, y, r, 7, .3, .82)
        o += f'<path d="{d}" transform="translate(2,5)" fill="#8E7645" opacity=".4"/><path d="{d}" fill="{rnd.choice(cols)}" stroke="#CDBB8C" stroke-width="1"/>'
        o += f'<path d="{blob(rnd, x - r*.15, y - r*.22, r*.45, 6, .3, .7)}" fill="#FFFBEA" opacity=".6"/>'
        q = rnd.random()
        if q < .3:
            for _ in range(rnd.randint(1, 2)):
                o += f'<circle cx="{n1(x + rnd.uniform(-r, r)*.55)}" cy="{n1(y + rnd.uniform(-r, r)*.4)}" r="{n1(rnd.uniform(1.1, 2))}" fill="#4A3A2A" opacity=".75"/>'
        if q > .72:
            a = rnd.randint(0, 180); o += f'<path transform="translate({n1(x + rnd.uniform(-r, r)*.5)},{n1(y + rnd.uniform(-r, r)*.4)}) rotate({a})" d="M-3.6 0Q0 -1.4 3.6 0" fill="none" stroke="#8A6A3C" stroke-width="2.2" stroke-linecap="round"/>'
    o += '</g>'
    o += f'<path d="M120 150L680 150L730 610L70 610Z" fill="none" stroke="{k["l"]}" stroke-width="6" stroke-linejoin="round"/>'
    # Papierdeckel
    s = .72; y0 = 330; h = FH * s; y1 = 612
    xl0 = 70 + 50 * (610 - y0) / 460 - 8; xl1 = 60
    lid = f'M{n1(xl0)} {y0}L{n1(800-xl0)} {y0}L{800-xl1} {y1}L{xl1} {y1}Z'
    defs += f'<clipPath id="{u}b"><path d="{lid}"/></clipPath>'
    o += f'<path d="M{n1(xl0+4)} {y0-7}L{n1(800-xl0-4)} {y0-7}L{n1(800-xl0)} {y0+4}L{n1(xl0)} {y0+4}Z" fill="#3A2A12" opacity=".35"/>'
    o += f'<g clip-path="url(#{u}b)">{band(p, 50, 750, y0, s)}<rect x="50" y="{n1(y0+h-2)}" width="700" height="20" fill="{p["acc"]}"/><rect x="50" y="{y0}" width="700" height="{y1-y0}" fill="url(#{u}e)"/>'
    o += f'<path d="M{n1(xl0)} {y0}H{n1(800-xl0)}" stroke="#FFFFFF" stroke-width="5" opacity=".45"/></g>'
    # Deckel-Falz ueber die Vorderkante
    o += f'<path d="M{xl1} {y1-2}L{800-xl1} {y1-2}L{800-xl1-7} 650L{xl1+7} 650Z" fill="{p["acc"]}"/><path d="M{xl1} {y1-2}L{800-xl1} {y1-2}L{800-xl1-7} 650L{xl1+7} 650Z" fill="#2E2118" opacity=".22"/>'
    o += f'<path d="M{xl1} {y1-2}H{800-xl1}" stroke="#FFFFFF" stroke-width="2" opacity=".35"/>'
    o += T(400, 637, 'AUS HEUMILCH-TOPFEN · NACH ALTER STEIRISCHER ART', 'SourceSans3', 700, 10.5, CREME, ls=3)
    # Vorderwand Holzspan
    o += f'<path d="M72 650L728 650L712 720L88 720Z" fill="url(#{u}f)"/>'
    for i, (xa, xb, yy) in enumerate(((90, 300, 664), (240, 560, 676), (420, 706, 668), (110, 380, 694), (330, 690, 702), (500, 700, 688), (96, 220, 708))):
        o += f'<path d="M{xa} {yy}Q{(xa+xb)//2} {yy + (4 if i % 2 else -4)} {xb} {yy}" fill="none" stroke="{k["d"]}" stroke-width="1.4" opacity=".7"/>'
    o += f'<path d="M72 650H728" stroke="#2E2118" stroke-width="5" opacity=".14"/><path d="M88 720H712" stroke="{k["dd"]}" stroke-width="2.5"/>'
    o += f'<g transform="translate(400,685) scale(.26)" opacity=".85">{signet(k["dd"], "#E6CB98", k["dd"])}</g>'
    o += T(236, 690, 'ALMGRUND', 'SourceSans3', 700, 12, k['dd'], ls=4.5) + T(564, 690, 'SEIT 1987 · KLEINSÖLK', 'SourceSans3', 700, 11, k['dd'], ls=3)
    for x in (100, 700): o += f'<rect x="{x-9}" y="670" width="18" height="4" rx="2" fill="#8C8478"/><rect x="{x-9}" y="696" width="18" height="4" rx="2" fill="#8C8478"/>'
    o += sticker('heumilch', 668, 186, 112, 12)
    return svg('0 0 800 800', f'<g transform="translate(0,-36)">{o}</g>', f'{p["alt"]} – Almgrund', defs)

def wavy(rnd, y, amp, x0=40, x1=760, step=60):
    pts = []; x = x0
    while x <= x1 + 1:
        pts.append((x, y + rnd.uniform(-amp, amp))); x += step
    return pts
def bauernspeck(p):
    rnd = random.Random(8); u = 'sp'
    X0, X1, Y0, Y1 = 64, 736, 262, 566
    FACE = f'M{X0+16} {Y0}H{X1}V{Y1-14}Q{X1} {Y1} {X1-14} {Y1}H{X0+20}Q{X0} {Y1} {X0+2} {Y1-22}L{X0} {Y0+18}Q{X0} {Y0} {X0+16} {Y0}Z'
    defs = schatten(u + 's') + f'<clipPath id="{u}c"><path d="{FACE}"/></clipPath>'
    defs += lg(u + 'p', [(0, '#F3ECDD'), (.5, '#FBF7EC'), (1, '#E7DDC6')], True) + lg(u + 'g', [(0, '#FFFFFF', .12), (.5, '#2E2118', 0), (1, '#2E2118', .2)])
    PAP = 'M300 214L762 214L748 260L748 574L262 574L284 260Z'
    defs += f'<clipPath id="{u}k"><path d="{PAP}"/></clipPath>'
    o = f'<ellipse cx="400" cy="570" rx="372" ry="26" fill="url(#{u}s)"/>'
    # Oberseite: geselchte Kruste
    o += f'<path d="M{X0+6} {Y0+6}L96 224Q100 218 110 218H744Q756 218 752 228L{X1} {Y0+6}Z" fill="#4E2A18" stroke="#2E170C" stroke-width="5" stroke-linejoin="round"/>'
    o += f'<path d="M100 232H300" stroke="#7A4A2A" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
    for _ in range(26):
        x = rnd.uniform(96, 300); y = rnd.uniform(228, 254); o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(rnd.uniform(1.4, 2.6))}" fill="{rnd.choice(["#1E0F08", "#8A5A34", "#C9A46C"])}"/>'
    # Schnittflaeche mit Schichten
    o += f'<path d="{FACE}" fill="#F6E6D6" stroke="#2E170C" stroke-width="5" stroke-linejoin="round"/><g clip-path="url(#{u}c)">'
    ys = [276, 338, 372, 424, 452, 508, 546]     # Grenzen: Kruste|Fleisch|Fett|Fleisch|Fett|Fleisch|Fett|Schwarte
    L = [wavy(rnd, y, a) for y, a in zip(ys, (2, 9, 9, 8, 8, 7, 3))]
    fat = ['#F7E7D8', '#F3DFCD', '#F8EADB']
    meat = ['#A33F36', '#9A3930', '#AB483C']
    for i in range(3):
        a, b = L[2 * i], L[2 * i + 1]
        o += f'<path d="{smooth(a)}{smooth(b[::-1], "L")}Z" fill="{meat[i]}"/>'
        o += f'<path d="{smooth([(x, y + 7) for x, y in a])}{smooth([(x, (y + y2) / 2) for (x, y), (_, y2) in zip(a, b)][::-1], "L")}Z" fill="#C25A4C" opacity=".4"/>'
        o += f'<path d="{smooth(b)}" fill="none" stroke="#6E231E" stroke-width="3" opacity=".45"/>'
        for _ in range(7):   # Marmorierung
            x = rnd.uniform(70, 300); j = int((x - 40) / 60); ya = a[j][1]; yb = b[j][1]; y = rnd.uniform(ya + 9, yb - 9); w = rnd.uniform(14, 34)
            o += f'<path d="M{n1(x-w)} {n1(y)}Q{n1(x)} {n1(y-rnd.uniform(3,6))} {n1(x+w)} {n1(y+rnd.uniform(-3,3))}Q{n1(x)} {n1(y+rnd.uniform(1.5,4))} {n1(x-w)} {n1(y)}Z" fill="#F3DCCB" opacity=".9"/>'
    o += f'<path d="M40 250H760V{ys[0]}H40Z" fill="#5B2E1A"/><path d="{smooth(L[0])}" fill="none" stroke="#7E3A26" stroke-width="4"/>'
    o += f'<path d="{smooth(L[6])}L760 600L40 600Z" fill="#C9995A"/><path d="{smooth(L[6])}" fill="none" stroke="#A9783C" stroke-width="3"/><path d="M40 560H760" stroke="#8E6230" stroke-width="5"/>'
    o += f'<rect x="40" y="250" width="720" height="330" fill="url(#{u}g)"/><path d="M{X0+4} 268V560" stroke="#FFFFFF" stroke-width="5" opacity=".25"/></g>'
    # Metzgerpapier
    o += f'<path d="M290 216L272 260L250 574L262 574L284 260L300 214Z" fill="#2E2118" opacity=".2"/>'
    o += f'<path d="{PAP}" fill="url(#{u}p)" stroke="#CBBE9F" stroke-width="2" stroke-linejoin="round"/><g clip-path="url(#{u}k)">'
    for iy in range(0, 12):
        for ix in range(0, 13):
            x = 276 + ix * 40 + (20 if iy % 2 else 0); y = 226 + iy * 31
            o += f'<path transform="translate({x},{y})" d="M0 -6L6 0L0 6L-6 0Z" fill="none" stroke="{p["acc"]}" stroke-width="1.3" opacity=".3"/>'
    o += f'<path d="M290 214H770V260H280Z" fill="#B7A47C" opacity=".3"/><path d="M284 260H748" stroke="#FFFFFF" stroke-width="2.5" opacity=".9"/>'
    o += f'<path d="M300 214L284 260L262 574L288 574L306 262L322 214Z" fill="#FFFFFF" opacity=".55"/>'
    o += f'<path d="M748 260L748 574L690 420Z" fill="#FFFFFF" opacity=".55"/><path d="M748 260L690 420L748 574M690 420L664 574M690 420L672 260" fill="none" stroke="#C9BB99" stroke-width="1.6" stroke-linejoin="round"/></g>'
    # Kordel
    o += kordel('M276 300H748') + kordel('M286 296L300 216M748 300L760 222', 6) + kordel('M716 574V262L728 216')
    o += kordel('M716 300C690 262 660 270 676 294C686 308 704 304 716 300C742 262 772 274 754 296C744 308 728 304 716 300', 5.5)
    o += kordel('M716 300L700 344M716 300L738 340', 5.5)
    o += f'<ellipse cx="716" cy="300" rx="9" ry="8" fill="#B8935A" stroke="#8A6A3C" stroke-width="1.5"/>'
    # Anhaenger
    s = .66; pw = FW * s; ph = FH * s; tw = pw; hx = 510; hy = 318; top = 38
    tag = f'M{n1(-tw/2+28)} 0H{n1(tw/2-28)}L{n1(tw/2)} 28V{n1(top+ph)}H{n1(-tw/2)}V28Z'
    defs += f'<clipPath id="{u}t"><path d="{tag}"/></clipPath>'
    o += kordel(f'M{hx-6} 300C{hx-10} 312 {hx-4} 322 {hx+1} {hy+17}', 4)
    o += f'<g transform="translate({hx},{hy}) rotate(-3 0 16)"><path d="{tag}" transform="translate(5,5)" fill="#2E2118" opacity=".25"/>'
    o += f'<g clip-path="url(#{u}t)"><rect x="{n1(-tw/2)}" y="0" width="{n1(tw)}" height="{n1(top+ph)}" fill="{PAPIER}"/><rect x="{n1(-tw/2)}" y="0" width="{n1(tw)}" height="{n1(top+HH*s)}" fill="{p["acc"]}"/><rect x="{n1(-tw/2)}" y="{n1(top+ph-12*s)}" width="{n1(tw)}" height="12" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(-pw/2)},{top}) scale({s})">{front(p, header=False)}</g></g>'
    o += f'<circle cy="17" r="11.5" fill="{PAPIER}"/><circle cy="17" r="5.5" fill="#D9CDB4" stroke="#8A6A3C" stroke-width="1.2"/></g>'
    o += kordel(f'M{hx+6} 300C{hx+10} 310 {hx+6} 320 {hx+1} {hy+17}', 4)
    o += sticker('buchenholz', 314, 478, 108, -10)
    return svg('0 0 800 800', f'<g transform="translate(0,-4)">{o}</g>', f'{p["alt"]} – Almgrund', defs)

def anschnitt(rnd, rx, ry, n, base='#8C2D2A'):
    """Salami-Schnittflaeche um 0,0."""
    o = f'<ellipse rx="{rx}" ry="{ry}" fill="{base}"/>'
    pts = []; rr = math.sqrt(rx * ry) * .82
    tries = 0
    while len(pts) < n and tries < 4000:
        tries += 1
        a = rnd.uniform(0, 6.283); q = math.sqrt(rnd.random()) * .86; x = q * math.cos(a); y = q * math.sin(a)
        if any((x - c) ** 2 + (y - d) ** 2 < 1.5 / n for c, d in pts): continue
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        r = rnd.uniform(.05, .105)
        if i % 4 == 3:
            o += f'<path d="{blob(rnd, x*rx, y*ry, r*rr*.9, 6, .3, 1)}" fill="#6A1E1E" opacity=".8"/>'
        else:
            o += f'<path d="{blob(rnd, x*rx, y*ry, r*rr, 6, .35, 1)}" fill="{rnd.choice(["#F6E6DA", "#F1DACB", "#F9EDE3"])}"/>'
    for _ in range(n // 3):
        a = rnd.uniform(0, 6.283); q = math.sqrt(rnd.random()) * .85
        o += f'<circle cx="{n1(q*math.cos(a)*rx)}" cy="{n1(q*math.sin(a)*ry)}" r="{n1(rnd.uniform(1.2,2.2))}" fill="#2E1512" opacity=".7"/>'
    return o
def hirschsalami(p):
    rnd = random.Random(5); u = 'hs'
    YT, YB = 268, 512; CY = (YT + YB) / 2; R = (YB - YT) / 2
    BODY = f'M112 {YT}L610 {YT}C672 {YT} 708 {CY-56} 712 {CY}C708 {CY+56} 672 {YB} 610 {YB}L112 {YB}A50 {R} 0 0 1 112 {YT}Z'
    defs = schatten(u + 's') + lg(u + 'c', [(0, '#6E3029'), (.2, '#8A4338'), (.55, '#632621'), (1, '#3A1512')]) + f'<clipPath id="{u}k"><path d="{BODY}"/></clipPath>'
    defs += f'<clipPath id="{u}q"><ellipse rx="50" ry="{R}"/></clipPath>'
    o = f'<ellipse cx="400" cy="{YB+4}" rx="340" ry="26" fill="url(#{u}s)"/><ellipse cx="270" cy="622" rx="230" ry="20" fill="url(#{u}s)"/>'
    # Kordelschlaufe hinten
    o += kordel(f'M700 {CY-4}C726 {CY-64} 772 {CY-40} 756 {CY+2}C746 {CY+26} 722 {CY+20} 702 {CY+6}', 6)
    o += f'<path d="{BODY}" fill="url(#{u}c)" stroke="#2A0F0D" stroke-width="5" stroke-linejoin="round"/><g clip-path="url(#{u}k)">'
    for _ in range(90):       # Fettaugen unter der Haut
        x = rnd.uniform(150, 700); y = rnd.uniform(YT + 14, YB - 14)
        o += f'<path d="{blob(rnd, x, y, rnd.uniform(4, 8), 6, .3, .8)}" fill="#E9CFC2" opacity="{rnd.choice([.1, .15, .2])}"/>'
    for _ in range(420):      # Edelschimmel-Reif
        x = rnd.uniform(140, 720); y = rnd.gauss(CY - 34, 58)
        o += f'<path d="{blob(rnd, x, y, rnd.uniform(2.5, 8), 6, .35, .7)}" fill="#F4ECDF" opacity="{rnd.choice([.07, .1, .14])}"/>'
    o += f'<path d="M150 {YT+22}H640" stroke="#F3D9CC" stroke-width="12" stroke-linecap="round" opacity=".16"/>'
    for x in (654, 668, 682):  # Falten am Zipfel
        o += f'<path d="M{x} {CY-70+ (x-654)*1.4}Q{x+16} {CY} {x} {CY+70-(x-654)*1.4}" fill="none" stroke="#2A0F0D" stroke-width="2.5" opacity=".5"/>'
    o += '</g>'
    # Abbindung rechts
    for i, x in enumerate((696, 704, 712)):
        o += kordel(f'M{x} {CY-24+i*3}V{CY+24-i*3}', 6)
    o += f'<path d="M712 {CY-14}L724 {CY-20}L722 {CY+18}L712 {CY+14}Z" fill="#5A2420" stroke="#2A0F0D" stroke-width="2.5" stroke-linejoin="round"/>'
    # Anschnitt links
    o += f'<g transform="translate(112,{CY})"><g clip-path="url(#hsq)">{anschnitt(rnd, 50, R, 70)}</g><ellipse rx="50" ry="{R}" fill="none" stroke="#2A0F0D" stroke-width="5"/><ellipse rx="45" ry="{R-5}" fill="none" stroke="#B9A08E" stroke-width="2.5" opacity=".7"/></g>'
    # Banderole
    b, d2 = wrapband(p, u, 392, .63, YT - 8, YB + 8, 9); o += b; defs += d2
    o += sticker('buchenholz', 610, CY - 46, 104, 12)
    # Scheiben
    for i, (x, y, rot) in enumerate(((150, 606, -4), (252, 622, 3), (356, 606, -2))):
        o += f'<g transform="translate({x},{y}) rotate({rot})"><ellipse cy="9" rx="66" ry="38" fill="#2A0F0D" opacity=".85"/><ellipse cy="7" rx="66" ry="38" fill="#4A1C18"/>{anschnitt(rnd, 64, 36, 40)}<ellipse rx="65" ry="37" fill="none" stroke="#3A1512" stroke-width="3"/><ellipse rx="60" ry="33" fill="none" stroke="#C9B09E" stroke-width="1.6" opacity=".6"/></g>'
    return svg('0 0 800 800', f'<g transform="translate(0,-60)">{o}</g>', f'{p["alt"]} – Almgrund', defs)

def wildpastete(p):
    rnd = random.Random(13); u = 'wp'
    BODY = 'M150 304C150 274 172 262 204 262L596 262C628 262 650 274 650 304L650 698C650 726 634 740 606 740L194 740C166 740 150 726 150 698Z'
    defs = schatten(u + 's') + f'<clipPath id="{u}c"><path d="{BODY}"/></clipPath>'
    defs += lg(u + 'g', [(0, '#2E2118', .26), (.1, '#FFFFFF', .28), (.2, '#FFFFFF', 0), (.8, '#2E2118', 0), (.93, '#2E2118', .16), (1, '#2E2118', .34)], True)
    defs += lg(u + 'l', [(0, '#22301F', .55), (.14, '#FFFFFF', .22), (.3, '#FFFFFF', 0), (.75, '#000000', 0), (1, '#000000', .42)], True)
    defs += lg(u + 'e', [(0, '#2E2118', .18), (.1, '#2E2118', 0), (.9, '#2E2118', 0), (1, '#2E2118', .2)], True)
    o = f'<ellipse cx="400" cy="740" rx="300" ry="22" fill="url(#{u}s)"/>'
    o += f'<rect x="180" y="238" width="440" height="34" rx="6" fill="#DAD3C4" stroke="#8C7B66" stroke-width="3"/>'
    o += f'<path d="{BODY}" fill="#F3EEE2" opacity=".85"/><g clip-path="url(#{u}c)">'
    # Pastete
    o += f'<rect x="140" y="318" width="520" height="430" fill="#B4735A"/>'
    for _ in range(230):
        x = rnd.uniform(150, 650); y = rnd.uniform(346, 738)
        if 222 < x < 578 and y > 398 and y < 700: continue
        c = rnd.choice(['#96553F', '#96553F', '#CE9A7E', '#D9AE93', '#7E4030'])
        o += f'<path d="{blob(rnd, x, y, rnd.uniform(4, 10), 6, .35, .8)}" fill="{c}" opacity=".85"/>'
    for _ in range(26):   # Preiselbeeren
        x = rnd.uniform(160, 640); y = rnd.uniform(350, 386)
        o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(rnd.uniform(5, 7.5))}" fill="#8E1F2A" stroke="#5E1019" stroke-width="1.2"/><circle cx="{n1(x-1.8)}" cy="{n1(y-2)}" r="1.6" fill="#E8A0A6" opacity=".8"/>'
    for _ in range(36):
        x = rnd.uniform(156, 644); y = rnd.uniform(350, 736)
        if 222 < x < 578 and y > 398: continue
        o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(rnd.uniform(1.4, 2.4))}" fill="#2E1A12" opacity=".8"/>'
    # Fettdeckel / Gelee
    w = wavy(rnd, 344, 3, 130, 670, 54)
    o += f'<path d="M130 314H670V344{smooth(w[::-1], "L")}Z" fill="#EBD9A4"/><path d="M130 314H670V324H130Z" fill="#F7EBC4"/><path d="{smooth(w)}" fill="none" stroke="#C8AE6E" stroke-width="2.5"/>'
    o += f'<rect x="150" y="262" width="500" height="478" fill="url(#{u}g)"/><rect x="150" y="716" width="500" height="24" fill="#FFFFFF" opacity=".16"/></g>'
    o += f'<path d="{BODY}" fill="none" stroke="#7C6B57" stroke-width="4" opacity=".9"/>'
    o += f'<path d="M176 300C176 286 184 280 196 280M174 318V690" fill="none" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
    # Etikett
    s = .84; pw, ph = FW * s, FH * s; lx, ly = 400 - pw / 2, 398
    defs += f'<clipPath id="{u}t"><rect x="{n1(lx)}" y="{ly}" width="{n1(pw)}" height="{n1(ph)}" rx="6"/></clipPath>'
    o += f'<rect x="{n1(lx+2)}" y="{ly+4}" width="{n1(pw)}" height="{n1(ph)}" rx="6" fill="#2E2118" opacity=".25"/>'
    o += f'<g clip-path="url(#{u}t)"><rect x="{n1(lx)}" y="{ly}" width="{n1(pw)}" height="{n1(ph)}" fill="{PAPIER}"/><g transform="translate({n1(lx)},{ly}) scale({s})">{front(p)}<rect y="{FH-12}" width="{FW}" height="12" fill="{p["acc"]}"/></g><rect x="{n1(lx)}" y="{ly}" width="{n1(pw)}" height="{n1(ph)}" fill="url(#{u}e)"/></g>'
    # Deckel
    o += f'<rect x="160" y="166" width="480" height="92" rx="12" fill="{p["acc"]}" stroke="#1F2E22" stroke-width="4"/>'
    for i in range(1, 30):
        x = 160 + 16 * i; o += f'<path d="M{x} 190V250" stroke="#1F2E22" stroke-width="2.5" opacity=".4"/>'
    o += f'<rect x="162" y="168" width="476" height="88" rx="10" fill="url(#{u}l)"/><path d="M172 184H628" stroke="#FFFFFF" stroke-width="3" opacity=".25" stroke-linecap="round"/><path d="M164 250H636" stroke="#1F2E22" stroke-width="5" opacity=".45"/>'
    # Deckelsiegel
    sg = 'M344 160H456V344L400 372L344 344Z'
    o += f'<path d="{sg}" transform="translate(4,4)" fill="#2E2118" opacity=".25"/><path d="{sg}" fill="{PAPIER}" stroke="#D5C7A9" stroke-width="1.5"/>'
    o += f'<path d="M352 168H448V340L400 364L352 340Z" fill="none" stroke="{p["acc"]}" stroke-width="2"/>'
    o += f'<g transform="translate(400,214) scale(.33)">{signet(p["acc"], PAPIER, KAESED)}</g>'
    o += f'<path d="M344 258H456" stroke="#2E2118" stroke-width="4" opacity=".14"/>'
    o += T(400, 284, 'ORIGINAL', 'SourceSans3', 700, 11, p['acc'], ls=3) + T(400, 300, 'VERSCHLOSSEN', 'SourceSans3', 700, 10, p['acc'], ls=1.4)
    o += T(400, 328, 'im Glas gegart', 'Caveat', 700, 19, HOLZ)
    return svg('0 0 800 800', f'<g transform="translate(400,400) scale(1.1) translate(-400,-455)">{o}</g>', f'{p["alt"]} – Almgrund', defs)

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    assert '<text' not in s and 'font-family' not in s and 'href' not in s
for k, (lab, _) in SIEGEL.items():
    write(f'{OUT}/siegel/{k}.svg', svg('0 0 300 300', f'<g transform="translate(150,150)">{siegel(k)}</g>', lab + ' (Almgrund, eigenes Zeichen)'))
FN = dict(bergkaese=bergkaese, steirerkas=steirerkas, bauernspeck=bauernspeck, hirschsalami=hirschsalami, wildpastete=wildpastete)
for p in P:
    sl = p['slug']
    write(f'{OUT}/produkte/{sl}/etikett.svg', etikett(p))
    v = FN[sl](p); write(f'{OUT}/produkte/{sl}/verpackung.svg', v)
    print(sl, len(v) // 1024, 'KB')

# ---------- Uebersicht ----------
H = '''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Almgrund – Verpackungen &amp; Etiketten (Übersicht)</title>
<link rel="stylesheet" href="../../../assets/fonts.css">
<link rel="stylesheet" href="../../../assets/brand.css">
<style>
  *{box-sizing:border-box}
  body{margin:0;background:var(--creme);color:var(--braun);font-family:var(--f-text);line-height:1.45}
  main{max-width:1500px;margin:0 auto;padding:40px 32px 64px}
  header{display:flex;align-items:center;gap:28px;margin-bottom:8px}
  header img{width:150px;height:auto}
  h1{font-family:var(--f-display);font-weight:600;font-size:38px;margin:0;line-height:1.1}
  .claim{font-family:var(--f-hand);font-size:26px;color:var(--holzbraun);margin:2px 0 0}
  h2{font-family:var(--f-display);font-weight:600;font-size:24px;margin:44px 0 16px;padding-bottom:8px;border-bottom:2px solid #E3B23C}
  .reihe{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
  .karte{background:var(--papier);border:1px solid var(--leinen);border-radius:10px;padding:10px 10px 16px;text-align:center}
  .karte img{display:block;width:100%;height:auto}
  .karte h3{font-family:var(--f-display);font-weight:600;font-size:19px;margin:6px 0 2px}
  .karte p{margin:0;font-size:14px;color:var(--braun-weich)}
  .karte .preis{font-family:var(--f-display);font-weight:600;font-size:17px;color:var(--braun);margin-top:6px}
  .etiketten{display:grid;grid-template-columns:1fr;gap:20px}
  .etiketten figure{margin:0}
  .etiketten img{display:block;width:100%;height:auto;box-shadow:0 2px 10px rgba(46,33,24,.12)}
  figcaption{font-size:14px;color:var(--braun-weich);margin-top:6px}
  .siegel{display:flex;gap:40px;flex-wrap:wrap;align-items:flex-start}
  .siegel figure{margin:0;width:190px;text-align:center}
  .siegel img{width:170px;height:170px}
  .hinweis{font-size:13px;color:var(--braun-weich);margin-top:36px}
  @media (max-width:1000px){.reihe{grid-template-columns:repeat(2,1fr)}}
  @media print{body{background:#fff}.karte{break-inside:avoid}.etiketten figure{break-inside:avoid}}
</style>
</head>
<body>
<main>
  <header>
    <img src="../logo.svg" alt="Almgrund Hofkäserei &amp; Selcherei">
    <div>
      <h1>Verpackungen &amp; Etiketten</h1>
      <p class="claim">Gereift auf der Alm. Geselcht über Buchenholz.</p>
    </div>
  </header>

  <h2>Die fünf Produkte in ihrer Verpackung</h2>
  <div class="reihe">
%KARTEN%
  </div>

  <h2>Etiketten und Banderolen (flach)</h2>
  <div class="etiketten">
%ETIKETTEN%
  </div>

  <h2>Unsere eigenen Siegel</h2>
  <div class="siegel">
%SIEGEL%
  </div>

  <p class="hinweis">Schulprojekt „Z'sammkommen“: Almgrund Hofkäserei &amp; Selcherei, alle Produkte und alle Siegel sind frei erfunden und keine echten Gütezeichen.</p>
</main>
</body>
</html>
'''
ka = '\n'.join(f'    <div class="karte"><img src="{p["slug"]}/verpackung.svg" alt="{p["alt"]}"><h3>{p["titel"]}</h3><p>{p["kurz"]}</p><p class="preis">{p["preis"]}</p></div>' for p in P)
et = '\n'.join(f'    <figure><img src="{p["slug"]}/etikett.svg" alt="Etikett {p["titel"]}"><figcaption>{p["titel"]} – Akzent {p["farbe"]}</figcaption></figure>' for p in P)
si = '\n'.join(f'    <figure><img src="../siegel/{k}.svg" alt="{lab}"><figcaption>{cap}</figcaption></figure>' for k, (lab, cap) in SIEGEL.items())
open(f'{OUT}/produkte/uebersicht.html', 'w', encoding='utf-8').write(H.replace('%KARTEN%', ka).replace('%ETIKETTEN%', et).replace('%SIEGEL%', si))
print('ok')
