#!/usr/bin/env python3
"""Werbung im Geschaeft: Aufsteller A1, Kassen-Aufsteller A5, Regalstopper, Deckenhaenger."""
from lib import *
OUT = SITE + '/werbung/geschaeft/'
DGOLD = '#8A5A12'
HELL = ('#D9A441', '#86A873', '#D4594E', '#B5805A')


def pfeil_runter(x, y, sc=1, col=HELLGOLD, sw=9):
    """Handgezeichneter Pfeil nach unten."""
    return '<g transform="translate(%s,%s) scale(%s)" fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round"><path d="M0 -60C-8 -30 6 -6 0 44"/><path d="M-26 16C-14 30 -6 40 0 52C8 38 16 28 28 18"/></g>' % (x, y, sc, col, sw)


# ---------------- Aufsteller / Kundenstopper A1 hoch (594 x 841 mm)
b = '<rect width="594" height="841" fill="%s"/>' % CREME
b += aehre(48, 318, -18, 1.25) + apfelkontur(546, 318, 12, 1.25) + blatt(58, 470, 24, 1.2) + striezelkontur(538, 470, -14, 1.2)
b += eventlogo(297, 34, 96, a='m')
b += teller(297, 318, 132, schatten=LEINEN)
b += g(korb(), 297, 320, 0.585)
b += '<g transform="translate(468,196) rotate(10)"><circle r="56" fill="%s"/><circle r="49.5" fill="none" stroke="%s" stroke-width="1.4" stroke-dasharray="2 4" stroke-linecap="round"/>' % (ROT, CREME)
b += tx(0, -8, 'Eintritt', 24, CREME, 'Fraunces', 700) + tx(0, 20, 'frei', 30, CREME, 'Fraunces-Italic', 600) + '</g>'
b += tx(297, 548, 'Die Genuss-Messe', 62, BRAUN, 'Fraunces', 600)
b += tx(297, 612, 'zu Allerheiligen', 62, ROT, 'Fraunces-Italic', 600)
b += tx(297, 660, 'Verkosten, kennenlernen, vorbestellen.', 36, DGOLD, 'Caveat', 600)
b += '<rect y="696" width="594" height="145" fill="%s"/>' % BRAUN
b += tx(297, 756, 'Sa, 23. Oktober 2027', 52, HELLGOLD, 'Fraunces', 700)
b += tx(297, 790, '10–17 Uhr · Seifenfabrik Graz', 25, CREME, 'SourceSans3', 600)
b += caps(297, 820, 'Folder mit Genuss-Pass gibt’s an der Kassa', 11.5, HELLGOLD, 'm', 700)
save(OUT + 'aufsteller.svg', svg(594, 841, b, 'Aufsteller A1: Z’sammkommen – die Genuss-Messe zu Allerheiligen, Samstag, 23. Oktober 2027, 10–17 Uhr, Seifenfabrik Graz, Eintritt frei'))

# ---------------- Kassen-Aufsteller A5 hoch (148 x 210 mm, Einheit 0,1 mm)
b = '<rect width="1480" height="2100" fill="%s"/>' % CREME
b += eventlogo(740, 96, 250, a='m')
b += tx(740, 520, 'Dein Genuss-Pass', 132, BRAUN, 'Fraunces', 600)
b += tx(740, 655, 'wartet schon.', 132, ROT, 'Fraunces-Italic', 600)
b += teller(740, 1130, 345, schatten=LEINEN)
b += g(passkarte(), 740, 1130, 2.15, -5)
b += tx(740, 1612, 'Bei allen 4 Höfen kosten, 4 Stempel sammeln –', 54, WEICH, 'SourceSans3', 600)
b += tx(740, 1682, 'und eines von 3 Jausenpaketen gewinnen.', 54, WEICH, 'SourceSans3', 600)
b += '<rect y="1750" width="1480" height="350" fill="%s"/>' % BRAUN
b += tx(668, 1915, 'Folder hier mitnehmen', 146, HELLGOLD, 'Caveat', 700)
b += pfeil_runter(1345, 1890, 1.8, HELLGOLD, 9)
b += tx(740, 2030, 'Sa, 23. Oktober 2027 · 10–17 Uhr · Seifenfabrik Graz', 48, CREME, 'SourceSans3', 600)
save(OUT + 'kassen-aufsteller.svg', svg(1480, 2100, b, 'Kassen-Aufsteller A5: Dein Genuss-Pass wartet schon – Folder hier mitnehmen. Z’sammkommen, 23. Oktober 2027'))

# ---------------- Regalstopper 90 x 130 mm + Klemmlasche 25 mm (Einheit 0,1 mm)
X0, Y0 = 400, 110   # linke obere Ecke des Stoppers
W, H, L = 900, 1300, 250
b = '<rect width="1420" height="1560" fill="#FFFFFF"/>'
# Lasche
b += '<path d="M%s %sH%sV%sH%sC%s %s %s %s %s %sV%sC%s %s %s %s %s %sZ" fill="%s"/>' % (
    X0 - L + 40, Y0 + 150, X0, Y0 + H - 150, X0 - L + 40, X0 - L + 18, Y0 + H - 150, X0 - L, Y0 + H - 168, X0 - L, Y0 + H - 190,
    Y0 + 190, X0 - L, Y0 + 168, X0 - L + 18, Y0 + 150, X0 - L + 40, Y0 + 150, LEINEN)
b += tx(X0 - L / 2 + 12, Y0 + H / 2, 'KLEMMLASCHE · in die Preisschiene stecken', 30, WEICH, 'SourceSans3', 600, 'm', 3, -90)
# Stopper
b += '<path d="M%s %sH%sC%s %s %s %s %s %sV%sC%s %s %s %s %s %sH%sZ" fill="%s"/>' % (
    X0, Y0, X0 + W - 60, X0 + W - 27, Y0, X0 + W, Y0 + 27, X0 + W, Y0 + 60, Y0 + H - 60,
    X0 + W, Y0 + H - 27, X0 + W - 27, Y0 + H, X0 + W - 60, Y0 + H, X0, BRAUN)
cx = X0 + W / 2
b += bogen(cx, Y0 + 300, 215, 34, HELL)
b += '<circle cx="%s" cy="%s" r="172" fill="%s"/><circle cx="%s" cy="%s" r="154" fill="none" stroke="%s" stroke-width="3"/>' % (cx, Y0 + 300, CREME, cx, Y0 + 300, GOLD)
b += g(striezel(4, 2), cx, Y0 + 296, 0.98)
b += tx(cx, Y0 + 690, 'Kosten', 190, PAPIER, 'Fraunces', 700)
b += tx(cx, Y0 + 800, 'bei', 110, HELLGOLD, 'Caveat', 700)
b += eventlogo(cx, Y0 + 826, 222, neg=True, a='m')
b += '<path d="M%s %sH%sV%sC%s %s %s %s %s %sH%sZ" fill="%s"/>' % (
    X0, Y0 + 1090, X0 + W, Y0 + H - 60, X0 + W, Y0 + H - 27, X0 + W - 27, Y0 + H, X0 + W - 60, Y0 + H, X0, GOLD)
b += tx(cx, Y0 + 1180, 'Sa, 23.10. · 10–17 Uhr', 76, BRAUN, 'Fraunces', 700)
b += caps(cx, Y0 + 1248, 'Seifenfabrik Graz · Eintritt frei', 36, BRAUN)
# Falz + Schnittmarken + Masse
b += '<path d="M%s %sV%s" stroke="%s" stroke-width="3" stroke-dasharray="14 10"/>' % (X0, Y0 - 40, Y0 + H + 40, BRAUN)
b += tx(X0 + 14, Y0 - 50, 'Falz 90°', 26, WEICH, 'SourceSans3', 500, 'l')
m = ''
for (px, py) in [(X0 - L, Y0), (X0 + W, Y0), (X0 - L, Y0 + H), (X0 + W, Y0 + H)]:
    sx = -1 if px < X0 else 1
    sy = -1 if py == Y0 else 1
    m += 'M%s %sh%s M%s %sv%s ' % (px + sx * 20, py, sx * 50, px, py + sy * 20, sy * 50)
b += '<path d="%s" stroke="%s" stroke-width="2.5" fill="none"/>' % (m, BRAUN)
ym = Y0 + H + 90
b += '<path d="M%s %sH%sM%s %sv24M%s %sv24M%s %sv24" stroke="%s" stroke-width="2.5" fill="none"/>' % (X0 - L, ym, X0 + W, X0 - L, ym - 12, X0, ym - 12, X0 + W, ym - 12, WEICH)
b += tx(X0 - L / 2, ym + 44, '25 mm', 26, WEICH, 'SourceSans3', 500) + tx(cx, ym + 44, '90 mm', 26, WEICH, 'SourceSans3', 500)
xm = X0 + W + 90
b += '<path d="M%s %sV%sM%s %sh24M%s %sh24" stroke="%s" stroke-width="2.5" fill="none"/>' % (xm, Y0, Y0 + H, xm - 12, Y0, xm - 12, Y0 + H, WEICH)
b += tx(xm + 34, Y0 + H / 2, '130 mm', 26, WEICH, 'SourceSans3', 500, 'm', 0, 90)
save(OUT + 'regalstopper-event.svg', svg(1420, 1560, b, 'Regalstopper 90 × 130 mm: Kosten bei Z’sammkommen, Samstag, 23.10., 10–17 Uhr, Seifenfabrik Graz'))

# ---------------- Deckenhaenger rund 400 x 400
b = '<circle cx="200" cy="200" r="199" fill="%s"/>' % CREME
b += '<circle cx="200" cy="200" r="198" fill="none" stroke="#CDBFA5" stroke-width="1" stroke-dasharray="4 4"/>'
b += bogen(200, 200, 170, 22)
b += '<circle cx="200" cy="200" r="143" fill="%s"/><circle cx="200" cy="200" r="131" fill="none" stroke="%s" stroke-width="1.2"/>' % (BRAUN, GOLD)
b += caps(200, 122, 'Genuss-Messe', 14, HELLGOLD)
b += eventlogo(200, 136, 93, neg=True, a='m')
b += tx(200, 272, '23.10.2027', 34, HELLGOLD, 'Fraunces', 700)
b += caps(200, 296, 'Seifenfabrik Graz', 11.5, CREME)
b += '<circle cx="200" cy="29" r="6" fill="#FFFFFF" stroke="%s" stroke-width="1.2"/><path d="M200 20v18M191 29h18" stroke="%s" stroke-width=".8"/>' % (BRAUN, BRAUN)
save(OUT + 'deckenhaenger.svg', svg(400, 400, b, 'Deckenhänger rund: Z’sammkommen – Genuss-Messe, 23.10.2027, Seifenfabrik Graz'))
