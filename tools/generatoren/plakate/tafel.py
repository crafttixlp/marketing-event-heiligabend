from lib import *
W,H=1000,760
def tafel():
    o=[]
    # Hintergrund-Bogen
    o.append(path('M70 590V440A430 322 0 0 1 930 440V590Z','#E9DFCB'))
    o.append(path('M98 590V440A402 296 0 0 1 902 440V590',stroke='#D8C6A4',sw=2.5,extra='stroke-dasharray="1 11"'))
    # Boden
    o.append(el(500,738,470,16,'#2E2118',extra='opacity=".13"'))
    # Tischbeine (Boecke)
    for x in (150,850):
        o.append(path(f'M{x-18} 585L{x-46} 736H{x-24}L{x} 610L{x+24} 736H{x+46}L{x+18} 585Z','#8A5A2E','#4A2E1B',4))
        o.append(path(f'M{x-33} 690H{x+33}',stroke='#4A2E1B',sw=4))
    o.append(path('M150 660H850',stroke='#4A2E1B',sw=12)); o.append(path('M150 660H850',stroke='#8A5A2E',sw=5))
    # Tischplatte
    bx0,bx1,by=130,870,468; fx0,fx1,fy=36,964,566
    o.append(path(f'M{bx0} {by}H{bx1}L{fx1} {fy}H{fx0}Z','#C99B63','#4A2E1B',4))
    def px(xf,t): return 500+(xf-500)*((bx1-bx0)/(fx1-fx0)+(1-(bx1-bx0)/(fx1-fx0))*t)
    def py(t): return by+(fy-by)*t
    for t in (.24,.5,.76):
        o.append(path(f'M{f(px(fx0,t)+3)} {f(py(t))}H{f(px(fx1,t)-3)}',stroke='#A87542',sw=2.5))
    import random
    r=random.Random(7)
    for i in range(14):
        t0=r.choice([.12,.37,.63,.88]); xf=r.uniform(60,940)
        o.append(path(f'M{f(px(xf,t0))} {f(py(t0))}h{r.randint(26,60)}',stroke='#B98452',sw=2.2))
    # Laeufer in den 4 Hoffarben
    cols=[('#C8922E','#8A5E14','#E6B455'),('#2F4A2B','#16260F','#4E6B45'),('#A8322B','#6E1A15','#C9523F'),('#6B4428','#3A2413','#8A5A2E')]
    xs=[190,398,602,810]; hw=78
    icons=[ic_ear,ic_drop,lambda c:ic_apple(c),lambda c:ic_cheese(c,'#6B4428')]
    front=[]
    for (c,d,l),xf,ic in zip(cols,xs,icons):
        o.append(path(f'M{f(px(xf-hw,0))} {by}H{f(px(xf+hw,0))}L{xf+hw} {fy}H{xf-hw}Z',c,d,4))
        o.append(path(f'M{f(px(xf-hw+12,0.03))} {f(py(.03))}L{xf-hw+12} {fy-2}M{f(px(xf+hw-12,0.03))} {f(py(.03))}L{xf+hw-12} {fy-2}',stroke=l,sw=2.2))
        hb=684
        fr=path(f'M{xf-hw} {fy+18}H{xf+hw}V{hb}L{xf} {hb-30}L{xf-hw} {hb}Z',c,d,4)
        fr+=path(f'M{xf-hw+12} {fy+20}V{hb-22}M{xf+hw-12} {fy+20}V{hb-22}',stroke=l,sw=2.2)
        fr+=el(xf,fy+54,27,27,'none','#FBF7EE',2.6)+g(ic('#FBF7EE'),f'translate({xf},{fy+54}) scale(.62)')
        front.append(fr)
    # Tischkante
    o.append(rect(fx0,fy,fx1-fx0,20,'#A87542','#4A2E1B',4,rx=3))
    o.append(path(f'M{fx0+14} {fy+10}H{fx1-14}',stroke='#8A5A2E',sw=2.2))
    # Laeufer ueber die Kante
    for (c,d,l),xf in zip(cols,xs):
        o.append(rect(xf-hw,fy-2,2*hw,24,c))
        o.append(path(f'M{xf-hw} {fy}V{fy+20}M{xf+hw} {fy}V{fy+20}',stroke=d,sw=4))
        o.append(path(f'M{xf-hw+2} {fy}H{xf+hw-2}',stroke=d,sw=2.2,extra='opacity=".55"'))
    o+=front

    for (sx,sy,sr) in [(424,262,3.4),(578,246,3.6),(452,206,3),(552,190,3.2),(500,166,3.6),(396,306,2.6),(606,298,2.6)]:
        o.append(el(sx,sy,sr,sr,'#C8922E',extra='opacity=".55"'))
    # ---------- hintere Reihe ----------
    # Mitte: Kiste mit Kerzen (hoechster Punkt)
    o.append(shadow(504,500,105,10))
    o.append(crate(500,498,176,66))
    o.append(candle(452,432,36,104))
    o.append(candle(548,432,36,78))
    o.append(candle(500,432,44,156))
    # Zone 1 hinten: Brotlaib auf Kiste, Krug mit Aehren
    o.append(shadow(140,500,74,8))
    o.append(crate(138,498,124,44,slats=2))
    o.append(loaf(138,455,112,62))
    for (rt,sc,st) in [(-34,1.0,58),(-17,1.1,84),(0,1.16,100),(17,1.1,84),(34,1.0,58)]:
        o.append(ear(268,412,rt,sc,stem=st))
    o.append(jug(268,498,1.1))
    # Zone 2 hinten: grosser Kuerbis
    o.append(pumpkin(354,508,54))
    # Zone 3 hinten: Apfelkiste
    o.append(shadow(700,502,92,9))
    for (ax,ay,rr,rt) in [(648,452,20,-8),(690,446,21,6),(733,452,20,-4),(669,462,21,10),(712,462,21,-10),(752,464,19,8)]:
        o.append(apple(ax,ay,rr,shad=False,rot=rt,leaf=(ax in (690,752))))
    o.append(crate(700,500,158,56,slats=2))
    # Zone 4 hinten: Kaeselaib
    o.append(cheese_wheel(852,504,82,52,17))
    o.append(cheese_wedge(846,437,74,36))
    # ---------- mittlere Reihe: Flaschen ----------
    o.append(bottle_oil(412,526,1.0))
    o.append(bottle_most(594,526,1.0))
    # ---------- vordere Reihe ----------
    o.append(shadow(192,558,120,10,.18))
    o.append(board(186,547,250,38,-2))
    o.append(striezel(182,527,.9,-3,6))
    o.append(pumpkin(338,560,27,'#8FA65A','#3F5C33','#B5C785','#6B4428'))
    o.append(bowl(482,558,86))
    for (kx,ky,kr) in [(408,552,20),(424,560,-30),(540,560,10),(392,560,60)]: o.append(kernel(kx,ky,kr,.9))
    o.append(glass(652,558,66,42))
    o.append(apple(706,562,22,rot=-6))
    o.append(apple(748,560,17,col='#D9A441',dark='#8A5E14',rot=8,leaf=False))
    o.append(shadow(868,562,98,10,.18))
    o.append(board(866,550,188,38,2))
    o.append(speck(842,541,92,42))
    o.append(speck_slices(900,543,n=3,dx=15))
    o.append(leaf(88,548,-62,.8)); o.append(leaf(574,558,70,.62,'#A8322B','#6E1A15')); o.append(leaf(944,540,48,.7,'#C8922E'))
    return ''.join(o)
def svg(inner,vb='0 100 1000 660',label='Gedeckte Tafel mit den Produkten der vier Höfe'):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="{label}"><title>{label}</title>{inner}</svg>'
if __name__=='__main__':
    open('/tmp/plakate/tafel.svg','w').write(svg(tafel()))
