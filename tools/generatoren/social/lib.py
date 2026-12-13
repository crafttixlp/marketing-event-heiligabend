#!/usr/bin/env python3
"""Gemeinsame Bausteine: Text als Pfad, Logos inline, Teller-Motiv, Illustrationen."""
import os, re, math, random
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

REPO = '/home/claude/marketing-event-heiligabend'
SITE = REPO + '/site'
CREME, PAPIER, LEINEN, BRAUN, WEICH = '#F6EFE2', '#FBF7EE', '#E9DFCB', '#2E2118', '#5A4636'
GOLD, GRUEN, ROT, HOLZ = '#C8922E', '#2F4A2B', '#A8322B', '#6B4428'
HELLGOLD = '#E6B455'
HOEFE = [
    dict(slug='backhof-kornblum', name='Backhof Kornblum', farbe=GOLD, dunkel='#8A5A12'),
    dict(slug='kernhof-sulmtal', name='Kernhof Sulmtal', farbe=GRUEN, dunkel='#1F3320'),
    dict(slug='obsthof-apfelleiten', name='Obsthof Apfelleiten', farbe=ROT, dunkel='#7A211C'),
    dict(slug='almgrund', name='Almgrund', farbe=HOLZ, dunkel='#4A2E1A'),
]
_fonts = {}


def _font(font, wght):
    k = (font, wght)
    if k not in _fonts:
        f = TTFont(os.path.join(REPO, 'tools/ttf', font + '.ttf'))
        f = instantiateVariableFont(f, {'wght': wght})
        _fonts[k] = (f, f.getGlyphSet(), f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
    return _fonts[k]


def outline(text, size, font='Fraunces', w=600, ls=0):
    f, gs, cmap, hmtx, upm = _font(font, w)
    s = size / upm
    x, d = 0.0, []
    for ch in text:
        g = cmap.get(ord(ch))
        if g is None:
            raise SystemExit('Zeichen fehlt: %r in %s' % (ch, font))
        pen = SVGPathPen(gs, lambda v: ('%.1f' % v).rstrip('0').rstrip('.'))
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        d.append(pen.getCommands())
        x += hmtx[g][0] * s + ls
    return x - ls, ' '.join(p for p in d if p)


def tw(text, size, font='Fraunces', w=600, ls=0):
    return outline(text, size, font, w, ls)[0]


def tx(x, y, text, size, fill=BRAUN, font='Fraunces', w=600, a='m', ls=0, rot=0, extra=''):
    """Text als Pfad. a: l/m/r Ausrichtung."""
    width, d = outline(text, size, font, w, ls)
    dx = {'l': 0, 'm': -width / 2, 'r': -width}[a]
    tr = 'translate(%.1f,%.1f)' % (x, y)
    if rot:
        tr += ' rotate(%s)' % rot
    tr += ' translate(%.1f,0)' % dx if dx else ''
    return '<path transform="%s" fill="%s" %sd="%s"/>' % (tr, fill, extra, d)


def fit(text, maxw, size, font='Fraunces', w=600, ls=0):
    """Groesste Schriftgroesse <= size, die in maxw passt."""
    cur = tw(text, size, font, w, ls)
    return size if cur <= maxw else size * maxw / cur


def caps(x, y, text, size, fill=BRAUN, a='m', w=700, ls=None):
    return tx(x, y, text.upper(), size, fill, 'SourceSans3', w, a, size * 0.14 if ls is None else ls)


def inline(path, x, y, w=None, h=None, a='l'):
    """SVG-Datei als verschachteltes <svg> einbetten (keine externe Referenz)."""
    s = open(path if path.startswith('/') else SITE + '/' + path, encoding='utf-8').read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    inner = re.sub(r'^.*?<svg[^>]*>', '', s, count=1, flags=re.S)
    inner = re.sub(r'</svg>\s*$', '', inner)
    inner = re.sub(r'<title>.*?</title>', '', inner, flags=re.S)
    if w is None:
        w = h * vb[2] / vb[3]
    if h is None:
        h = w * vb[3] / vb[2]
    if a == 'm':
        x -= w / 2
    elif a == 'r':
        x -= w
    return '<svg x="%.1f" y="%.1f" width="%.1f" height="%.1f" viewBox="%s">%s</svg>' % (
        x, y, w, h, ' '.join('%g' % v for v in vb), inner.strip())


def eventlogo(x, y, h, neg=False, a='l'):
    return inline('assets/brand/logo-negativ.svg' if neg else 'assets/brand/logo.svg', x, y, h=h, a=a)


def hoflogo(i, x, y, w=None, h=None, neg=True, a='l'):
    return inline('firmen/%s/%s.svg' % (HOEFE[i]['slug'], 'logo-negativ' if neg else 'logo'), x, y, w, h, a)


def hofsignet(i, x, y, h):
    return inline('firmen/%s/signet.svg' % HOEFE[i]['slug'], x, y, h=h)


def arc(cx, cy, r, a0, a1, col, sw, op=1):
    p0 = (cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0)))
    p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
    return '<path d="M%.1f %.1fA%s %s 0 0 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round"%s/>' % (
        p0[0], p0[1], r, r, p1[0], p1[1], col, sw, '' if op == 1 else ' opacity="%s"' % op)


def bogen(cx, cy, r, sw, cols=(GOLD, GRUEN, ROT, HOLZ), ops=(1, 1, 1, 1)):
    """Die vier Hof-Boegen des Signets (oben links Gold, im Uhrzeigersinn)."""
    out = []
    for k, a0 in enumerate((194, 284, 14, 104)):
        out.append(arc(cx, cy, r, a0, a0 + 62, cols[k], sw, ops[k]))
    return ''.join(out)


def teller(cx, cy, r, fill=PAPIER, ring=GOLD, cols=(GOLD, GRUEN, ROT, HOLZ), ops=(1, 1, 1, 1), schatten=None):
    """Teller von oben + 4 Boegen: das Serienmotiv (= vergroessertes Signet)."""
    sw = r * 0.085
    s = bogen(cx, cy, r * 1.17, sw, cols, ops)
    if schatten:
        s += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (cx + r * .03, cy + r * .045, r, schatten)
    s += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (cx, cy, r, fill)
    s += '<circle cx="%s" cy="%s" r="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (cx, cy, r * .9, ring, max(1.2, r * .008))
    return s


def g(inner, x=0, y=0, sc=1, rot=0):
    t = 'translate(%s,%s)' % (x, y)
    if rot:
        t += ' rotate(%s)' % rot
    if sc != 1:
        t += ' scale(%s)' % sc
    return '<g transform="%s">%s</g>' % (t, inner)


# ---------------------------------------------------------------- Illustrationen
# Alle um (0,0) zentriert, Breite ca. 380, kraeftige Kontur wie am Backhof-Plakat.
K = '#3A2416'  # Konturfarbe


def striezel(n=6, seed=3):
    rnd = random.Random(seed)
    parts = []
    step = 60
    items = []
    for i in range(n):
        t = (i - (n - 1) / 2) / ((n - 1) / 2)
        sc = 1 - 0.30 * t * t
        x = (i - (n - 1) / 2) * step
        items.append((x - 13, -17 * sc, -40, sc))
        items.append((x + 13, 19 * sc, 40, sc))
    # Enden
    parts.append('<ellipse cx="%s" cy="2" rx="26" ry="20" fill="#D9A04C" stroke="#7A4619" stroke-width="6"/>' % (-(n / 2) * step - 2))
    parts.append('<ellipse cx="%s" cy="2" rx="26" ry="20" fill="#D9A04C" stroke="#7A4619" stroke-width="6"/>' % ((n / 2) * step + 2))
    for (x, y, r, sc) in items:
        z = ''
        for _ in range(5):
            zx, zy = rnd.uniform(-22, 20), rnd.uniform(-9, 5)
            z += '<rect x="%.1f" y="%.1f" width="5.2" height="3.6" rx="1.2" fill="#FFFDF7" transform="rotate(%d %.1f %.1f)"/>' % (zx, zy, rnd.randint(0, 90), zx, zy)
        parts.append('<g transform="translate(%.1f,%.1f) rotate(%s) scale(%.2f)"><ellipse rx="50" ry="29" fill="#D9A04C" stroke="#7A4619" stroke-width="6"/><ellipse cx="-4" cy="-8" rx="29" ry="10" fill="#EBBE72"/>%s</g>' % (x, y, r, sc, z))
    return '<ellipse cx="4" cy="52" rx="185" ry="20" fill="#E9DFCB"/>' + ''.join(parts)


def kern(x, y, rot, sc=1, fill=GRUEN):
    return '<g transform="translate(%s,%s) rotate(%s) scale(%s)"><path d="M0 -17C10 -9 12 6 7 14C4 18 -4 18 -7 14C-12 6 -10 -9 0 -17Z" fill="%s" stroke="#16240F" stroke-width="3"/><path d="M-1 -8C3 -2 3 5 1 9" fill="none" stroke="#6E8F5A" stroke-width="2.4" stroke-linecap="round"/></g>' % (x, y, rot, sc, fill)


def kuerbis(x=0, y=0, sc=1):
    return g('''<ellipse cx="0" cy="62" rx="100" ry="12" fill="#E9DFCB"/>
<path d="M-6 -52C-8 -68 -2 -80 10 -86L18 -76C10 -72 8 -62 9 -52Z" fill="#4E6B3A" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<ellipse cx="-52" cy="6" rx="42" ry="56" fill="#D9A23A" stroke="%s" stroke-width="6"/>
<ellipse cx="52" cy="6" rx="42" ry="56" fill="#D9A23A" stroke="%s" stroke-width="6"/>
<ellipse cx="-22" cy="6" rx="38" ry="60" fill="#E2AE48" stroke="%s" stroke-width="6"/>
<ellipse cx="22" cy="6" rx="38" ry="60" fill="#E2AE48" stroke="%s" stroke-width="6"/>
<ellipse cx="0" cy="7" rx="26" ry="61" fill="#EBBE62" stroke="%s" stroke-width="6"/>
<path d="M-60 -22C-66 -8 -66 14 -60 30" fill="none" stroke="#4E6B3A" stroke-width="7" stroke-linecap="round"/>
<path d="M60 -22C66 -8 66 14 60 30" fill="none" stroke="#4E6B3A" stroke-width="7" stroke-linecap="round"/>
<path d="M-6 -34C-9 -14 -9 22 -6 44" fill="none" stroke="#FBE3A4" stroke-width="6" stroke-linecap="round"/>''' % ((K,) * 6), x, y, sc)


def flasche(x=0, y=0, sc=1, glas='#1C2A18', kappe=GOLD, etikett=PAPIER, akzent=GRUEN, motiv='kern', glanz='#44603A'):
    """Schlanke Flasche, Fuss bei y=0, Hoehe ca. 300."""
    m = {
        'kern': '<path d="M0 -122C13 -110 15 -92 9 -82C5 -76 -5 -76 -9 -82C-15 -92 -13 -110 0 -122Z" fill="%s"/><path d="M0 -106C5 -98 5 -92 0 -87C-5 -92 -5 -98 0 -106Z" fill="%s"/>' % (akzent, HELLGOLD),
        'apfel': '<path d="M0 -112C-7 -119 -20 -115 -20 -101C-20 -88 -10 -79 0 -83C10 -79 20 -88 20 -101C20 -115 7 -119 0 -112Z" fill="%s"/><path d="M0 -112C0 -118 2 -122 5 -125" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (akzent, K),
    }[motiv]
    return g('''<path d="M-17 -300H17V-232C17 -205 44 -196 44 -160V-14C44 -6 38 0 30 0H-30C-38 0 -44 -6 -44 -14V-160C-44 -196 -17 -205 -17 -232Z" fill="%s" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-31 -170C-31 -184 -24 -190 -18 -198" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>
<rect x="-21" y="-306" width="42" height="40" rx="5" fill="%s" stroke="%s" stroke-width="6"/>
<rect x="-41" y="-142" width="82" height="96" fill="%s"/>
<path d="M-41 -134H41M-41 -54H41" stroke="%s" stroke-width="3"/>
%s
<path d="M-18 -66H18" stroke="%s" stroke-width="4" stroke-linecap="round"/>''' % (glas, K, glanz, kappe, K, etikett, akzent, m, akzent), x, y, sc)


def kernoel():
    s = '<ellipse cx="0" cy="118" rx="190" ry="20" fill="#E9DFCB"/>'
    s += kuerbis(78, 52, 1.0)
    s += flasche(-62, 118, 0.98)
    for (x, y, r, c) in [(-150, 104, -60, 1.25), (-128, 126, 30, 1.2), (20, 134, 80, 1.25), (140, 132, -75, 1.2), (172, 116, 20, 1.15), (-6, 112, -20, 1.1)]:
        s += kern(x, y, r, c)
    return s


def apfel(x=0, y=0, sc=1, fill=ROT):
    return g('''<path d="M0 -30C-22 -52 -68 -42 -68 6C-68 52 -34 82 0 68C34 82 68 52 68 6C68 -42 22 -52 0 -30Z" fill="%s" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-46 -4C-46 -20 -36 -28 -28 -30" fill="none" stroke="#D9756C" stroke-width="8" stroke-linecap="round"/>
<path d="M0 -30C0 -48 4 -58 12 -68" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>
<path d="M10 -52C24 -76 50 -74 58 -68C50 -44 26 -40 10 -52Z" fill="#5E7F35" stroke="%s" stroke-width="5" stroke-linejoin="round"/>''' % (fill, K, K, K), x, y, sc)


def glas(x=0, y=0, sc=1, saft='#E7A79B', schaum='#F8DCD5'):
    """Henkelloses Mostglas, Fuss bei y=0."""
    return g('''<path d="M-52 -150H52L42 -8C41 -3 37 0 32 0H-32C-37 0 -41 -3 -42 -8Z" fill="#FBF7EE" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-47.5 -112H47.5L40.5 -11C40 -7 37 -4.5 33 -4.5H-33C-37 -4.5 -40 -7 -40.5 -11Z" fill="%s"/>
<path d="M-47.5 -112C-30 -122 -16 -104 0 -112C16 -120 32 -104 47.5 -112V-106H-47.5Z" fill="%s"/>
<circle cx="-14" cy="-64" r="5" fill="%s"/><circle cx="12" cy="-84" r="4" fill="%s"/><circle cx="18" cy="-44" r="6" fill="%s"/><circle cx="-22" cy="-30" r="3.5" fill="%s"/><circle cx="-2" cy="-34" r="3" fill="%s"/>
<path d="M-36 -96L-31 -30" stroke="#FBF7EE" stroke-width="6" stroke-linecap="round" opacity=".55"/>''' % (K, saft, schaum, schaum, schaum, schaum, schaum, schaum), x, y, sc)


def sturm():
    s = '<ellipse cx="0" cy="118" rx="190" ry="20" fill="#E9DFCB"/>'
    s += flasche(-96, 118, 0.98, glas='#31502E', kappe=ROT, etikett=PAPIER, akzent=ROT, motiv='apfel', glanz='#5F8457')
    s += glas(18, 118, 1.12)
    s += apfel(128, 62, 0.82)
    return s


def kaese(x=0, y=0, sc=1):
    """Kaesekeil, Standlinie y=0."""
    return g('''<path d="M-110 0V-52L60 -112L110 -62V0Z" fill="#E9B844" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-110 -52L60 -112L110 -62Z" fill="#F4D272" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-110 -52H110" stroke="%s" stroke-width="6"/>
<circle cx="-62" cy="-24" r="12" fill="#C9962A"/><circle cx="-8" cy="-32" r="8" fill="#C9962A"/><circle cx="34" cy="-20" r="14" fill="#C9962A"/><circle cx="78" cy="-34" r="7" fill="#C9962A"/><circle cx="-28" cy="-12" r="5" fill="#C9962A"/>
<ellipse cx="30" cy="-80" rx="14" ry="6" fill="#E3B23C" transform="rotate(-18 30 -80)"/>''' % (K, K, K), x, y, sc)


def speck(x=0, y=0, sc=1):
    """Speckseite mit Scheibe, Standlinie y=0."""
    return g('''<path d="M-90 -74C-90 -84 -82 -90 -72 -90H72C82 -90 90 -84 90 -74V-14C90 -6 84 0 76 0H-76C-84 0 -90 -6 -90 -14Z" fill="#B6524A" stroke="%s" stroke-width="6" stroke-linejoin="round"/>
<path d="M-87 -72C-50 -62 -20 -80 20 -70C50 -62 70 -72 87 -68V-56C60 -60 40 -50 10 -56C-30 -64 -60 -50 -87 -58Z" fill="#F6E6D2"/>
<path d="M-87 -34C-50 -26 -10 -42 30 -32C55 -26 72 -34 87 -30V-20C60 -24 40 -14 10 -20C-30 -28 -60 -14 -87 -22Z" fill="#F6E6D2"/>
<path d="M-90 -74C-90 -84 -82 -90 -72 -90H72C82 -90 90 -84 90 -74V-78H-90Z" fill="#5A2E1C"/>
<path d="M-90 -74C-90 -84 -82 -90 -72 -90H72C82 -90 90 -84 90 -74V-14C90 -6 84 0 76 0H-76C-84 0 -90 -6 -90 -14Z" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/>''' % (K, K), x, y, sc)


def brettl(w=400, y=0):
    """Holzbrettl von vorne (flach) als Standflaeche."""
    return '''<rect x="%s" y="%s" width="%s" height="22" rx="11" fill="#B98552" stroke="%s" stroke-width="6"/>
<path d="M%s %sH%s" stroke="#8C5F36" stroke-width="3" stroke-linecap="round"/>''' % (-w / 2, y, w, K, -w / 2 + 30, y + 11, w / 2 - 60)


def kaeseplatte():
    s = '<ellipse cx="0" cy="124" rx="200" ry="18" fill="#E9DFCB"/>'
    s += brettl(430, 92)
    s += speck(112, 92, 0.86)
    s += kaese(-84, 92, 1.0)
    # Kraeuterzweig
    s += '<g transform="translate(-176,10) rotate(-30)" fill="none" stroke="#5E7F35" stroke-width="5" stroke-linecap="round"><path d="M0 40V-30"/><path d="M0 20L-14 8M0 20L14 8M0 2L-13 -10M0 2L13 -10M0 -16L-10 -26M0 -16L10 -26"/></g>'
    return s


def korb():
    """Jausenpaket im Holzkorb."""
    s = '<ellipse cx="0" cy="136" rx="200" ry="20" fill="#E9DFCB"/>'
    # Henkel
    s += '<path d="M-150 -6C-150 -190 150 -190 150 -6" fill="none" stroke="%s" stroke-width="26" stroke-linecap="round"/><path d="M-150 -6C-150 -190 150 -190 150 -6" fill="none" stroke="#B98552" stroke-width="14" stroke-linecap="round"/>' % K
    # Inhalt
    s += flasche(-92, 40, 0.78)
    s += flasche(94, 40, 0.74, glas='#31502E', kappe=ROT, akzent=ROT, motiv='apfel', glanz='#5F8457')
    s += g(striezel(4, 5).split('/>', 1)[1], -4, -66, 0.7, -8)
    s += kaese(-44, 22, 0.62)
    s += speck(50, 22, 0.56)
    # Leinentuch
    s += '<path d="M-176 -6C-150 10 -120 -16 -90 2C-60 18 -30 -14 0 2C30 18 60 -14 90 2C120 18 150 -10 176 -6V40H-176Z" fill="#FBF7EE" stroke="%s" stroke-width="6" stroke-linejoin="round"/>' % K
    # Korb
    s += '<path d="M-180 14H180L152 124C150 132 143 136 136 136H-136C-143 136 -150 132 -152 124Z" fill="#C99A63" stroke="%s" stroke-width="6" stroke-linejoin="round"/>' % K
    w = ''
    for r in range(4):
        y = 30 + r * 26
        half = 172 - r * 6.6
        n = 9
        for c in range(n):
            if (c + r) % 2 == 0:
                x0 = -half + c * (2 * half / n)
                w += '<rect x="%.1f" y="%.1f" width="%.1f" height="16" rx="6" fill="#B07E45"/>' % (x0 + 3, y, 2 * half / n - 6)
    s += w
    s += '<rect x="-190" y="4" width="380" height="24" rx="12" fill="#B98552" stroke="%s" stroke-width="6"/>' % K
    # Masche
    s += '<g transform="translate(0,16)"><path d="M0 0C-26 -22 -46 -18 -44 0C-46 18 -26 22 0 0C26 -22 46 -18 44 0C46 18 26 22 0 0Z" fill="%s" stroke="%s" stroke-width="5" stroke-linejoin="round"/><circle r="8" fill="%s" stroke="%s" stroke-width="5"/></g>' % (ROT, K, ROT, K)
    return s


def stempel(x, y, r, col, voll=True):
    s = '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%.1f" stroke-dasharray="%.1f %.1f"/>' % (
        x, y, r, PAPIER if not voll else col, col, r * .09, r * .2, r * .16)
    if voll:
        s = '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, col)
        s += '<circle cx="%s" cy="%s" r="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (x, y, r * .8, CREME, r * .06)
        s += '<path d="M%.1f %.1fl%.1f %.1fl%.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round" stroke-linejoin="round"/>' % (
            x - r * .36, y + r * .02, r * .26, r * .28, r * .46, r * -.56, CREME, r * .16)
    return s


def passkarte(voll=(1, 1, 1, 0)):
    """Genuss-Pass, 420 x 270, zentriert."""
    s = '<rect x="-204" y="-128" width="420" height="270" rx="18" fill="#1A120C" opacity=".28"/>'
    s += '<rect x="-210" y="-135" width="420" height="270" rx="18" fill="%s"/>' % PAPIER
    s += '<rect x="-210" y="-135" width="420" height="270" rx="18" fill="none" stroke="%s" stroke-width="3"/>' % GOLD
    s += '<rect x="-196" y="-121" width="392" height="242" rx="10" fill="none" stroke="%s" stroke-width="1.5" stroke-dasharray="2 5" stroke-linecap="round"/>' % HOLZ
    s += tx(0, -72, 'Genuss-Pass', 44, BRAUN, 'Fraunces-Italic', 600)
    s += caps(0, -44, '4 Stempel · 1 Los', 13, HOLZ)
    cols = (GOLD, GRUEN, ROT, HOLZ)
    for i in range(4):
        s += stempel(-141 + i * 94, 22, 37, cols[i], voll[i])
    s += '<path d="M-170 88H-20M10 88H170" stroke="%s" stroke-width="2"/>' % '#B9A88C'
    s += caps(-170, 106, 'Name', 10, WEICH, 'l', 600) + caps(10, 106, 'E-Mail', 10, WEICH, 'l', 600)
    return s


def blatt(x, y, rot=0, sc=1, col=HOLZ, op=.5):
    return '<g transform="translate(%s,%s) rotate(%s) scale(%s)" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="%s"><path d="M0 -30C13 -22 19 -4 16 12C14 24 7 30 0 30C-7 30 -14 24 -16 12C-19 -4 -13 -22 0 -30Z"/><path d="M0 -19C8 -13 11 0 9 10C8 17 4 21 0 21C-4 21 -8 17 -9 10C-11 0 -8 -13 0 -19Z"/></g>' % (x, y, rot, sc, col, op)


def aehre(x, y, rot=0, sc=1, col=HOLZ, op=.5):
    return '<g transform="translate(%s,%s) rotate(%s) scale(%s)" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="%s"><path d="M0 32V-8"/><path d="M0 18q-13 -3 -12 -16q11 3 12 16"/><path d="M0 18q13 -3 12 -16q-11 3 -12 16"/><path d="M0 5q-13 -3 -12 -16q11 3 12 16"/><path d="M0 5q13 -3 12 -16q-11 3 -12 16"/><path d="M0 -8q-13 -3 -12 -16q11 3 12 16"/><path d="M0 -8q13 -3 12 -16q-11 3 -12 16"/><path d="M0 -8C-6 -16 -5 -25 0 -32C5 -25 6 -16 0 -8"/></g>' % (x, y, rot, sc, col, op)


def apfelkontur(x, y, rot=0, sc=1, col=HOLZ, op=.5):
    return '<g transform="translate(%s,%s) rotate(%s) scale(%s)" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="%s"><path d="M0 -9C-8 -17 -24 -13 -24 3C-24 19 -12 29 0 25C12 29 24 19 24 3C24 -13 8 -17 0 -9Z"/><path d="M0 -9C0 -17 2 -22 5 -26"/><path d="M4 -19C10 -28 19 -27 22 -25C19 -16 10 -15 4 -19Z"/></g>' % (x, y, rot, sc, col, op)


def striezelkontur(x, y, rot=0, sc=1, col=HOLZ, op=.5):
    return '<g transform="translate(%s,%s) rotate(%s) scale(%s)" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity="%s"><path d="M0 -32C12 -32 17 -16 17 0C17 16 12 32 0 32C-12 32 -17 16 -17 0C-17 -16 -12 -32 0 -32Z"/><path d="M-15 -8C-5 -6 5 -24 15 -22"/><path d="M-15 7C-5 9 5 -9 15 -7"/><path d="M-15 22C-5 24 5 6 15 8"/></g>' % (x, y, rot, sc, col, op)


def svg(w, h, body, label, extra=''):
    label = label.replace('&', '&amp;')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %s %s" role="img" aria-label="%s"%s>\n<title>%s</title>\n%s\n</svg>\n' % (w, h, label, extra, label, body)


def save(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    assert '<text' not in s and 'font-family' not in s and 'href' not in s, path
    ids = re.findall(r'\bid="([^"]+)"', s)
    assert len(ids) == len(set(ids)), ('doppelte id', path, ids)
    open(path, 'w', encoding='utf-8').write(s)
    print('ok', path.replace(SITE + '/', ''), len(s) // 1024, 'kB')
