#!/usr/bin/env python3
"""Text -> SVG-Pfad (Outlines), damit SVGs ohne Schriftdatei ueberall gleich aussehen.
Aufruf: python3 tools/text2path.py FONT WEIGHT SIZE "Text" [letterspacing_px]
FONT: Fraunces | Fraunces-Italic | Caveat | SourceSans3 ; WEIGHT z.B. 400/600/700
Ausgabe (stdout): eine Zeile 'WIDTH <breite_px>' und eine Zeile '<path d="..."/>'.
Der Pfad hat die Grundlinie bei y=0 und startet bei x=0 -> per <g transform="translate(x,y)"> platzieren."""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
font, wght, size, text = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
ls = float(sys.argv[5]) if len(sys.argv) > 5 else 0
f = TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ttf', font + '.ttf'))
f = instantiateVariableFont(f, {'wght': wght})
gs, cmap, hmtx = f.getGlyphSet(), f.getBestCmap(), f['hmtx']
s = size / f['head'].unitsPerEm
x, d = 0.0, []
for ch in text:
    g = cmap.get(ord(ch))
    if g is None: sys.exit('Zeichen fehlt in Schrift: ' + repr(ch))
    pen = SVGPathPen(gs, lambda v: ('%.1f' % v).rstrip('0').rstrip('.'))
    gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
    d.append(pen.getCommands())
    x += hmtx[g][0] * s + ls
print('WIDTH %.1f' % (x - ls))
print('<path d="%s"/>' % ' '.join(p for p in d if p))
