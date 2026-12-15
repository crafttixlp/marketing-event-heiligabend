#!/usr/bin/env python3
# Generator: Siegel, Etiketten, Verpackungen Backhof Kornblum
import os, math, random
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ROOT = '/home/claude/marketing-event-heiligabend'
OUT = ROOT + '/site/firmen/backhof-kornblum'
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
LOBES = [(118.33, -7.44, 34.44, 19.99, 40), (-118.33, -7.44, 34.44, 19.99, 40), (-94.67, 13.61, 42.34, 24.58, -40), (-71, -11.47, 49.13, 28.53, 40), (-47.33, 16.99, 54.68, 31.75, -40), (-23.67, -14.11, 58.76, 34.12, 40), (0, 18.66, 60.76, 35.28, -40), (23.67, -14.11, 58.76, 34.12, 40), (47.33, 16.99, 54.68, 31.75, -40), (71, -11.47, 49.13, 28.53, 40), (94.67, 13.61, 42.34, 24.58, -40)]
def signet(fill, gap, sw=7):
    o = f'<ellipse rx="178" ry="126" fill="{fill}"/><ellipse rx="165" ry="113" fill="none" stroke="{gap}" stroke-width="3.5"/>'
    for cx, cy, rx, ry, r in LOBES:
        o += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({r} {cx} {cy})" fill="{fill}" stroke="{gap}" stroke-width="{sw}"/>'
    return o
def kornblume(fill, s=1):
    p = ''.join(f'<path transform="rotate({a})" d="M0 -3.6L-3.9 -12.4L-1.3 -10.4L0 -13L1.3 -10.4L3.9 -12.4Z"/>' for a in range(0, 360, 45))
    return f'<g fill="{fill}" transform="scale({s})">{p}<circle r="2.6"/></g>'
def aehre(col, s=1):
    o = f'<path d="M0 34V-6" stroke="{col}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
    for i, y in enumerate([14, 3, -8, -19]):
        for sg in (-1, 1):
            o += f'<ellipse cx="{sg*7.5}" cy="{y}" rx="4.3" ry="8.5" transform="rotate({sg*28} {sg*7.5} {y})" fill="{col}"/>'
    o += f'<ellipse cx="0" cy="-30" rx="4.3" ry="9" fill="{col}"/>'
    return f'<g transform="scale({s})">{o}</g>'
def zopf_icon(col, s=1, n=5, sw=2.2):
    o = ''
    for i in range(n):
        u = i - (n - 1) / 2; f = 1 - 0.3 * (abs(u) / ((n - 1) / 2)) ** 1.6
        cx = u * 13; cy = (5 if i % 2 == 0 else -4) * f; r = -40 if i % 2 == 0 else 40
        o += f'<ellipse cx="{n1(cx)}" cy="{n1(cy)}" rx="{n1(17*f)}" ry="{n1(9.5*f)}" transform="rotate({r} {n1(cx)} {n1(cy)})"/>'
    return f'<g transform="scale({s})" fill="none" stroke="{col}" stroke-width="{sw}">{o}</g>'

# ---------- Siegel (Radius 150 um 0,0) ----------
def siegel(kind):
    if kind == 'handgeflochten':
        c = GOLDD; N = 40; R = 144; pts = []
        d = ''
        for i in range(N):
            a0 = 2 * math.pi * i / N; a1 = 2 * math.pi * (i + 1) / N
            x0, y0 = R * math.cos(a0), R * math.sin(a0); x1, y1 = R * math.cos(a1), R * math.sin(a1)
            d += ('M%s %s' % (n1(x0), n1(y0)) if i == 0 else '') + 'A12 12 0 0 1 %s %s' % (n1(x1), n1(y1))
        o = f'<path d="{d}Z" fill="{PAPIER}" stroke="{c}" stroke-width="4"/>'
        o += f'<circle r="129" fill="none" stroke="{c}" stroke-width="1.6"/><circle r="87" fill="none" stroke="{c}" stroke-width="1.6"/>'
        o += arc('MIT DER HAND GEFLOCHTEN', 101, size=15.5, ls=3.2, fill=c)
        o += arc('MIT ZEIT GEBACKEN', 112.5, size=15.5, ls=3.2, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*107.5},10)">{kornblume(c, .75)}</g>'
        o += f'<g transform="translate(0,-40)">{zopf_icon(c, 1.5, 5, 2.4)}</g>'
        o += T(0, 12, 'Hand', 'Fraunces-Italic', 600, 31, BROWN) + T(0, 43, 'geflochten', 'Fraunces-Italic', 600, 27, BROWN)
        o += f'<path d="M-30 58H30" stroke="{c}" stroke-width="1.6"/>'
        return o
    if kind == 'steiermark':
        c = BROWN
        o = f'<circle r="146" fill="{PAPIER}" stroke="{c}" stroke-width="5"/><circle r="135.5" fill="none" stroke="{c}" stroke-width="1.5"/>'
        o += arc('MEHL AUS STEIRISCHEM GETREIDE', 104, size=15, ls=2.6, fill=c)
        o += arc('BACKHOF KORNBLUM', 115.5, size=15, ls=2.6, fill=c, bottom=True)
        for sg in (-1, 1): o += f'<g transform="translate({sg*110},22)">{kornblume(GOLDD, .8)}</g>'
        o += f'<circle r="92" fill="{c}"/><circle r="85" fill="none" stroke="{GOLD}" stroke-width="1.4"/>'
        o += f'<g transform="translate(0,-47)">{aehre(GOLD, .78)}</g>'
        o += T(0, 8, 'Aus der', 'Caveat', 600, 27, CREME) + T(0, 40, 'Steiermark', 'Fraunces', 600, 27.5, CREME)
        o += T(0, 62, 'ÖSTERREICH', 'SourceSans3', 700, 9.5, GOLD, ls=3)
        return o
    if kind == 'bio':
        c = GREEN
        o = f'<circle r="146" fill="{c}"/><circle r="137" fill="none" stroke="{CREME}" stroke-width="1.5"/>'
        o += arc('KONTROLLIERT BIOLOGISCH', 104, size=15.5, ls=3, fill=CREME)
        o += arc('AUS BIO-LANDWIRTSCHAFT', 115.5, size=15.5, ls=3, fill=CREME, bottom=True)
        for sg in (-1, 1): o += f'<circle cx="{sg*110}" cy="8" r="3.2" fill="{CREME}"/>'
        o += f'<circle r="90" fill="{PAPIER}"/><circle r="83" fill="none" stroke="{c}" stroke-width="1.4"/>'
        # Keimling
        o += f'<g transform="translate(0,-34)" fill="{c}"><path d="M0 16V-6" stroke="{c}" stroke-width="2.6" stroke-linecap="round" fill="none"/><path d="M0 -4C-4 -18 -18 -22 -27 -19C-25 -8 -14 0 0 -4Z"/><path d="M1 2C6 -10 17 -13 25 -10C22 0 12 6 1 2Z"/></g>'
        o += T(0, 34, 'BIO', 'Fraunces', 700, 56, c, ls=2)
        o += T(0, 56, 'vom Feld bis zum Laib', 'Caveat', 600, 17, BROWN)
        return o
def svg(vb, body, label, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}">\n<title>{label}</title>\n' + (f'<defs>{defs}</defs>\n' if defs else '') + body + '\n</svg>\n'

# ---------- Produkte ----------
P = [
 dict(slug='allerheiligenstriezel', name='Allerheiligenstriezel', sub='klassisch', acc=GOLD, acct=GOLDD, ink=BROWN, icon='zopf',
      desc=['Flaumiger Germteigzopf, sechsfach geflochten,', 'mit Hagelzucker bestreut.'], inhalt='500 g', seals=['handgeflochten', 'steiermark'],
      zut='[Weizenmehl] (Steiermark), [Milch], [Butter], Zucker, [Eier], Germ, Salz, Zitronenschale, Hagelzucker.', all='Gluten (Weizen), Milch, Ei', halt='4 Tage'),
 dict(slug='nuss-striezel', name='Nuss-Striezel', sub='mit saftiger Walnussfülle', acc='#6E4526', acct='#6E4526', ink=CREME, icon='nuss',
      desc=['Germteigzopf mit saftiger Walnussfülle,', 'fein mit Staubzucker bestäubt.'], inhalt='500 g', seals=['handgeflochten', 'steiermark'],
      zut='[Weizenmehl], [Walnüsse] (18 %), [Milch], [Butter], Zucker, [Eier], Germ, Honig, Zimt, Salz.', all='Gluten (Weizen), Milch, Ei, Schalenfrüchte (Walnuss)', halt='5 Tage'),
 dict(slug='mini-striezel', name='Mini-Striezel', sub='4 Stück zum Teilen', acc='#B8603A', acct='#9C4A28', ink=CREME, icon='mini',
      desc=['Vier kleine Zöpfe zum Teilen –', 'für Kinder und als Patengeschenk.'], inhalt='4 × 60 g (240 g)', seals=['handgeflochten', 'steiermark'],
      zut='[Weizenmehl] (Steiermark), [Milch], [Butter], Zucker, [Eier], Germ, Salz, Zitronenschale, Hagelzucker.', all='Gluten (Weizen), Milch, Ei', halt='3 Tage'),
 dict(slug='allerseelenwecken', name='Allerseelenwecken', sub='mit Rosinen & Anis', acc='#6A3B4F', acct='#6A3B4F', ink=CREME, icon='wecken',
      desc=['Traditioneller Germwecken mit Rosinen,', 'wie man ihn zu Allerseelen verschenkt hat.'], inhalt='250 g', seals=['handgeflochten', 'steiermark'],
      zut='[Weizenmehl], [Milch], [Butter], Zucker, Rosinen (8 %), [Eier], Germ, Salz, Anis.', all='Gluten (Weizen), Milch, Ei', halt='3 Tage'),
 dict(slug='kuerbiskernbrot', name='Kürbiskernbrot', sub='Bio · mit Natursauerteig', acc=GREEN, acct=GREEN, ink=CREME, icon='kern',
      desc=['Roggen-Weizen-Mischbrot mit gerösteten', 'steirischen Kürbiskernen. 20 Stunden Teigruhe.'], inhalt='750 g', seals=['bio', 'steiermark'],
      zut='[Roggenmehl]*, [Weizenmehl]*, Wasser, Natursauerteig ([Roggen]*), Kürbiskerne* (12 %), Salz, Brotgewürz*. *aus biologischer Landwirtschaft', all='Gluten (Roggen, Weizen)', halt='5 Tage'),
]
def icon(kind, col):
    if kind == 'zopf': return zopf_icon(col, .9, 5, 2.2)
    if kind == 'mini':
        return f'<g fill="none" stroke="{col}" stroke-width="2">' + ''.join(f'<g transform="translate({x},0) rotate(90)">{zopf_icon(col, .42, 5, 4.2)}</g>' for x in (-24, -8, 8, 24)) + '</g>'
    if kind == 'nuss':
        return f'<g fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round"><path d="M0 -13C10 -13 15 -6 15 1C15 9 8 14 0 14C-8 14 -15 9 -15 1C-15 -6 -10 -13 0 -13Z"/><path d="M0 -13V14"/><path d="M-5 -7C-10 -4 -9 0 -6 2C-10 4 -9 8 -5 9"/><path d="M5 -7C10 -4 9 0 6 2C10 4 9 8 5 9"/></g>'
    if kind == 'wecken':
        return f'<g fill="none" stroke="{col}" stroke-width="2.1" stroke-linecap="round"><path d="M-30 1C-20 -15 20 -15 30 1C20 15 -20 15 -30 1Z"/><path d="M-13 -5L-7 6M-3 -6L3 6M7 -5L13 6"/></g>'
    if kind == 'kern':
        s = ''.join(f'<g transform="translate({x},{y}) rotate({r})"><path d="M0 -13C7 -8 7 6 0 13C-7 6 -7 -8 0 -13Z"/><path d="M0 -7V7"/></g>' for x, y, r in ((-17, 2, -35), (0, 0, 0), (17, 2, 35)))
        return f'<g fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round">{s}</g>'
FW, FH, HH = 440, 380, 100
def front(p, header=True):
    """Schauseite 440x380 (ohne Hintergrund-Papier; Header optional)."""
    o = ''
    if header: o += f'<rect width="{FW}" height="{HH}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate(220,41) scale(.215)">{signet(p["ink"], p["acc"], 8)}</g>'
    o += T(220, 86, 'BACKHOF KORNBLUM', 'SourceSans3', 700, 11.5, p['ink'], ls=3.4)
    o += T(220, 163, p['name'], 'Fraunces', 600, 47, BROWN, maxw=392)
    o += T(220, 201, p['sub'], 'Caveat', 700, 30, p['acct'])
    o += f'<path d="M62 229H176M264 229H378" stroke="{GOLDD}" stroke-width="1.3"/><g transform="translate(220,229)">{icon(p["icon"], p["acct"])}</g>'
    o += T(220, 266, p['desc'][0], 'Fraunces-Italic', 400, 15.5, BROWNW) + T(220, 287, p['desc'][1], 'Fraunces-Italic', 400, 15.5, BROWNW)
    wd = tpath('Fraunces', 600, 20, p['inhalt'])[0] + 44
    o += f'<rect x="{n1(220-wd/2)}" y="309" width="{n1(wd)}" height="36" rx="18" fill="none" stroke="{BROWN}" stroke-width="1.6"/>' + T(220, 334, p['inhalt'], 'Fraunces', 600, 20, BROWN)
    return o
LW = 1200
def etikett(p):
    o = f'<rect width="{LW}" height="{FH}" fill="{PAPIER}"/><rect width="{LW}" height="{HH}" fill="{p["acc"]}"/><rect y="{FH-12}" width="{LW}" height="12" fill="{p["acc"]}"/>'
    o += f'<path d="M380 {HH+14}V{FH-26}M820 {HH+14}V{FH-26}" stroke="#CDBE9F" stroke-width="1.2" stroke-dasharray="2 5"/>'
    # links
    o += T(190, 46, 'Mit der Hand geformt.' if p['slug']=='kuerbiskernbrot' else 'Mit der Hand geflochten.', 'Caveat', 700, 27, p['ink']) + T(190, 78, 'Mit Zeit gebacken.', 'Caveat', 700, 27, p['ink'])
    for i, k in enumerate(p['seals']):
        o += f'<g transform="translate({112 + i*156},212) scale(.455)">{siegel(k)}</g>'
    o += T(190, 317, 'Familienbäckerei in 3. Generation · seit 1958', 'Fraunces-Italic', 400, 14.5, BROWNW)
    o += T(190, 341, 'HERKUNFT: STEIERMARK, ÖSTERREICH', 'SourceSans3', 700, 10, GOLDD, ls=2.2)
    # mitte
    o += f'<g transform="translate(380,0)">{front(p, header=False)}</g>'
    # rechts
    o += T(1010, 62, 'Was drin ist', 'Caveat', 700, 32, p['ink'])
    x = 850; y = 130
    o += T(x, y, 'ZUTATEN', 'SourceSans3', 700, 10, GOLDD, 's', ls=2.2); y += 18
    r, y = rich(x, y, 322, p['zut']); o += r; y += 5
    r, y = rich(x, y, 322, 'Enthält: [' + p['all'] + '].'); o += r; y += 9
    o += T(x, y, 'FRISCHE', 'SourceSans3', 700, 10, GOLDD, 's', ls=2.2); y += 18
    r, y = rich(x, y, 322, f'Frisch gebacken, {p["halt"]} haltbar. Trocken bei Raumtemperatur lagern. Inhalt: {p["inhalt"]}.'); o += r
    o += f'<path d="M850 312H1172" stroke="#CDBE9F" stroke-width="1.2"/>'
    o += T(x, 331, 'Backhof Kornblum · Kornblumweg 4 · 8430 Leibnitz', 'SourceSans3', 700, 12.5, BROWN, 's')
    o += T(x, 348, 'Hergestellt in der Steiermark, Österreich', 'SourceSans3', 400, 12, BROWNW, 's')
    o += f'<rect x=".5" y=".5" width="{LW-1}" height="{FH-1}" fill="none" stroke="#D5C7A9"/>'
    return svg(f'0 0 {LW} {FH}', o, f'Etikett {p["name"]} – Backhof Kornblum')

# ---------- Gebäck ----------
PAL = dict(
  hell=dict(l='#EDC27C', b='#D69A48', d='#A9692A', s='#7C4718', hi='#F6DBA4'),
  nuss=dict(l='#D9A765', b='#B87A38', d='#8A5221', s='#5E3312', hi='#EBC78E'),
  roggen=dict(l='#B98549', b='#8F5F2E', d='#63401D', s='#452A12', hi='#D2A46A'))
def grad(id_, pal, extra=''):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"{extra}><stop offset="0" stop-color="{pal["l"]}"/><stop offset=".5" stop-color="{pal["b"]}"/><stop offset="1" stop-color="{pal["d"]}"/></linearGradient>'
def zopf(L, pal, gid, rnd, n=11, sy=1.0, topping='hagel', dens=1.0):
    m = (n - 1) / 2; step = L / (2 * m + 2.7); lobes = []
    for i in range(n):
        u = i - m; f = 1 - 0.433 * (abs(u) / m) ** 1.6
        even = (round(abs(u)) % 2 == 0)
        lobes.append((u * step, (0.788 if even else -0.617) * step * f, 2.567 * step * f, 1.49 * step * f, -40 if even else 40))
    order = [lobes[-1]] + lobes[:-1]
    o = f'<ellipse rx="{n1(L*.455)}" ry="{n1(step*2.0)}" fill="{pal["s"]}"/>'
    for cx, cy, rx, ry, r in order:
        o += f'<g transform="translate({n1(cx)},{n1(cy)}) rotate({r})"><ellipse rx="{n1(rx)}" ry="{n1(ry)}" fill="url(#{gid})" stroke="{pal["s"]}" stroke-width="{n1(step*.2)}"/>'
        o += f'<ellipse cx="{n1(-rx*.08)}" cy="{n1(-ry*.34)}" rx="{n1(rx*.62)}" ry="{n1(ry*.3)}" fill="{pal["hi"]}" opacity=".55"/>'
        o += f'<path d="M{n1(-rx*.55)} {n1(ry*.5)}Q0 {n1(ry*.92)} {n1(rx*.55)} {n1(ry*.5)}" fill="none" stroke="{pal["d"]}" stroke-width="{n1(step*.14)}" stroke-linecap="round" opacity=".45"/></g>'
    def rp():
        cx, cy, rx, ry, r = rnd.choice(lobes[1:-1]); a = rnd.uniform(0, 6.283); q = math.sqrt(rnd.random()) * .72
        lx, ly = rx * q * math.cos(a), ry * q * math.sin(a); c, s = math.cos(math.radians(r)), math.sin(math.radians(r))
        return cx + lx * c - ly * s, cy + lx * s + ly * c
    if topping == 'hagel':
        for _ in range(int(L * .26 * dens)):
            x, y = rp(); w = rnd.uniform(.16, .26) * step; h = w * rnd.uniform(.6, .9)
            o += f'<rect x="{n1(x-w/2)}" y="{n1(y-h/2)}" width="{n1(w)}" height="{n1(h)}" rx="{n1(h*.3)}" transform="rotate({rnd.randint(0,180)} {n1(x)} {n1(y)})" fill="#FFFDF7" stroke="#E2D2B4" stroke-width=".7"/>'
    if topping == 'staub':
        for _ in range(int(L * 2.6 * dens)):
            x, y = rp(); r = rnd.uniform(.03, .075) * step
            o += f'<circle cx="{n1(x)}" cy="{n1(y)}" r="{n1(r)}" fill="#FFFFFF" opacity="{rnd.choice([.55,.7,.85])}"/>'
        for cx, cy, rx, ry, r in lobes[1:-1]:
            o += f'<ellipse cx="{n1(cx)}" cy="{n1(cy)}" rx="{n1(rx*.5)}" ry="{n1(ry*.42)}" transform="rotate({r} {n1(cx)} {n1(cy)})" fill="#FFFFFF" opacity=".34"/>'
        for _ in range(int(L * .045)):
            x, y = rp(); s = rnd.uniform(.14, .2) * step
            o += f'<path transform="translate({n1(x)},{n1(y)}) rotate({rnd.randint(0,360)}) scale({n1(s)})" d="M-1 -.5L0 -1L1 -.3L.7 .8L-.6 1Z" fill="#7A4A22" stroke="#4E2C12" stroke-width=".12"/>'
    return f'<g transform="scale(1,{sy})">{o}</g>'
def schatten(id_):
    return f'<radialGradient id="{id_}"><stop offset="0" stop-color="#2E2118" stop-opacity=".34"/><stop offset=".6" stop-color="#2E2118" stop-opacity=".16"/><stop offset="1" stop-color="#2E2118" stop-opacity="0"/></radialGradient>'
def zigzag(x0, x1, y, amp, n, rev=False):
    pts = []
    for i in range(2 * n + 1):
        x = x0 + (x1 - x0) * i / (2 * n); pts.append((x, y + (amp if i % 2 else 0)))
    if rev: pts = pts[::-1]
    return ' '.join(f'L{n1(x)} {n1(y)}' for x, y in pts)
def band(p, x0, x1, y0, s, cx=400, shade=True, orn=True):
    """Banderole: volle Breite x0..x1, Schauseite zentriert, Massstab s."""
    h = FH * s; pw = FW * s
    o = f'<rect x="{x0}" y="{n1(y0+2.5)}" width="{x1-x0}" height="{n1(h+2)}" fill="#2E2118" opacity=".16"/>'
    o += f'<rect x="{x0}" y="{n1(y0)}" width="{x1-x0}" height="{n1(h)}" fill="{PAPIER}"/><rect x="{x0}" y="{n1(y0)}" width="{x1-x0}" height="{n1(HH*s)}" fill="{p["acc"]}"/><rect x="{x0}" y="{n1(y0+h-12*s)}" width="{x1-x0}" height="{n1(12*s)}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(cx-pw/2)},{n1(y0)}) scale({s})">{front(p, header=False)}</g>'
    if orn:
        for xx in ((x0 + cx - pw / 2) / 2, (x1 + cx + pw / 2) / 2):
            if (cx - pw / 2 - x0) > 40:
                o += f'<g transform="translate({n1(xx)},{n1(y0 + (HH*s + h)/2)})" opacity=".8">{kornblume(GOLDD, 1.0*s/.62)}</g><path d="M{n1(xx)} {n1(y0+HH*s+26*s)}V{n1(y0+(HH*s+h)/2-22)}M{n1(xx)} {n1(y0+(HH*s+h)/2+22)}V{n1(y0+h-38*s)}" stroke="{GOLDD}" stroke-width="1" opacity=".55"/>'
    return o
KRAFT = dict(b='#D4B585', l='#E2C89E', d='#B59163', dd='#9A784C', inn='#8E6D44')
def sticker(kind, x, y, d, rot):
    return f'<g transform="translate({x},{y}) rotate({rot})"><circle r="{d/2+2}" cy="2" fill="#2E2118" opacity=".18"/><g transform="scale({d/300})">{siegel(kind)}</g></g>'
def sackerl(p, pal, topping):
    rnd = random.Random(p['slug']); k = KRAFT; u = p['slug'][:2]
    x0, x1, yt, yb = 172, 628, 44, 748
    defs = grad(u + 'c', pal) + schatten(u + 's')
    defs += f'<linearGradient id="{u}k" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{k["d"]}"/><stop offset=".07" stop-color="{k["b"]}"/><stop offset=".5" stop-color="{k["l"]}"/><stop offset=".93" stop-color="{k["b"]}"/><stop offset="1" stop-color="{k["d"]}"/></linearGradient>'
    defs += f'<linearGradient id="{u}i" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#6F5331"/><stop offset="1" stop-color="#A5835A"/></linearGradient>'
    defs += f'<clipPath id="{u}w"><rect x="282" y="150" width="236" height="336" rx="118"/></clipPath>'
    defs += f'<linearGradient id="{u}e" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#2E2118" stop-opacity=".2"/><stop offset=".07" stop-color="#2E2118" stop-opacity="0"/><stop offset=".93" stop-color="#2E2118" stop-opacity="0"/><stop offset="1" stop-color="#2E2118" stop-opacity=".2"/></linearGradient>'
    o = f'<ellipse cx="400" cy="750" rx="285" ry="20" fill="url(#{u}s)"/>'
    o += f'<path d="M{x0} {yt+30}L{x1} {yt+30}L{x1+4} {yb}L{x0-4} {yb}Z" fill="url(#{u}k)"/>'
    o += f'<path d="M{x0+26} 118V{yb}M{x1-26} 118V{yb}" stroke="{k["d"]}" stroke-width="1.4" opacity=".55"/>'
    o += f'<path d="M{x0+8} 300L{x0+26} 330M{x1-8} 410L{x1-26} 440" stroke="{k["d"]}" stroke-width="1.2" opacity=".5"/>'
    # Fenster
    o += f'<rect x="282" y="150" width="236" height="336" rx="118" fill="url(#{u}i)"/>'
    o += f'<g clip-path="url(#{u}w)"><g transform="translate(400,322) rotate(90)"><ellipse cx="4" cy="0" rx="166" ry="80" fill="#3A2614" opacity=".28"/>{zopf(322, pal, u+"c", rnd, 11, 1.08, topping)}</g>'
    o += f'<path d="M282 150L370 150L282 330Z" fill="#fff" opacity=".13"/><path d="M400 150L440 150L300 486L282 486L282 440Z" fill="#fff" opacity=".1"/><path d="M518 300L518 486L440 486Z" fill="#fff" opacity=".07"/></g>'
    o += f'<rect x="282" y="150" width="236" height="336" rx="118" fill="none" stroke="{k["dd"]}" stroke-width="3"/><rect x="278" y="146" width="244" height="344" rx="122" fill="none" stroke="{k["l"]}" stroke-width="2" opacity=".8"/>'
    # Umschlag oben
    o += f'<path d="M{x0-2} 112 {zigzag(x0-2, x1+2, 112, 7, 24)[1:] if False else ""}" fill="none"/>'
    o += f'<path d="M{x0-3} {yt+6}L{x1+3} {yt+6}L{x1+3} 118 {zigzag(x1+3, x0-3, 111, 8, 26)}Z" fill="#2E2118" opacity=".2"/>'
    o += f'<path d="M{x0-3} {yt}L{x1+3} {yt}L{x1+3} 108 {zigzag(x1+3, x0-3, 104, 8, 26)}Z" fill="{k["b"]}"/>'
    o += f'<path d="M{x0-3} {yt}H{x1+3}V{yt+9}H{x0-3}Z" fill="{k["l"]}" opacity=".7"/>'
    o += f'<g transform="translate(400,108)"><circle r="33" cy="2" fill="#2E2118" opacity=".2"/><circle r="32" fill="{p["acc"]}"/><circle r="27.5" fill="none" stroke="{p["ink"]}" stroke-width="1" opacity=".8"/><g transform="scale(.125)">{signet(p["ink"], p["acc"], 9)}</g></g>'
    # Banderole
    s = .62
    o += band(p, x0 - 5, x1 + 5, 506, s)
    o += f'<rect x="{x0-5}" y="506" width="{x1-x0+10}" height="{n1(FH*s)}" fill="url(#{u}e)"/>'
    o += sticker('handgeflochten', 566, 196, 104, 12)
    return svg('0 0 800 800', o, f'{p["name"]} im Papiersackerl mit Sichtfenster – Backhof Kornblum', defs)
def tasse(p):
    rnd = random.Random(p['slug']); k = KRAFT; u = 'mi'; pal = PAL['hell']
    defs = grad(u + 'c', pal) + schatten(u + 's')
    defs += f'<linearGradient id="{u}f" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{k["l"]}"/><stop offset="1" stop-color="{k["b"]}"/></linearGradient>'
    defs += f'<linearGradient id="{u}e" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#2E2118" stop-opacity=".22"/><stop offset=".06" stop-color="#2E2118" stop-opacity="0"/><stop offset=".94" stop-color="#2E2118" stop-opacity="0"/><stop offset="1" stop-color="#2E2118" stop-opacity=".22"/></linearGradient>'
    o = f'<ellipse cx="400" cy="716" rx="350" ry="24" fill="url(#{u}s)"/>'
    # Tasse: Rand hinten (120..680 @150), vorne (70..730 @610), Boden innen
    o += f'<path d="M120 150L680 150L730 610L70 610Z" fill="{k["d"]}"/>'                       # Innenwaende
    o += f'<path d="M146 196L654 196L700 590L100 590Z" fill="{k["inn"]}"/>'                    # Boden
    o += f'<path d="M120 150L680 150L654 196L146 196Z" fill="{k["dd"]}"/>'                      # Rueckwand innen
    o += f'<path d="M146 196L654 196L656 214L144 214Z" fill="#2E2118" opacity=".18"/>'
    o += f'<path d="M120 150L680 150L730 610L70 610Z" fill="none" stroke="{k["l"]}" stroke-width="5" stroke-linejoin="round"/>'
    for i in range(4):
        cx = 205 + i * 130
        o += f'<g transform="translate({cx},{372 + (5 if i%2 else -5)}) rotate({90 + rnd.uniform(-2,2)})"><ellipse cx="6" cy="-7" rx="156" ry="50" fill="#2E2118" opacity=".3"/>{zopf(318, pal, u+"c", rnd, 11, .84, "hagel", .8)}</g>'
    # Banderole ueber die Tasse
    s = .5; y0 = 414; h = FH * s
    xl0, xl1 = 70 + (120 - 70) * (610 - y0) / 460 - 6, 70 + (120 - 70) * (610 - y0 - h) / 460 - 6
    o += f'<clipPath id="{u}b"><path d="M{n1(xl0)} {y0}L{n1(800-xl0)} {y0}L{n1(800-xl1)} {n1(y0+h)}L{n1(xl1)} {n1(y0+h)}Z"/></clipPath>'
    o += f'<path d="M{n1(xl0)} {y0+4}L{n1(800-xl0)} {y0+4}L{n1(800-xl1)} {n1(y0+h+5)}L{n1(xl1)} {n1(y0+h+5)}Z" fill="#2E2118" opacity=".22"/>'
    o += f'<g clip-path="url(#{u}b)">{band(p, 60, 740, y0, s)}<rect x="60" y="{y0}" width="680" height="{n1(h)}" fill="url(#{u}e)"/></g>'
    # Vorderwand
    o += f'<path d="M70 610L730 610L712 716L88 716Z" fill="url(#{u}f)"/><path d="M70 610H730" stroke="{k["l"]}" stroke-width="5" stroke-linecap="round"/>'
    o += f'<path d="M88 716H712" stroke="{k["dd"]}" stroke-width="2"/>'
    o += f'<g transform="translate(400,664) scale(.15)" opacity=".8">{signet(k["dd"], "#DCC096", 8)}</g>'
    o += T(250, 669, 'BACKHOF KORNBLUM', 'SourceSans3', 700, 11, k['dd'], ls=3) + T(550, 669, 'SEIT 1958 · LEIBNITZ', 'SourceSans3', 700, 11, k['dd'], ls=3)
    o += sticker('handgeflochten', 676, 176, 104, 12)
    return svg('0 0 800 800', f'<g transform="translate(0,-33)">{o}</g>', f'{p["name"]} in der Kartontasse mit Banderole – Backhof Kornblum', defs)
def wecken(p):
    rnd = random.Random(7); u = 'aw'; pal = PAL['hell']
    defs = grad(u + 'c', pal) + schatten(u + 's')
    shape = 'M44 408C52 300 220 238 400 238C580 238 748 300 756 408C748 512 580 572 400 572C220 572 52 512 44 408Z'
    defs += f'<clipPath id="{u}l"><path d="{shape}"/></clipPath>'
    defs += f'<linearGradient id="{u}e" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2E2118" stop-opacity=".24"/><stop offset=".12" stop-color="#2E2118" stop-opacity="0"/><stop offset=".85" stop-color="#2E2118" stop-opacity="0"/><stop offset="1" stop-color="#2E2118" stop-opacity=".3"/></linearGradient>'
    o = f'<ellipse cx="400" cy="566" rx="372" ry="30" fill="url(#{u}s)"/>'
    o += f'<path d="{shape}" fill="url(#{u}c)" stroke="{pal["s"]}" stroke-width="5"/>'
    o += f'<g clip-path="url(#{u}l)"><path d="M30 470C150 600 650 600 770 470L770 600L30 600Z" fill="{pal["s"]}" opacity=".35"/>'
    o += f'<path d="M110 330C200 268 600 268 690 330C600 300 200 300 110 330Z" fill="{pal["hi"]}" opacity=".7"/>'
    for x in (150, 222, 578, 650):   # Einschnitte
        o += f'<path d="M{x-30} 296C{x-10} 330 {x+10} 420 {x+26} 496C{x+38} 420 {x+12} 330 {x-30} 296Z" fill="#F3D9A6" stroke="{pal["d"]}" stroke-width="2.5"/>'
    for x, y in ((112, 398), (182, 468), (262, 330), (96, 440), (248, 500), (190, 300), (538, 322), (612, 300), (702, 404), (618, 480), (548, 508), (690, 452), (280, 420), (520, 430), (140, 350), (660, 350), (585, 400), (215, 395)):
        r = rnd.randint(0, 180); a = rnd.uniform(9, 12)
        o += f'<g transform="translate({x},{y}) rotate({r})"><ellipse rx="{n1(a)}" ry="{n1(a*.72)}" fill="#4A2530" stroke="#2A1218" stroke-width="1.5"/><path d="M{n1(-a*.5)} {n1(-a*.25)}Q0 {n1(-a*.6)} {n1(a*.45)} {n1(-a*.2)}" fill="none" stroke="#8A5B66" stroke-width="1.6" stroke-linecap="round"/></g>'
    o += '</g>'
    # Papierschleife
    s = .68; pw = FW * s; bx0, bx1 = 400 - pw / 2 - 4, 400 + pw / 2 + 4; ph = FH * s
    yt, yb = 228, 582; py = 405 - ph / 2
    bp = f'M{n1(bx0)} {yt+8}Q400 {yt-8} {n1(bx1)} {yt+8}L{n1(bx1)} {yb-6}Q400 {yb+8} {n1(bx0)} {yb-6}Z'
    o += f'<path d="{bp}" transform="translate(5,3)" fill="#2E2118" opacity=".22"/>'
    o += f'<clipPath id="{u}b"><path d="{bp}"/></clipPath><g clip-path="url(#{u}b)"><rect x="{n1(bx0)}" y="{yt-10}" width="{n1(bx1-bx0)}" height="{yb-yt+30}" fill="{PAPIER}"/>'
    o += f'<rect x="{n1(bx0)}" y="{yt-10}" width="{n1(bx1-bx0)}" height="{n1(py-yt+10+HH*s)}" fill="{p["acc"]}"/><rect x="{n1(bx0)}" y="{n1(py+ph-12*s)}" width="{n1(bx1-bx0)}" height="{n1(yb-py-ph+12*s+20)}" fill="{p["acc"]}"/>'
    o += f'<g transform="translate({n1(400-pw/2)},{n1(py)}) scale({s})">{front(p, header=False)}</g>'
    o += f'<rect x="{n1(bx0)}" y="{yt-10}" width="{n1(bx1-bx0)}" height="{yb-yt+30}" fill="url(#{u}e)"/></g>'
    o += sticker('handgeflochten', 652, 296, 108, 12)
    return svg('0 0 800 800', f'<g transform="translate(0,-4)">{o}</g>', f'{p["name"]} mit Papierschleife – Backhof Kornblum', defs)
def brot(p):
    rnd = random.Random(11); u = 'kb'; pal = PAL['roggen']
    BP = dict(b='#EFE4CE', l='#F8F0DF', d='#D9CBAE', dd='#BFAE8C', inn='#C9B994')
    defs = schatten(u + 's') + f'<radialGradient id="{u}c" cx=".42" cy=".3" r=".8"><stop offset="0" stop-color="{pal["l"]}"/><stop offset=".55" stop-color="{pal["b"]}"/><stop offset="1" stop-color="{pal["d"]}"/></radialGradient>'
    defs += f'<linearGradient id="{u}k" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{BP["d"]}"/><stop offset=".08" stop-color="{BP["b"]}"/><stop offset=".5" stop-color="{BP["l"]}"/><stop offset=".92" stop-color="{BP["b"]}"/><stop offset="1" stop-color="{BP["d"]}"/></linearGradient>'
    defs += f'<clipPath id="{u}l"><ellipse cx="400" cy="300" rx="262" ry="232"/></clipPath>'
    o = f'<ellipse cx="400" cy="752" rx="330" ry="22" fill="url(#{u}s)"/>'
    o += f'<path d="M118 352L150 300L650 300L682 352Z" fill="{BP["inn"]}"/>'
    o += f'<ellipse cx="400" cy="300" rx="262" ry="232" fill="url(#{u}c)" stroke="{pal["s"]}" stroke-width="5"/>'
    o += f'<g clip-path="url(#{u}l)">'
    for d in ('M250 150C300 110 380 96 450 104', 'M190 250C230 180 300 150 360 146', 'M470 150C540 160 600 210 620 270', 'M300 240C350 200 450 196 510 230'):
        o += f'<path d="{d}" fill="none" stroke="#3E2610" stroke-width="13" stroke-linecap="round" opacity=".55"/><path d="{d}" fill="none" stroke="#D9B27A" stroke-width="5" stroke-linecap="round" opacity=".9"/>'
    seeds = []
    tries = 0
    while len(seeds) < 70 and tries < 5000:
        tries += 1
        x, y = rnd.uniform(150, 650), rnd.uniform(80, 345)
        if ((x - 400) / 240) ** 2 + ((y - 300) / 210) ** 2 > 1: continue
        if any((x - a) ** 2 + (y - b) ** 2 < 27 ** 2 for a, b in seeds): continue
        seeds.append((x, y))
    for x, y in seeds:
        r = rnd.randint(0, 180); s = rnd.uniform(1.1, 1.35)
        o += f'<g transform="translate({n1(x)},{n1(y)}) rotate({r}) scale({n1(s)})"><path d="M0 -11C7.6 -6 7.4 6.5 0 10.5C-7.4 6.5 -7.6 -6 0 -11Z" transform="translate(1.2,1.5)" fill="#2E1A0A" opacity=".45"/><path d="M0 -11C7.6 -6 7.4 6.5 0 10.5C-7.4 6.5 -7.6 -6 0 -11Z" fill="#43552A" stroke="#27341A" stroke-width="1"/><path d="M0 -8.6C4.4 -5 4.4 3.6 0 8.6" fill="none" stroke="#6F8246" stroke-width="1.1" stroke-linecap="round" opacity=".9"/></g>'
    o += '</g>'
    # Sackerl vorne
    x0, x1, yt, yb = 118, 682, 352, 750
    o += f'<path d="M{x0} {yt} {zigzag(x0, x1, yt-4, 9, 30)} L{x1-6} {yb}L{x0+6} {yb}Z" fill="#2E2118" opacity=".2" transform="translate(0,-7)"/>'
    o += f'<path d="M{x0} {yt} {zigzag(x0, x1, yt-4, 9, 30)} L{x1-6} {yb}L{x0+6} {yb}Z" fill="url(#{u}k)"/>'
    o += f'<path d="M{x0+30} {yt+6}L{x0+34} {yb}M{x1-30} {yt+6}L{x1-34} {yb}" stroke="{BP["dd"]}" stroke-width="1.3" opacity=".7"/>'
    o += f'<path d="M{x0+4} {yt+70}L{x0+30} {yt+110}M{x1-4} {yt+150}L{x1-31} {yt+190}M{x0+50} {yb-4}L{x0+34} {yb-60}M{x1-50} {yb-4}L{x1-34} {yb-60}" stroke="{BP["dd"]}" stroke-width="1.2" opacity=".6"/>'
    # Etikett
    s = .74; pw, ph = FW * s, FH * s; lx, ly = 400 - pw / 2, 404
    o += f'<rect x="{n1(lx+3)}" y="{n1(ly+4)}" width="{n1(pw)}" height="{n1(ph)}" rx="5" fill="#2E2118" opacity=".2"/>'
    o += f'<clipPath id="{u}e"><rect x="{n1(lx)}" y="{ly}" width="{n1(pw)}" height="{n1(ph)}" rx="5"/></clipPath>'
    o += f'<g clip-path="url(#{u}e)"><rect x="{n1(lx)}" y="{ly}" width="{n1(pw)}" height="{n1(ph)}" fill="{PAPIER}"/><g transform="translate({n1(lx)},{ly}) scale({s})">{front(p)}<rect y="{FH-12}" width="{FW}" height="12" fill="{p["acc"]}"/></g></g>'
    o += sticker('bio', 606, 440, 128, 12)
    for xx in (178, 622):
        o += f'<g transform="translate({xx},640)">{aehre(BP["dd"], 1.3)}</g>'
    return svg('0 0 800 800', f'<g transform="translate(0,-16)">{o}</g>', f'{p["name"]} im Brotpapier-Sackerl mit Bio-Siegel – Backhof Kornblum', defs)

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)
    assert '<text' not in s and 'font-family' not in s and 'href' not in s
for k, lab in (('bio', 'Siegel Bio – kontrolliert biologisch'), ('steiermark', 'Siegel Aus der Steiermark – Mehl aus steirischem Getreide'), ('handgeflochten', 'Siegel Handgeflochten')):
    write(f'{OUT}/siegel/{k}.svg', svg('0 0 300 300', f'<g transform="translate(150,150)">{siegel(k)}</g>', lab + ' (Backhof Kornblum, eigenes Zeichen)'))
for p in P:
    write(f'{OUT}/produkte/{p["slug"]}/etikett.svg', etikett(p))
    sl = p['slug']
    v = sackerl(p, PAL['hell'], 'hagel') if sl == 'allerheiligenstriezel' else sackerl(p, PAL['nuss'], 'staub') if sl == 'nuss-striezel' else tasse(p) if sl == 'mini-striezel' else wecken(p) if sl == 'allerseelenwecken' else brot(p)
    write(f'{OUT}/produkte/{sl}/verpackung.svg', v)
    print(sl, len(v) // 1024, 'KB')
