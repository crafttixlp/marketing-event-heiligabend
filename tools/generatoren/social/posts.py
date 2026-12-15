#!/usr/bin/env python3
"""Social-Media-Paket: 10 Beitraege 1080x1080 + 2 Story-Titel 1080x1920."""
from lib import *
OUT = SITE + '/werbung/social/'
DGOLD = '#8A5A12'
HELL = ('#D9A441', '#86A873', '#D4594E', '#B5805A')  # Boegen auf dunklem Grund
S = 1080


def band(dunkel=True, r1='Sa, 23. Oktober 2027', r2='10–17 Uhr · Seifenfabrik Graz', y=908):
    h = S - y
    if dunkel:
        s = '<rect y="%s" width="1080" height="%s" fill="%s"/>' % (y, h, BRAUN)
        s += eventlogo(56, y + 30, 112, neg=True)
        c1, c2 = HELLGOLD, CREME
    else:
        s = '<rect y="%s" width="1080" height="%s" fill="%s"/>' % (y, h, CREME)
        s += eventlogo(56, y + 30, 112)
        c1, c2 = BRAUN, WEICH
    s += tx(1024, y + 80, r1, 43, c1, 'Fraunces', 700, 'r')
    s += tx(1024, y + 126, r2, 29, c2, 'SourceSans3', 600, 'r')
    return s


def pille(x, y, text, bg, fg, size=24, a='m'):
    w = tw(text.upper(), size, 'SourceSans3', 700, size * .14) + size * 2.2
    h = size * 2.0
    x0 = {'m': x - w / 2, 'l': x, 'r': x - w}[a]
    return '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (x0, y - h / 2, w, h, h / 2, bg) + \
        caps(x0 + w / 2, y + size * .35, text, size, fg)


def streu(col=HOLZ, op=.42):
    """Herbst-Linienmotive in den Ecken (aus dem Markenmuster)."""
    return (aehre(92, 250, -18, 1.5, col, op) + apfelkontur(985, 240, 12, 1.5, col, op) +
            blatt(96, 600, 24, 1.4, col, op) + striezelkontur(988, 596, -14, 1.4, col, op))


def post(name, body, label, bg):
    save(OUT + name, svg(S, S, '<rect width="1080" height="1080" fill="%s"/>' % bg + body, label))


# ---- 01 Ankuendigung
b = streu()
b += pille(540, 78, 'Save the date', BRAUN, CREME, 24)
b += teller(540, 405, 212, schatten=LEINEN)
b += caps(540, 305, 'Samstag', 26, DGOLD)
b += tx(540, 478, '23.', 200, BRAUN, 'Fraunces', 700)
b += tx(540, 545, 'Oktober 2027', 46, BRAUN, 'Fraunces-Italic', 500)
b += tx(540, 765, '4 Höfe. 20 Schätze. 1 Tisch.', 66, BRAUN)
b += tx(540, 842, 'Die Genuss-Messe zu Allerheiligen – merk dir den Tag vor!', 46, DGOLD, 'Caveat', 600)
b += band(r1='10–17 Uhr', r2='Seifenfabrik Graz · Eintritt frei')
post('01-ankuendigung.svg', b, 'Save the date: Z’sammkommen, Samstag, 23. Oktober 2027, 10–17 Uhr, Seifenfabrik Graz', CREME)

# ---- 02-05 Hof der Woche
hofdaten = [
    ('02-backhof.svg', striezel(), 1.0, 8, 'Der Striezel', 'für Göd und Godl.', 'Mit der Hand geflochten. Mit Zeit gebacken.', BRAUN, PAPIER, BRAUN),
    ('03-kernhof.svg', kernoel(), 0.86, -10, 'Schwarzes Gold', 'aus dem Sulmtal.', 'Kürbiskernöl aus eigener Presse.', PAPIER, HELLGOLD, CREME),
    ('04-obsthof.svg', sturm(), 0.86, -10, 'Sturm, Most & Saft', 'direkt vom Hang.', 'So schmeckt der steirische Herbst.', PAPIER, '#F6CFA3', CREME),
    ('05-almgrund.svg', kaeseplatte(), 0.92, -34, 'Bergkäse & Speck', 'für die Jause.', 'Gereift und geselcht am Hof.', PAPIER, HELLGOLD, CREME),
]
for i, (fn, ill, sc, dy, h1, h2, cav, c1, c2, c3) in enumerate(hofdaten):
    hof = HOEFE[i]
    ops = [.28] * 4
    ops[i] = 1
    b = teller(540, 380, 218, cols=(PAPIER,) * 4, ops=ops, ring=hof['farbe'])
    b += g(ill, 540, 380 + dy, sc * 1.06)
    b += hoflogo(i, 48, 40, h=172)
    b += caps(1028, 78, 'Hof der Woche', 25, c3, 'r')
    b += pille(1028, 122, 'Stand %d' % (i + 1), c3, hof['farbe'] if c3 != BRAUN else GOLD, 22, 'r')
    size = min(fit(h1, 960, 74), fit(h2, 960, 74))
    b += tx(540, 730, h1, size, c1)
    b += tx(540, 730 + size * 1.06, h2, size, c2)
    b += tx(540, 876, cav, 48, c3, 'Caveat', 600)
    b += band()
    post(fn, b, 'Hof der Woche: %s – %s %s Am 23. Oktober 2027 bei Z’sammkommen, Stand %d.' % (hof['name'], h1, h2, i + 1), hof['farbe'])

# ---- 06 Jausenpaket
b = pille(540, 78, 'Messe-Angebot', ROT, CREME, 24)
b += teller(540, 395, 208, schatten='#D9CCB2')
b += g(korb(), 540, 398, 0.92)
b += '<g transform="translate(838,232) rotate(10)"><circle r="112" fill="%s"/><circle r="100" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="3 7" stroke-linecap="round"/>' % (ROT, CREME)
b += caps(0, -44, 'nur', 22, CREME) + tx(0, 26, '€ 39,–', 68, CREME, 'Fraunces', 700) + caps(0, 62, 'am 23.10.', 20, CREME) + '</g>'
b += tx(540, 755, 'Das Allerheiligen-Jausenpaket', fit('Das Allerheiligen-Jausenpaket', 960, 70), BRAUN)
b += tx(540, 812, 'Striezel · Speck · Käse · Kernöl · Most – im Holzkorb', 33, WEICH, 'SourceSans3', 600)
b += tx(540, 874, 'Alles für die Jause nach dem Friedhofsgang.', 48, ROT, 'Caveat', 600)
b += band()
post('06-jausenpaket.svg', b, 'Messe-Angebot: Allerheiligen-Jausenpaket um € 39,– nur am 23. Oktober 2027 bei Z’sammkommen', LEINEN)

# ---- 07 Genuss-Pass
b = pille(540, 78, 'Gewinnspiel', HELLGOLD, BRAUN, 24)
b += teller(540, 392, 208, fill='#3B2B20', ring='#5A4636', cols=HELL)
b += g(passkarte(), 540, 392, 1.5, -6)
b += tx(540, 742, 'Vier Stempel sammeln,', 68, PAPIER)
b += tx(540, 815, 'Jausenpaket gewinnen.', 68, HELLGOLD)
b += tx(540, 876, 'Verlosung um 16:30 Uhr – 3 Jausenpakete warten.', 48, CREME, 'Caveat', 600)
b += band(False)
post('07-genuss-pass.svg', b, 'Gewinnspiel Genuss-Pass: vier Stempel sammeln und eines von drei Jausenpaketen gewinnen', BRAUN)

# ---- 08 Programm
b = tx(76, 168, 'Das Programm', 96, BRAUN, 'Fraunces', 600, 'l')
b += tx(80, 232, 'Samstag, 23. Oktober 2027 · 10–17 Uhr', 50, DGOLD, 'Caveat', 600, 'l')
b += teller(922, 158, 84)
b += '<path d="M922 158V106M922 158L958 178" stroke="%s" stroke-width="9" stroke-linecap="round" fill="none"/><circle cx="922" cy="158" r="8" fill="%s"/>' % (BRAUN, BRAUN)
rows = [
    ('10:00', 'Einlass & Begrüßung', 'Die 4 Höfe stellen sich vor · Kostprobe am Eingang', (BRAUN,)),
    ('11:00', 'Schau-Flechten', 'Der Bäcker flicht live einen Striezel – mach mit!', (GOLD,)),
    ('13:00', 'Kernöl-Verkostung', 'Woran du echtes Kernöl erkennst', (GRUEN,)),
    ('15:00', 'Käse & Most', 'Was am besten zusammenpasst', (HOLZ, ROT)),
    ('16:30', 'Verlosung', '3 Jausenpakete unter allen vollen Genuss-Pässen', (BRAUN,)),
]
y0, st = 338, 112
b += '<path d="M292 %sV%s" stroke="#CDBFA5" stroke-width="3"/>' % (y0 - 14, y0 + 4 * st - 14)
for k, (t, h, sub, cols) in enumerate(rows):
    y = y0 + k * st
    b += tx(250, y, t, 54, BRAUN, 'Fraunces', 700, 'r')
    b += '<circle cx="292" cy="%s" r="19" fill="%s"/><circle cx="292" cy="%s" r="13" fill="%s"/>' % (y - 16, CREME, y - 16, cols[0])
    if len(cols) > 1:
        b += '<path d="M292 %sa13 13 0 0 1 0 26Z" fill="%s"/>' % (y - 29, cols[1])
    b += tx(338, y - 4, h, 44, BRAUN, 'Fraunces', 600, 'l')
    b += tx(338, y + 36, sub, 28, WEICH, 'SourceSans3', 500, 'l')
b += band()
post('08-programm.svg', b, 'Programm von Z’sammkommen am 23. Oktober 2027: 10:00 Einlass, 11:00 Schau-Flechten, 13:00 Kernöl-Verkostung, 15:00 Käse & Most, 16:30 Verlosung', CREME)

# ---- 09 Countdown
b = pille(540, 78, 'Countdown', HELLGOLD, BRAUN, 24)
b += teller(540, 398, 212, fill=CREME, cols=HELL)
b += caps(540, 268, 'Noch', 30, DGOLD)
b += tx(534, 520, '3', 320, BRAUN, 'Fraunces', 700)
b += tx(540, 578, 'Tage', 54, BRAUN, 'Fraunces-Italic', 500)
b += tx(540, 752, 'Dann kommen wir z’samm.', 70, PAPIER)
b += tx(540, 832, 'Vier Höfe und ein gedeckter Tisch warten auf dich.', 50, HELLGOLD, 'Caveat', 600)
b += band(False)
post('09-countdown.svg', b, 'Countdown: Noch 3 Tage bis Z’sammkommen am 23. Oktober 2027', BRAUN)

# ---- 10 Danke
import random
rnd = random.Random(11)
b = streu()
b += teller(540, 318, 178, schatten=LEINEN)
kr = ''
for _ in range(40):
    a, r = rnd.uniform(0, 6.283), rnd.uniform(10, 120)
    kr += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (540 + r * math.cos(a), 318 + r * math.sin(a) * .9, rnd.uniform(3.5, 9), rnd.choice(['#D9A04C', '#C8922E', '#EBBE72', '#B98552']))
b += kr
b += g('<ellipse rx="50" ry="29" fill="#D9A04C" stroke="#7A4619" stroke-width="6"/><ellipse cx="-4" cy="-8" rx="29" ry="10" fill="#EBBE72"/><rect x="-8" y="-2" width="5.2" height="3.6" rx="1.2" fill="#FFFDF7"/><rect x="10" y="4" width="5.2" height="3.6" rx="1.2" fill="#FFFDF7" transform="rotate(40 10 4)"/><rect x="-20" y="6" width="5.2" height="3.6" rx="1.2" fill="#FFFDF7" transform="rotate(70 -20 6)"/>', 584, 356, 1.35, -28)
b += tx(540, 668, 'Danke!', 150, BRAUN, 'Fraunces-Italic', 600)
b += tx(540, 742, 'Schön, dass ihr z’sammkommen seid.', 56, DGOLD, 'Caveat', 600)
b += '<path d="M440 778H640" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GOLD
b += caps(540, 822, 'Vorbestellungen abholen', 24, WEICH)
b += tx(540, 878, '29. & 30. Oktober im Geschäft', 50, BRAUN, 'Fraunces', 600)
b += band(r1='Bis bald!', r2='Die Gewinner stehen in der Story')
post('10-danke.svg', b, 'Danke fürs Z’sammkommen! Vorbestellungen abholen am 29. und 30. Oktober 2027 im Geschäft', CREME)

# ================= Stories 1080 x 1920
def story(name, body, label, bg):
    save(OUT + name, svg(1080, 1920, '<rect width="1080" height="1920" fill="%s"/>' % bg + body, label))

b = aehre(120, 640, -18, 2.0) + apfelkontur(960, 640, 12, 2.0) + blatt(120, 1220, 24, 1.9) + striezelkontur(962, 1220, -14, 1.9)
b += eventlogo(540, 262, 190, a='m')
b += tx(540, 560, 'Du bist eingeladen!', 92, DGOLD, 'Caveat', 600)
b += teller(540, 930, 262, schatten=LEINEN)
b += g(striezel(), 540, 938, 1.26)
b += tx(540, 1352, 'Sa, 23. Oktober 2027', 88, BRAUN, 'Fraunces', 700)
b += tx(540, 1424, '10–17 Uhr · Seifenfabrik Graz', 46, WEICH, 'SourceSans3', 600)
b += pille(540, 1520, 'Eintritt frei · Verkosten · Vorbestellen', BRAUN, CREME, 28)
story('story-einladung.svg', b, 'Einladung zu Z’sammkommen: Samstag, 23. Oktober 2027, 10–17 Uhr, Seifenfabrik Graz, Eintritt frei', CREME)

b = '<g transform="translate(540,318)"><rect x="-118" y="-42" width="236" height="84" rx="42" fill="%s"/><circle cx="-70" cy="0" r="14" fill="%s"/>%s</g>' % (ROT, PAPIER, tx(22, 17, 'LIVE', 48, PAPIER, 'SourceSans3', 800, 'm', 7))
b += tx(540, 470, 'Heute kommen', 104, PAPIER, 'Fraunces', 600)
b += tx(540, 582, 'wir z’samm.', 104, HELLGOLD, 'Fraunces-Italic', 600)
b += teller(540, 990, 262, fill=CREME, cols=HELL)
for i, (dx, dy) in enumerate([(-112, -112), (112, -112), (112, 112), (-112, 112)]):
    b += hofsignet(i, 540 + dx - 78, 990 + dy - 78, 156) if i != 0 else inline('firmen/backhof-kornblum/signet.svg', 540 + dx - 92, 990 + dy - 66, w=184)
b += tx(540, 1400, 'Bis 17 Uhr · Seifenfabrik Graz', 62, PAPIER, 'Fraunces', 600)
b += tx(540, 1470, 'Schau-Flechten 11:00 · Kernöl 13:00 · Verlosung 16:30', 36, CREME, 'SourceSans3', 600)
b += tx(540, 1572, '#zsammkommen', 92, HELLGOLD, 'Caveat', 700)
story('story-live.svg', b, 'Live von Z’sammkommen: heute bis 17 Uhr in der Seifenfabrik Graz, #zsammkommen', BRAUN)
