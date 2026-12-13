import math, random
OUT='#2E2118'
def f(v): return ('%.1f'%v).rstrip('0').rstrip('.')
def el(cx,cy,rx,ry,fill,stroke=None,sw=4,extra=''):
    s=f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"'
    if stroke: s+=f' stroke="{stroke}" stroke-width="{sw}"'
    return s+f' {extra}/>'
def rect(x,y,w,h,fill,stroke=None,sw=4,rx=0,extra=''):
    s=f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{f(rx)}" fill="{fill}"'
    if stroke: s+=f' stroke="{stroke}" stroke-width="{sw}"'
    return s+f' {extra}/>'
def path(d,fill='none',stroke=None,sw=4,extra=''):
    s=f'<path d="{d}" fill="{fill}"'
    if stroke: s+=f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"'
    return s+f' {extra}/>'
def shadow(cx,cy,rx,ry=None,op=.2):
    return el(cx,cy,rx,ry or rx*.16,'#2E2118',extra=f'opacity="{op}"')
def g(inner,tr=''):
    return f'<g transform="{tr}">{inner}</g>' if tr else f'<g>{inner}</g>'

def striezel(cx,cy,sc=1,rot=-4,n=6,seed=3):
    rnd=random.Random(seed); o=[]
    step=37; x0=-(n-1)*step/2-9
    items=[]
    for i in range(n):
        k=1-0.16*abs(i-(n-1)/2)/((n-1)/2)**1 if n>1 else 1
        k=1-0.22*(abs(i-(n-1)/2)/((n-1)/2))**2
        items.append((x0+i*step, -13*k, 40, k))
    for i in range(n):
        k=1-0.22*(abs(i+.5-(n-1)/2)/((n-1)/2))**2
        items.append((x0+i*step+19, 13*k, -40, k))
    # order: top row first (behind), then bottom row over it, left to right
    top=items[:n]; bot=items[n:]
    seq=[]
    for i in range(n): seq.append(top[i])
    for i in range(n): seq.append(bot[i])
    for (x,y,r,k) in seq:
        s=el(0,0,34*k,20*k,'#D9A04C','#7A4619',5)
        s+=el(-3,-5.5,21*k,8*k,'#EBBE72')
        for j in range(4):
            px=rnd.uniform(-20,20)*k; py=rnd.uniform(-9,8)*k
            s+=f'<rect x="{f(px)}" y="{f(py)}" width="3.8" height="2.8" rx="1" fill="#FFFDF7" transform="rotate({rnd.randint(0,90)} {f(px)} {f(py)})"/>'
        o.append(g(s,f'translate({f(x)},{f(y)}) rotate({r})'))
    return g(''.join(o),f'translate({f(cx)},{f(cy)}) rotate({rot}) scale({sc})')

def board(cx,cy,w,h,rot=0,fill='#B98452',st='#6B4428'):
    # schraeg von oben gesehenes Holzbrettl mit Griffloch
    s=rect(-w/2,-h/2+5,w,h,st,rx=h/2.2)
    s+=rect(-w/2,-h/2,w,h,fill,st,4,rx=h/2.2)
    s+=path(f'M{f(-w/2+22)} {f(-h*0.12)}H{f(w/2-26)}M{f(-w/2+34)} {f(h*0.2)}H{f(w/2-40)}',stroke='#A06E3F',sw=2.5)
    return g(s,f'translate({f(cx)},{f(cy)}) rotate({rot})')

def bottle_oil(x,b,sc=1):
    s=shadow(8,0,44,7)
    d='M-28 -6Q-28 0 -22 0H22Q28 0 28 -6V-138C28 -166 11 -170 11 -192V-222H-11V-192C-11 -170 -28 -166 -28 -138Z'
    s+=path(d,'#1C2A19','#0F170E',4)
    s+=path('M-19 -128C-19 -152 -6 -164 -5 -186',stroke='#4E6B45',sw=5)
    s+=path('M-19 -20V-30',stroke='#4E6B45',sw=5)
    # Kapsel
    s+=rect(-13,-236,26,30,'#C8922E','#7A5512',4,rx=4)
    s+=path('M-13 -214H13',stroke='#7A5512',sw=2.5)
    # Etikett
    s+=rect(-28,-118,56,84,'#F6EFE2','#0F170E',4)
    s+=rect(-22,-112,44,72,'none','#2F4A2B',1.8)
    s+=path('M0 -104C-11 -90 -14 -82 -14 -75A14 14 0 0 0 14 -75C14 -82 11 -90 0 -104Z','#2F4A2B')
    s+=path('M0 -90C-5 -82 -7 -78 -7 -74A7 7 0 0 0 7 -74C7 -78 5 -82 0 -90Z','#D9962F')
    s+=path('M-15 -52H15M-10 -46H10',stroke='#2F4A2B',sw=2.4)
    return g(s,f'translate({f(x)},{f(b)}) scale({sc})')

def bottle_most(x,b,sc=1):
    s=shadow(8,0,40,7)
    d='M-24 -6Q-24 0 -18 0H18Q24 0 24 -6V-120C24 -156 9 -168 9 -196V-226H-9V-196C-9 -168 -24 -156 -24 -120Z'
    s+=path(d,'#DDA63C','#7A4619',4)
    s+=path('M-22 -150C-18 -160 -12 -168 -9.5 -182H9.5C12 -168 18 -160 22 -150Z','#EFD08A')  # Luft oben
    s+=path('M-15 -116C-15 -140 -5 -152 -4 -176',stroke='#F6E2AE',sw=5)
    s+=path('M-15 -14V-22',stroke='#F6E2AE',sw=5)
    # Buegelverschluss
    s+=rect(-12,-238,24,16,'#FBF7EE','#7A4619',4,rx=5)
    s+=rect(-11,-224,22,7,'#A8322B','#7A4619',3,rx=2)
    s+=path('M-11 -214C-22 -208 -20 -196 -10 -194M11 -214C22 -208 20 -196 10 -194',stroke='#5A4636',sw=2.5)
    # Etikett
    s+=rect(-24,-104,48,74,'#A8322B','#6E1A15',4)
    s+=el(0,-76,15,15,'#FBF7EE')
    s+='<g transform="translate(0,-75) scale(.42)">'+ic_apple('#A8322B','#2F4A2B')+'</g>'
    s+=path('M-13 -52H13M-9 -45H9',stroke='#FBF7EE',sw=2.4)
    return g(s,f'translate({f(x)},{f(b)}) scale({sc})')

def pumpkin(x,b,r,col='#D98A2B',dark='#8A4B12',light='#EBAA4E',stem='#5E7A3A',shad=True):
    s=shadow(4,0,r*1.05,r*.14) if shad else ''
    cy=-0.74*r
    for dx,rx,ry in [(-.62,.42,.66),(.62,.42,.66),(-.33,.42,.72),(.33,.42,.72)]:
        s+=el(dx*r,cy,rx*r,ry*r,col,dark,4)
    s+=path(f'M{f(-3)} {f(cy-0.72*r)}C{f(-4)} {f(cy-1.0*r)} {f(2)} {f(cy-1.06*r)} {f(0.16*r)} {f(cy-1.08*r)}L{f(0.2*r)} {f(cy-0.95*r)}C{f(0.1*r)} {f(cy-0.95*r)} {f(0.09*r)} {f(cy-0.85*r)} {f(0.1*r)} {f(cy-0.7*r)}Z',stem,'#33421F',3.5)
    s+=el(0,cy,.33*r,.75*r,col,dark,4)
    s+=path(f'M{f(-.14*r)} {f(cy-.5*r)}C{f(-.2*r)} {f(cy-.25*r)} {f(-.2*r)} {f(cy+.05*r)} {f(-.16*r)} {f(cy+.25*r)}',stroke=light,sw=max(3,r*.09))
    s+=path(f'M{f(-.62*r)} {f(cy-.38*r)}C{f(-.7*r)} {f(cy-.2*r)} {f(-.72*r)} {f(cy)} {f(-.7*r)} {f(cy+.14*r)}',stroke=light,sw=max(2.5,r*.07))
    return g(s,f'translate({f(x)},{f(b)})')

def apple(x,b,r,col='#A8322B',dark='#6E1A15',leaf=True,shad=True,rot=0):
    s=shadow(3,0,r*1.0,r*.16) if shad else ''
    R=r
    d=(f'M0 {f(-1.62*R)}C{f(-.45*R)} {f(-1.95*R)} {f(-1.08*R)} {f(-1.72*R)} {f(-1.08*R)} {f(-1.02*R)}'
       f'C{f(-1.08*R)} {f(-.38*R)} {f(-.62*R)} 0 {f(-.26*R)} 0C{f(-.1*R)} 0 {f(-.06*R)} {f(-.07*R)} 0 {f(-.07*R)}'
       f'C{f(.06*R)} {f(-.07*R)} {f(.1*R)} 0 {f(.26*R)} 0C{f(.62*R)} 0 {f(1.08*R)} {f(-.38*R)} {f(1.08*R)} {f(-1.02*R)}'
       f'C{f(1.08*R)} {f(-1.72*R)} {f(.45*R)} {f(-1.95*R)} 0 {f(-1.62*R)}Z')
    b_=path(d,col,dark,4)
    b_+=path(f'M{f(-.7*R)} {f(-1.3*R)}C{f(-.82*R)} {f(-1.1*R)} {f(-.82*R)} {f(-.85*R)} {f(-.74*R)} {f(-.66*R)}',stroke='#D5604F',sw=max(3,R*.16))
    b_+=path(f'M0 {f(-1.58*R)}C{f(.02*R)} {f(-1.85*R)} {f(.1*R)} {f(-2.0*R)} {f(.2*R)} {f(-2.1*R)}',stroke='#4A2E1B',sw=max(3,R*.13))
    if leaf:
        b_+=path(f'M{f(.12*R)} {f(-1.86*R)}C{f(.3*R)} {f(-2.3*R)} {f(.8*R)} {f(-2.35*R)} {f(1.0*R)} {f(-2.3*R)}C{f(.95*R)} {f(-1.95*R)} {f(.55*R)} {f(-1.75*R)} {f(.12*R)} {f(-1.86*R)}Z','#5E7A3A','#33421F',3)
    return g(s+g(b_,f'rotate({rot} 0 {f(-R)})'),f'translate({f(x)},{f(b)})')

def candle(x,b,w,h,glow=True):
    s=''
    if glow: s+=el(0,-h-26,46,46,'#F3D58A',extra='opacity=".35"')+el(0,-h-26,26,26,'#F7E3A8',extra='opacity=".55"')
    s+=path(f'M{f(-w/2)} 0V{f(-h)}A{f(w/2)} {f(w*.16)} 0 0 1 {f(w/2)} {f(-h)}V0A{f(w/2)} {f(w*.16)} 0 0 1 {f(-w/2)} 0Z','#FBF7EE','#8A6A45',4)
    s+=el(0,-h,w/2,w*.16,'#E9DFCB','#8A6A45',3)
    s+=path(f'M{f(-w/2+7)} {f(-h+14)}V{f(-12)}',stroke='#FFFFFF',sw=4)
    s+=path(f'M{f(w/2-8)} {f(-h+16)}V{f(-10)}',stroke='#E9DFCB',sw=5)
    s+=path(f'M0 {f(-h)}V{f(-h-9)}',stroke='#2E2118',sw=3)
    s+=path(f'M0 {f(-h-50)}C-13 {f(-h-30)} -13 {f(-h-8)} 0 {f(-h-7)}C13 {f(-h-8)} 13 {f(-h-30)} 0 {f(-h-50)}Z','#E6A52E','#A8322B',0)
    s+=path(f'M0 {f(-h-50)}C-13 {f(-h-30)} -13 {f(-h-8)} 0 {f(-h-7)}C13 {f(-h-8)} 13 {f(-h-30)} 0 {f(-h-50)}Z','#E6A52E','#B5701A',3)
    s+=path(f'M0 {f(-h-32)}C-6 {f(-h-22)} -6 {f(-h-12)} 0 {f(-h-11)}C6 {f(-h-12)} 6 {f(-h-22)} 0 {f(-h-32)}Z','#FBF0C8')
    return g(s,f'translate({f(x)},{f(b)})')

def crate(x,b,w,h,slats=3,fill='#C99B63',st='#6B4428',inner='#7A5230'):
    s=rect(-w/2,-h,w,h,inner,st,4,rx=3)
    sh=(h-(slats-1)*5)/slats
    for i in range(slats):
        y=-h+i*(sh+5)
        s+=rect(-w/2,y,w,sh,fill,st,4,rx=3)
        s+=path(f'M{f(-w/2+26)} {f(y+sh/2)}H{f(w/2-30)}',stroke='#B08350',sw=2.2)
    s+=rect(-w/2,-h,13,h,'#B98452',st,4,rx=3)+rect(w/2-13,-h,13,h,'#B98452',st,4,rx=3)
    for sx in (-w/2+6.5,w/2-6.5):
        for i in range(slats):
            s+=el(sx,-h+i*(sh+5)+sh/2,1.8,1.8,st)
    return g(s,f'translate({f(x)},{f(b)})')

def ear(x,y,rot,sc=1,col='#D9A441',st='#8A5E14',stem=60,sw=2.6):
    s=path(f'M0 {f(32+stem)}V-8',stroke=st,sw=3.4)
    for yy in (18,5,-8):
        s+=path(f'M0 {yy}q-14 -3 -13 -17q12 3 13 17Z',col,st,sw)
        s+=path(f'M0 {yy}q14 -3 13 -17q-12 3 -13 17Z',col,st,sw)
    s+=path('M0 -8C-6.5 -16 -5.5 -26 0 -34C5.5 -26 6.5 -16 0 -8Z',col,st,sw)
    s+=path('M-12 -9L-17 -30M12 -9L17 -30M0 -34V-52M-12 4L-20 -14M12 4L20 -14',stroke=st,sw=1.8)
    return g(s,f'translate({f(x)},{f(y)}) rotate({rot}) scale({sc}) translate(0,{f(-(32+stem))})')

def jug(x,b,sc=1):
    s=shadow(4,0,36,6)
    s+=path('M22 -62C44 -64 46 -30 24 -26',stroke='#6B4428',sw=9)+path('M22 -62C44 -64 46 -30 24 -26',stroke='#D8C6A4',sw=3.5)
    s+=path('M-20 -84C-20 -70 -30 -60 -30 -36C-30 -14 -22 0 -14 0H14C22 0 30 -14 30 -36C30 -60 20 -70 20 -84Z','#E9DFCB','#6B4428',4)
    s+=path('M-29 -42C-29 -16 -22 -2 -14 -2H14C22 -2 29 -16 29 -42Z','#8A5A2E')
    s+=path('M-20 -84C-20 -70 -30 -60 -30 -36C-30 -14 -22 0 -14 0H14C22 0 30 -14 30 -36C30 -60 20 -70 20 -84Z','none','#6B4428',4)
    s+=el(0,-84,20,5,'#5A4636','#6B4428',4)
    s+=path('M-19 -60C-22 -52 -23 -46 -23 -40',stroke='#FBF7EE',sw=4)
    return g(s,f'translate({f(x)},{f(b)}) scale({sc})')

def loaf(x,b,w=120,h=64,seed=5):
    rnd=random.Random(seed)
    s=shadow(4,0,w*.55,8)
    d=f'M{f(-w/2)} -8C{f(-w/2)} {f(-h*1.15)} {f(-w*.2)} {f(-h)} 0 {f(-h)}C{f(w*.2)} {f(-h)} {f(w/2)} {f(-h*1.15)} {f(w/2)} -8Q{f(w/2)} 0 {f(w/2-10)} 0H{f(-w/2+10)}Q{f(-w/2)} 0 {f(-w/2)} -8Z'
    s+=path(d,'#8A5A2E','#4A2E1B',4)
    s+=path(f'M{f(-w*.38)} {f(-h*.55)}C{f(-w*.3)} {f(-h*.82)} {f(-w*.1)} {f(-h*.88)} {f(w*.05)} {f(-h*.88)}',stroke='#A87542',sw=6)
    for sx in (-.16,.06,.28):
        s+=path(f'M{f(sx*w-9)} {f(-h*.36)}C{f(sx*w-4)} {f(-h*.6)} {f(sx*w+3)} {f(-h*.74)} {f(sx*w+12)} {f(-h*.86)}',stroke='#E9DFCB',sw=4)
    for i in range(9):
        a=rnd.uniform(-1,1); px=a*w*.4; py=-rnd.uniform(.1,.3)*h
        s+=f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="5" ry="2.6" fill="#5E7A3A" stroke="#2F4A2B" stroke-width="1.2" transform="rotate({rnd.randint(-70,70)} {f(px)} {f(py)})"/>'
    return g(s,f'translate({f(x)},{f(b)})')

def bowl(x,b,w=84,seed=2,fill='#FBF7EE',st='#8A6A45',seedcol='#3F5C33',seedst='#22361F'):
    rnd=random.Random(seed)
    s=shadow(3,0,w*.5,6)
    top=-w*.42
    s+=el(0,top,w/2,w*.13,'#D8C6A4',st,4)
    seeds=''
    for i in range(22):
        a=rnd.uniform(-1,1); px=a*w*.36; py=top-rnd.uniform(-2,14)*(1-abs(a)*.7)
        seeds+=f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="6.5" ry="3.3" fill="{seedcol}" stroke="{seedst}" stroke-width="1.4" transform="rotate({rnd.randint(-60,60)} {f(px)} {f(py)})"/>'
    s+=seeds
    s+=path(f'M{f(-w/2)} {f(top)}C{f(-w/2)} {f(top+w*.3)} {f(-w*.25)} 0 {f(-w*.16)} 0H{f(w*.16)}C{f(w*.25)} 0 {f(w/2)} {f(top+w*.3)} {f(w/2)} {f(top)}A{f(w/2)} {f(w*.13)} 0 0 1 {f(-w/2)} {f(top)}Z',fill,st,4)
    s+=path(f'M{f(-w*.36)} {f(top+w*.16)}C{f(-w*.3)} {f(top+w*.26)} {f(-w*.24)} {f(top+w*.31)} {f(-w*.18)} {f(top+w*.34)}',stroke='#FFFFFF',sw=4)
    return g(s,f'translate({f(x)},{f(b)})')

def glass(x,b,h=62,w=40,liq='#DDA63C'):
    s=shadow(3,0,w*.55,5)
    tw=w/2; bw=w*.36
    s+=path(f'M{f(-tw+2.5)} {f(-h*.7)}L{f(-bw)} -3H{f(bw)}L{f(tw-2.5)} {f(-h*.7)}Z',liq)
    s+=el(0,-h*.7,tw-3,4,'#EFD08A')
    s+=path(f'M{f(-tw)} {f(-h)}L{f(-bw)} -2Q{f(-bw)} 0 {f(-bw+3)} 0H{f(bw-3)}Q{f(bw)} 0 {f(bw)} -2L{f(tw)} {f(-h)}','#FBF7EE','#7A4619',3.5,'fill-opacity=".35"')
    s+=el(0,-h,tw,4.5,'none','#7A4619',3)
    s+=path(f'M{f(-tw+8)} {f(-h*.6)}L{f(-bw+6)} -10',stroke='#FBF7EE',sw=3.5)
    return g(s,f'translate({f(x)},{f(b)})')

def cheese_wheel(x,b,rx=78,h=46,ry=17):
    s=shadow(4,2,rx*1.05,9)
    s+=path(f'M{-rx} {-h}V{-ry}A{rx} {ry} 0 0 0 {rx} {-ry}V{-h}Z','#E3B448','#8A5E14',4)
    s+=path(f'M{-rx+10} {-h+ry+4}V{-ry-2}',stroke='#F2D27A',sw=6)
    s+=path(f'M{-rx*.55} {-h*.52}A{rx} {ry} 0 0 0 {rx*.75} {-h*.5}',stroke='#C8922E',sw=3)
    s+=el(0,-h,rx,ry,'#F2D27A','#8A5E14',4)
    # angeschnittenes Stueck (Kerbe vorne rechts)
    s+=path(f'M0 {-h}L{f(rx*.36)} {f(-h+ry*.93)}L{f(rx*.36)} {f(-ry*.07+0)}L0 {f(-h+ry*2.2)}Z','#F8E3A0','#8A5E14',3.5)
    s+=path(f'M0 {-h}L{f(rx*.78)} {f(-h+ry*.62)}L{f(rx*.78)} {f(-ry*.38)}L{f(rx*.36)} {f(-ry*.07)}L{f(rx*.36)} {f(-h+ry*.93)}Z','#FBEEC0','#8A5E14',3.5)
    for (cx,cy,r) in [(rx*.5,-h+ry*1.5,4.5),(rx*.62,-h*.42,3.2),(rx*.2,-h*.62,3.5),(rx*.14,-h*.25+0,2.6)]:
        s+=el(cx,cy,r,r,'#E3B448','#B5852A',1.5)
    return g(s,f'translate({f(x)},{f(b)})')

def cheese_wedge(x,b,w=70,h=40):
    s=shadow(3,1,w*.55,6)
    s+=path(f'M{-w/2} {-h}L{w/2} {f(-h*.72)}V0H{-w/2}Z','#FBEEC0','#8A5E14',4)
    s+=path(f'M{-w/2} {-h}L{f(w*.12)} {f(-h*1.32)}L{w/2} {f(-h*.72)}Z','#F2D27A','#8A5E14',4)
    for (cx,cy,r) in [(-w*.25,-h*.45,5.5),(w*.1,-h*.25,4),(w*.28,-h*.5,3),(-w*.05,-h*.7,2.6)]:
        s+=el(cx,cy,r,r,'#E3B448','#B5852A',1.5)
    return g(s,f'translate({f(x)},{f(b)})')

def speck(x,b,w=96,h=40):
    # geselchter Speck: Schwarte, Fett- und Fleischschichten, Schnittflaeche rechts
    s=''
    s+=rect(-w/2,-h,w,h,'#8E2F26','#4A1712',4,rx=9)
    s+=path(f'M{-w/2+4} {f(-h*.58)}C{-w*.2} {f(-h*.7)} {w*.1} {f(-h*.46)} {w/2-4} {f(-h*.6)}',stroke='#F3E3C8',sw=7)
    s+=path(f'M{-w/2+4} {f(-h*.22)}C{-w*.15} {f(-h*.32)} {w*.15} {f(-h*.12)} {w/2-4} {f(-h*.26)}',stroke='#F3E3C8',sw=5)
    s+=path(f'M{-w/2+6} {-h+3}H{w/2-6}',stroke='#4A2E1B',sw=7)
    s+=rect(-w/2,-h,w,h,'none','#4A1712',4,rx=9)
    return g(s,f'translate({f(x)},{f(b)})')

def speck_slices(x,b,n=3,w=30,h=42,dx=17):
    s=''
    for i in range(n):
        t=rect(-w/2,-h,w,h,'#B5463A','#4A1712',3.2,rx=7)
        t+=path(f'M{-w/2+3} {f(-h*.62)}C{-w*.2} {f(-h*.72)} {w*.1} {f(-h*.5)} {w/2-3} {f(-h*.62)}',stroke='#F3E3C8',sw=6)
        t+=path(f'M{-w/2+3} {f(-h*.26)}C{-w*.15} {f(-h*.34)} {w*.15} {f(-h*.16)} {w/2-3} {f(-h*.28)}',stroke='#F3E3C8',sw=4)
        t+=path(f'M{-w/2+5} {-h+3}H{w/2-5}',stroke='#4A2E1B',sw=5)
        t+=rect(-w/2,-h,w,h,'none','#4A1712',3.2,rx=7)
        s+=g(t,f'translate({i*dx},{i*1.5}) rotate({-14+i*3}) skewX(-8)')
    return g(s,f'translate({f(x)},{f(b)})')

def salami(x,b,l=110,r=15,rot=-8):
    s=path(f'M{-l/2-10} 0L{-l/2} 0M{l/2} 0L{l/2+9} 0',stroke='#E9DFCB',sw=4)
    s+=rect(-l/2,-r,l,2*r,'#6E2B22','#3A130F',4,rx=r)
    s+=path(f'M{-l/2+14} {-r*.45}H{l/2-22}',stroke='#96483C',sw=5)
    for i in range(7):
        s+=el(-l/2+18+i*(l-36)/6,(r*.35 if i%2 else -r*.05),2.2,2.2,'#F3E3C8')
    return g(s,f'translate({f(x)},{f(b-r)}) rotate({rot})')

def leaf(x,y,rot,sc=1,col='#C8922E',st='#8A5E14'):
    s=path('M0 0C-12 -8 -14 -24 0 -40C14 -24 12 -8 0 0Z',col,st,2.5)+path('M0 0V-30M0 -12L-6 -19M0 -12L6 -19M0 -22L-4 -27M0 -22L4 -27',stroke=st,sw=1.6)
    return g(s,f'translate({f(x)},{f(y)}) rotate({rot}) scale({sc})')
def kernel(x,y,rot,sc=1):
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(7*sc)}" ry="{f(3.6*sc)}" fill="#3F5C33" stroke="#22361F" stroke-width="1.5" transform="rotate({rot} {f(x)} {f(y)})"/>'

# Icons (einfarbig), Mittelpunkt 0,0, Groesse ca. 40
def ic_ear(c): 
    s=''.join(f'<path d="M0 {yy}q-12 -3 -11 -15q10 3 11 15Z M0 {yy}q12 -3 11 -15q-10 3 -11 15Z" fill="{c}"/>' for yy in (17,5,-7))
    return s+f'<path d="M0 -7C-6 -14 -5 -23 0 -30C5 -23 6 -14 0 -7Z" fill="{c}"/><path d="M0 30V10" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
def ic_drop(c): return f'<path d="M0 -27C-14 -9 -19 2 -19 9A19 19 0 0 0 19 9C19 2 14 -9 0 -27Z" fill="{c}"/>'
def ic_apple(c,leafc=None): return f'<path d="M0 -13C-7 -19 -20 -15 -20 0C-20 14 -11 25 -4 25C-2 25 -1 24 0 24C1 24 2 25 4 25C11 25 20 14 20 0C20 -15 7 -19 0 -13Z" fill="{c}"/><path d="M1 -14C1 -20 5 -26 9 -28" stroke="{c}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M7 -22C11 -30 18 -30 21 -29C20 -23 14 -19 7 -22Z" fill="{leafc or c}"/>'
def ic_cheese(c,hole='#6B4428'): return f'<path d="M-24 14V-4L10 -22L24 -6V14Z" fill="{c}"/><circle cx="-8" cy="4" r="4.5" fill="{hole}"/><circle cx="9" cy="6" r="3.2" fill="{hole}"/><circle cx="3" cy="-7" r="2.6" fill="{hole}"/>'
