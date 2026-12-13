import math, re
GOLD='#C8922E'; GRUEN='#2F4A2B'; ROT='#A8322B'; HOLZ='#6B4428'; BRAUN='#2E2118'
CREME='#F6EFE2'; PAPIER='#FBF7EE'; LEINEN='#E9DFCB'

def striezel(cx, cy, n=7, length=88, ry=11, sw=2.6):
    out=[]; step=length/(n+1.2)
    for i in range(n):
        t=(i-(n-1)/2)/((n-1)/2)          # -1..1
        k=1-0.42*t*t                       # verjüngt zu den Enden
        x=cx+(i-(n-1)/2)*step; rot=38 if i%2==0 else -38
        y=cy+(-2.2 if i%2==0 else 2.2)
        rx=step*1.28*k; r_y=ry*k
        out.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})"><ellipse rx="{rx:.1f}" ry="{r_y:.1f}" fill="#D9A04C" stroke="#7A4619" stroke-width="{sw}"/><ellipse cx="{-rx*.08:.1f}" cy="{-r_y*.3:.1f}" rx="{rx*.58:.1f}" ry="{r_y*.36:.1f}" fill="#EBBE72"/></g>')
    return ''.join(out)

def apfel(cx, cy, r=12):
    return (f'<g transform="translate({cx},{cy})"><path d="M0 {-r*.72:.1f} C{r*.5:.1f} {-r*1.15:.1f} {r*1.15:.1f} {-r*.75:.1f} {r*1.05:.1f} {r*.1:.1f} C{r:.1f} {r*.8:.1f} {r*.45:.1f} {r*1.05:.1f} 0 {r*.9:.1f} C{-r*.45:.1f} {r*1.05:.1f} {-r:.1f} {r*.8:.1f} {-r*1.05:.1f} {r*.1:.1f} C{-r*1.15:.1f} {-r*.75:.1f} {-r*.5:.1f} {-r*1.15:.1f} 0 {-r*.72:.1f} Z" fill="{ROT}"/>'
            f'<path d="M0 {-r*.7:.1f} q{r*.05:.1f} {-r*.5:.1f} {r*.3:.1f} {-r*.75:.1f}" fill="none" stroke="{BRAUN}" stroke-width="{r*.16:.1f}" stroke-linecap="round"/>'
            f'<path d="M{r*.25:.1f} {-r*1.2:.1f} q{r*.55:.1f} {-r*.55:.1f} {r*1.0:.1f} {-r*.25:.1f} q{-r*.45:.1f} {r*.5:.1f} {-r*1.0:.1f} {r*.25:.1f} Z" fill="#5E7A3A"/></g>')

def kuerbis(cx, cy, s=1.0):
    return (f'<g transform="translate({cx},{cy}) scale({s})">'
            f'<ellipse cx="-17" rx="13" ry="20" fill="#B9801F"/><ellipse cx="17" rx="13" ry="20" fill="#B9801F"/>'
            f'<ellipse cx="-8" rx="13" ry="22" fill="{GOLD}"/><ellipse cx="8" rx="13" ry="22" fill="{GOLD}"/>'
            f'<ellipse rx="9" ry="23" fill="#D9A542"/>'
            f'<path d="M-2.5 -22 q0 -7 5 -10 l3 3 q-3 2 -3 7 Z" fill="{GRUEN}"/></g>')

def flasche(x, base, w=20, h=92, glas=GRUEN, kappe=GOLD, tropfen=True):
    """Flasche: x = linke Kante, base = Standfläche."""
    body=h*.66; neck=h*.26; cap=h*.08; cx=x+w/2
    top=base-body
    s=(f'<path d="M{x} {base-3} V{top+w*.45:.1f} Q{x} {top:.1f} {cx-w*.2:.1f} {top-neck*.25:.1f} V{top-neck:.1f} H{cx+w*.2:.1f} V{top-neck*.25:.1f} Q{x+w} {top:.1f} {x+w} {top+w*.45:.1f} V{base-3} Q{x+w} {base} {x+w-3} {base} H{x+3} Q{x} {base} {x} {base-3} Z" fill="{glas}"/>'
       f'<rect x="{cx-w*.26:.1f}" y="{top-neck-cap:.1f}" width="{w*.52:.1f}" height="{cap+1.5:.1f}" rx="1.6" fill="{kappe}"/>'
       f'<rect x="{x}" y="{base-body*.62:.1f}" width="{w}" height="{body*.4:.1f}" fill="{CREME}"/>')
    ly=base-body*.42
    if tropfen:
        s+=f'<path d="M{cx} {ly-6.5:.1f} C{cx+5} {ly:.1f} {cx+4.4} {ly+5:.1f} {cx} {ly+5:.1f} C{cx-4.4} {ly+5:.1f} {cx-5} {ly:.1f} {cx} {ly-6.5:.1f} Z" fill="{GOLD}"/>'
    else:
        s+=f'<circle cx="{cx}" cy="{ly}" r="4.6" fill="{ROT}"/>'
    return s

def aehren(x, base, hoehe=96):
    s=''
    for dx,rot,hh in ((-9,-13,hoehe*.86),(0,0,hoehe),(9,12,hoehe*.9)):
        s+=f'<g transform="translate({x},{base}) rotate({rot})"><path d="M0 0 V{-hh+18:.1f}" stroke="#A8741E" stroke-width="1.8" fill="none" stroke-linecap="round"/>'
        for i in range(4):
            y=-hh+22+i*-0+i*7.5-22
            y=-hh+6+i*7.5
            s+=f'<ellipse cx="-3.6" cy="{y:.1f}" rx="2.7" ry="5.2" transform="rotate(-24 -3.6 {y:.1f})" fill="{GOLD}"/><ellipse cx="3.6" cy="{y:.1f}" rx="2.7" ry="5.2" transform="rotate(24 3.6 {y:.1f})" fill="{GOLD}"/>'
        s+=f'<ellipse cx="0" cy="{-hh-1:.1f}" rx="2.6" ry="5.4" fill="{GOLD}"/></g>'
    return s

def tafel_svg():
    """Titelbild: gedeckte Tafel im Bogenfenster. viewBox 320 x 392 (= 80 x 98 mm)."""
    T=300
    return f'''<svg viewBox="0 0 320 392" role="img" aria-label="Gedeckte Holztafel mit Striezel, Kernöl, Käse, Äpfeln, Kürbis und Ähren">
<defs><clipPath id="bogen"><path d="M0 392 V160 A160 160 0 0 1 320 160 V392 Z"/></clipPath></defs>
<path d="M0 392 V160 A160 160 0 0 1 320 160 V392 Z" fill="{LEINEN}"/>
<g clip-path="url(#bogen)">
<circle cx="160" cy="150" r="88" fill="{PAPIER}"/>
<rect x="0" y="372" width="320" height="20" fill="#DCCFB6"/>
<g transform="translate(160 372) scale(1.12) translate(-160 -372)">
<rect x="42" y="{T+16}" width="11" height="56" fill="#563620"/><rect x="267" y="{T+16}" width="11" height="56" fill="#563620"/>
<rect x="30" y="{T+8}" width="260" height="10" fill="#563620"/>
<rect x="12" y="{T}" width="296" height="10" rx="2.5" fill="{HOLZ}"/>
<path d="M108 {T-1} H236 V{T+50} L225.3 {T+43} L214.7 {T+50} L204 {T+43} L193.3 {T+50} L182.7 {T+43} L172 {T+50} L161.3 {T+43} L150.7 {T+50} L140 {T+43} L129.3 {T+50} L118.7 {T+43} L108 {T+50} Z" fill="{PAPIER}"/>
<path d="M108 {T+29} H236 M108 {T+34} H236" stroke="{GOLD}" stroke-width="1.6" fill="none"/>
{aehren(250, T-22, 104)}
<path d="M239 {T} V{T-20} Q239 {T-28} 245 {T-28} H255 Q261 {T-28} 261 {T-20} V{T} Z" fill="{HOLZ}"/>
{kuerbis(52, T-21, 1.0)}
{flasche(84, T, 21, 98)}
<rect x="118" y="{T-9}" width="104" height="8" rx="3.5" fill="#8A5A33"/>
{striezel(170, T-25, 7, 96, 12.5, 2.8)}
<path d="M268 {T} V{T-24} Q268 {T-30} 274 {T-30} H300 Q306 {T-30} 306 {T-24} V{T} Z" fill="#E3B655"/>
<path d="M268 {T-9} H306" stroke="#C8922E" stroke-width="1.6"/>
<circle cx="279" cy="{T-19}" r="2.6" fill="#C8922E"/><circle cx="292" cy="{T-21.5}" r="1.9" fill="#C8922E"/><circle cx="297" cy="{T-15.5}" r="1.5" fill="#C8922E"/>
{apfel(282, T-40.5, 10)}
</g></g></svg>'''

def korb_svg():
    """Jausenpaket im Holzkorb. viewBox 248 x 208."""
    return f'''<svg viewBox="0 0 248 208" role="img" aria-label="Holzkorb mit Striezel, Speck, Käse, Kernöl und Most">
<ellipse cx="124" cy="201" rx="100" ry="6" fill="{LEINEN}"/>
<path d="M50 112 C50 -8 198 -8 198 112" fill="none" stroke="#8A5A33" stroke-width="9" stroke-linecap="round"/>
{flasche(64, 150, 24, 128)}
{flasche(160, 150, 24, 136, glas='#7A2A22', kappe=CREME, tropfen=False)}
<path d="M94 118 L128 54 L150 118 Z" fill="#E3B655"/><circle cx="124" cy="92" r="4" fill="{GOLD}"/><circle cx="134" cy="106" r="2.8" fill="{GOLD}"/><circle cx="113" cy="108" r="2.4" fill="{GOLD}"/>
<g transform="rotate(-9 112 96)"><rect x="92" y="84" width="48" height="26" rx="6" fill="{ROT}"/><path d="M92 93 H140 M92 101 H140" stroke="#F0D9C4" stroke-width="3"/><rect x="92" y="84" width="48" height="6" rx="3" fill="{HOLZ}"/></g>
{striezel(124, 100, 7, 118, 13.5, 3)}
<path d="M34 112 H214 L201 194 Q199.500 203 190 203 H58 Q48.500 203 47 194 Z" fill="#B88A52"/>
<g stroke="#8A5A33" stroke-width="2.4" fill="none"><path d="M38.500 136 H209.500 M42 158 H206 M45.500 180 H202.500"/><path d="M70 116 L77 201 M100 116 L103 201 M124 116 V201 M148 116 L145 201 M178 116 L171 201" opacity=".55"/></g>
<path d="M92 108 H156 L124 158 Z" fill="{PAPIER}"/><path d="M103.500 126 H144.500 M107.300 132 H140.700" stroke="{GOLD}" stroke-width="1.8" fill="none"/>
<rect x="27" y="104" width="194" height="14" rx="7" fill="#8A5A33"/>
</svg>'''

def schere_svg():
    return f'''<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="{BRAUN}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.600 7.500 L21 17 M8.600 16.500 L21 7"/></g></svg>'''

ICONS={
 'jause': '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="none" stroke="#E6B455" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="12" width="20" height="14" rx="3"/><path d="M24 17 h5 M27 17 v0"/><circle cx="27.500" cy="17" r="0.300"/><path d="M9 17 h10 M9 21 h7"/><path d="M10 8 q-2 -2 0 -4 M16 8 q-2 -2 0 -4"/></g></svg>',
 'kinder': '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="none" stroke="#E6B455" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="8.500" cy="16" rx="6" ry="4" transform="rotate(38 8.500 16)"/><ellipse cx="16" cy="16" rx="6.500" ry="4.300" transform="rotate(-38 16 16)"/><ellipse cx="23.500" cy="16" rx="6" ry="4" transform="rotate(38 23.500 16)"/></g></svg>',
 'foto': '<svg viewBox="0 0 32 32" aria-hidden="true"><g fill="none" stroke="#E6B455" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 10 h5 l2 -3 h8 l2 3 h5 a2 2 0 0 1 2 2 v12 a2 2 0 0 1 -2 2 h-22 a2 2 0 0 1 -2 -2 v-12 a2 2 0 0 1 2 -2 Z"/><circle cx="16" cy="18" r="5"/></g></svg>',
}

def qr_svg(url):
    import segno
    q=segno.make(url, error='m', micro=False)
    m=[list(r) for r in q.matrix]; n=len(m); b=4
    d=''.join(f'M{x+b} {y+b}h1v1h-1z' for y,row in enumerate(m) for x,v in enumerate(row) if v)
    return f'<svg viewBox="0 0 {n+2*b} {n+2*b}" role="img" aria-label="QR-Code: {url}" shape-rendering="crispEdges"><rect width="{n+2*b}" height="{n+2*b}" fill="#fff"/><path d="{d}" fill="{BRAUN}"/></svg>', n
