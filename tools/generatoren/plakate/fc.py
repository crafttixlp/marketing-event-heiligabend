import re
from schrift import *
BR,GO,GR,RO='#3A2A1E','#C8922E','#2F4A2B','#A8322B'
PAP='#FFFDF8'
TEXTE=[ # (text, cap mm, grundlinie mm, farbe)
 ("Z’sammkommen",64,130,BR),
 ("4 Höfe. 20 Schätze. 1 Tisch.",31,214,RO),
 ("Sa, 23. Oktober 2027",46,730,BR),
 ("10–17 Uhr · Seifenfabrik Graz",29,794,GR),
 ("Eintritt frei!",36,881,RO),
 ("Backhof · Kernhof · Obsthof · Almgrund",20,950,BR),
]
def shape(d,fill,mode,sw=6,stroke=BR,closed=True):
    if mode=='kontur':
        return f'<path d="{d}" fill="none" stroke="#2E2118" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>'
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def ell(cx,cy,rx,ry,rot=0): 
    d=f'M{cx+rx} {cy}A{rx} {ry} 0 0 0 {cx-rx} {cy}A{rx} {ry} 0 0 0 {cx+rx} {cy}Z'
    return d
def rot(inner,a,cx,cy): return f'<g transform="rotate({a} {cx} {cy})">{inner}</g>'
def poster(mode='farbe',hilfs=False):
    o=[f'<rect x="0" y="0" width="680" height="990" fill="{PAP}"/>']
    K=mode=='kontur'
    # Texte
    for t,cap,base,col in TEXTE:
        if K or hilfs:
            w=width(t)*cap/100
            x0=340-w/2-8; x1=340+w/2+8
            o.append(f'<path d="M{x0:.0f} {base}H{x1:.0f}M{x0:.0f} {base-cap}H{x1:.0f}" stroke="#4F86B8" stroke-width="1.1" fill="none"/><path d="M{x0:.0f} {base-cap*.6:.1f}H{x1:.0f}" stroke="#4F86B8" stroke-width="1" stroke-dasharray="6 5" fill="none"/>')
        o.append(render(t,340,base,cap,'#2E2118' if K else col,sw=(2.2 if K else None),anchor='m')[0])
    # 4 Farbstriche unter der Ueberschrift
    for i,c in enumerate([GO,GR,RO,BR]):
        x=340-150+i*80
        if K: o.append(f'<path d="M{x} 158H{x+60}" stroke="#2E2118" stroke-width="1.8" stroke-linecap="round"/>')
        else: o.append(f'<path d="M{x} 158H{x+60}" stroke="{c}" stroke-width="9" stroke-linecap="round"/>')
    # Rahmen Eintritt frei
    if K: o.append('<rect x="170" y="826" width="340" height="76" rx="38" fill="none" stroke="#2E2118" stroke-width="1.8"/>')
    else: o.append(f'<rect x="170" y="826" width="340" height="76" rx="38" fill="none" stroke="{RO}" stroke-width="7"/>')
    # ---- Blickfang: Tafel ----
    T=500 # Tischoberkante
    # Tischbeine
    o.append(shape(f'M70 {T+22}L62 640M610 {T+22}L618 640','none',mode,sw=9))
    # Laeufer
    for xc,c in zip([130,270,410,550],[GO,GR,RO,BR]):
        o.append(shape(f'M{xc-44} {T+22}H{xc+44}V{T+108}L{xc} {T+84}L{xc-44} {T+108}Z',c,mode))
    # Tischplatte
    o.append(shape(f'M56 {T}H624V{T+22}H56Z',BR,mode))
    # Striezel: 4 Ovale
    for i in range(4):
        cx=92+i*30; cy=T-34
        o.append(rot(shape(ell(cx,cy,32,22),GO,mode),-38,cx,cy))
    # Kuerbis
    for dx in (-26,26): o.append(shape(ell(262+dx,T-36,24,33),GO,mode))
    o.append(shape(ell(262,T-38,22,37),GO,mode))
    o.append(shape(f'M262 {T-75}C262 {T-90} 268 {T-94} 276 {T-96}','none',mode,stroke=GR,sw=8))
    # Flasche
    o.append(shape(f'M318 {T}V{T-110}C318 {T-135} 331 {T-138} 331 {T-160}V{T-196}H351V{T-160}C351 {T-138} 364 {T-135} 364 {T-110}V{T}Z',GR,mode))
    o.append(shape(f'M318 {T-88}H364V{T-34}H318Z',PAP,mode))
    # Kerze
    o.append(shape(f'M392 {T}V{T-150}H434V{T}Z',PAP,mode))
    o.append(shape(f'M413 {T-212}C398 {T-190} 398 {T-166} 413 {T-164}C428 {T-166} 428 {T-190} 413 {T-212}Z',GO,mode))
    o.append(shape(f'M413 {T-150}V{T-162}','none',mode,sw=5))
    rays=''.join(f'M{413+46*__import__("math").sin(a):.0f} {T-188-46*__import__("math").cos(a):.0f}L{413+64*__import__("math").sin(a):.0f} {T-188-64*__import__("math").cos(a):.0f}' for a in [-1.9,-1.25,-.62,0,.62,1.25,1.9])
    o.append(shape(rays,'none',mode,stroke=GO,sw=6))
    # Aepfel
    for cx,r in ((478,31),(530,27)):
        cy=T-r-1
        o.append(shape(ell(cx,cy,r,r),RO,mode))
        o.append(shape(f'M{cx} {cy-r+4}C{cx} {cy-r-8} {cx+4} {cy-r-14} {cx+9} {cy-r-17}','none',mode,sw=5))
    o.append(shape(f'M487 {T-76}C497 {T-94} 514 {T-92} 520 {T-90}C516 {T-76} 502 {T-70} 487 {T-76}Z',GR,mode,sw=4))
    # Kaese
    o.append(shape(f'M558 {T}V{T-44}L600 {T-78}L622 {T-48}V{T}Z',GO,mode))
    o.append(shape(f'M558 {T-44}L622 {T-48}','none',mode,sw=5))
    for cx,cy,r in ((578,T-20,7),(602,T-26,5),(596,T-9,4)): o.append(shape(ell(cx,cy,r,r),PAP,mode,sw=3.5))
    return ''.join(o)
def raster(labels=True):
    o=[]
    cw=680/7; rh=99
    for i in range(8): o.append(f'<path d="M{i*cw:.2f} 0V990" stroke="#4F86B8" stroke-width="{1.6 if i in (0,7) else 1}" opacity=".8"/>')
    for j in range(11): o.append(f'<path d="M0 {j*rh}H680" stroke="#4F86B8" stroke-width="{1.6 if j in (0,10) else 1}" opacity=".8"/>')
    if labels:
        for i,ch in enumerate('ABCDEFG'): o.append(f'<text x="{(i+.5)*cw:.1f}" y="-12" text-anchor="middle" class="rl">{ch}</text>')
        for j in range(10): o.append(f'<text x="-14" y="{(j+.5)*rh+9:.1f}" text-anchor="end" class="rl">{j+1}</text>')
    return ''.join(o)
def alphabet():
    rows=["ABCDEFGHIJ","KLMNOPQRST","UVWXYZÄÖÜ","abcdefghij","klmnopqrst","uvwxyzäöüß","0123456789","’.,!–&€"]
    CW,RH,K=182,196,1.0
    o=['<defs><marker id="pf" orient="auto" markerWidth="17" markerHeight="17" refX="4" refY="3.5" markerUnits="userSpaceOnUse" viewBox="0 0 7 7"><path d="M0 0L7 3.5L0 7Z" fill="#E8B23C" stroke="#2E2118" stroke-width=".7"/></marker></defs>']
    # marker in glyph space: scale handled since userSpaceOnUse within transformed g
    for r,row in enumerate(rows):
        y0=r*RH+52  # Oberlinie
        o.append(f'<path d="M0 {y0}H1820M0 {y0+100}H1820" stroke="#4F86B8" stroke-width="1.4"/><path d="M0 {y0+40}H1820" stroke="#4F86B8" stroke-width="1.2" stroke-dasharray="7 6"/><path d="M0 {y0+135}H1820" stroke="#4F86B8" stroke-width="1" stroke-dasharray="2 6" opacity=".7"/>')
        for c,ch in enumerate(row):
            w,st=G[ch]
            x0=c*CW+(CW-w)/2
            g=f'<g transform="translate({x0:.1f},{y0})" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            g+=f'<path d="{" ".join(st)}" stroke="#2E2118" stroke-width="13"/>'
            n=0; used=[]
            for s in st:
                m=re.match(r'M(-?[\d.]+) (-?[\d.]+)',s)
                sx,sy=float(m.group(1)),float(m.group(2))
                if s.endswith('v.1'): continue
                n+=1
                g+=f'<path d="{s}" stroke="#F3C766" stroke-width="2.6" marker-end="url(#pf)"/>'
                # Nummer neben dem Strichanfang
                ox=-15 if sx<=w/2 else 15; oy=-12 if sy<50 else 20
                if ch in 'abdgqoOQ0689äöCGce€S s235' and n==1: ox,oy=(17,-12)
                if any(abs(sx-ux)<8 and abs(sy-uy)<8 for ux,uy in used): ox=-ox if ox<0 else 15; ox=abs(ox)+ (4 if sx<=w/2 else 0)
                used.append((sx,sy))
                g+=f'<text x="{sx+ox:.0f}" y="{sy+oy:.0f}" text-anchor="middle" class="nr">{n}</text>'
            g+='</g>'
            o.append(g)
    return f'<svg viewBox="-4 0 1828 {len(rows)*RH+6}" role="img" aria-label="Plakatschrift-Alphabet mit Hilfslinien und Strichrichtung">{"".join(o)}</svg>'
