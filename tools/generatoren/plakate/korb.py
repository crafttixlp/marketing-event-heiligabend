from lib import *
def korb():
    o=[]
    # Kreisflaeche
    o.append(el(500,470,440,440,'#F6EFE2'))
    o.append(el(500,470,414,414,'none','#C8922E',2.5,'stroke-dasharray="1 11" stroke-linecap="round"'))
    o.append(el(500,792,330,26,'#2E2118',extra='opacity=".14"'))
    # Henkel hinten
    o.append(path('M214 520C214 190 786 190 786 520',stroke='#4A2E1B',sw=34))
    o.append(path('M214 520C214 190 786 190 786 520',stroke='#B98452',sw=24))
    o.append(path('M232 470C250 250 520 232 620 262',stroke='#D2A470',sw=5))
    # Korb innen (Rueckwand)
    o.append(path('M190 520H810L786 600H214Z','#7A5230','#4A2E1B',5))
    # Inhalt hinten: Flaschen
    o.append(g(bottle_oil(0,0,1.62),'translate(356,552) rotate(-7)'))
    o.append(g(bottle_most(0,0,1.62),'translate(524,556) rotate(5)'))
    # Kaese
    o.append(g(cheese_wedge(0,0,74,40),'translate(678,520) scale(2.1) rotate(6)'))
    # Speck
    o.append(g(speck(0,0,96,42),'translate(628,548) scale(1.75) rotate(-10)'))
    o.append(path('M200 548C260 500 330 530 400 512C470 496 540 540 610 520C680 500 750 530 800 548Z','#FBF7EE','#8A6A45',5))
    # Striezel vorne
    o.append(striezel(392,512,1.7,-5,6,seed=9))
    # Apfel + Aehren als Deko
    o.append(apple(752,560,40,shad=False,rot=10))
    # Korb vorne: Spankorb mit geflochtenen Spaenen
    o.append(path('M176 560H824L776 770Q772 786 756 786H244Q228 786 224 770Z','#C99B63','#4A2E1B',6))
    import random
    cols=['#C99B63','#B98452','#D2A470']
    rows=4; top=592; bot=784
    for r in range(rows):
        y0=top+(bot-top)*r/rows; y1=top+(bot-top)*(r+1)/rows
        def xl(y): return 176+(224-176)*(y-560)/(770-560)
        def xr(y): return 824-(824-776)*(y-560)/(770-560)
        n=9
        for i in range(n):
            a0=i/n; a1=(i+1)/n
            x00=xl(y0)+(xr(y0)-xl(y0))*a0; x01=xl(y0)+(xr(y0)-xl(y0))*a1
            x10=xl(y1)+(xr(y1)-xl(y1))*a0; x11=xl(y1)+(xr(y1)-xl(y1))*a1
            c=cols[(i+r)%2*1+ (1 if (i+r)%2==0 else 0) if False else (i+r)%2]
            if r==rows-1:
                continue
            o.append(path(f'M{f(x00)} {f(y0)}H{f(x01)}L{f(x11)} {f(y1)}H{f(x10)}Z',c,'#6B4428',3))
    # unterste Reihe sauber (mit Rundung): nur Linien
    y0=top+(bot-top)*3/4
    for i in range(1,9):
        xa=xl(y0)+(xr(y0)-xl(y0))*i/9; xb=xl(770)+(xr(770)-xl(770))*i/9
        o.append(path(f'M{f(xa)} {f(y0)}L{f(xb)} 784',stroke='#6B4428',sw=3))
    for i in range(9):
        if (i+3)%2:
            xa=xl(y0)+(xr(y0)-xl(y0))*(i+.5)/9
            o.append(path(f'M{f(xa-18)} {f(y0+24)}h36',stroke='#B08350',sw=4))
    # Rand
    o.append(rect(164,548,672,46,'#B98452','#4A2E1B',6,rx=12))
    o.append(path('M190 564H810',stroke='#D2A470',sw=5))
    o.append(path('M176 560H824L776 770Q772 786 756 786H244Q228 786 224 770Z','none','#4A2E1B',6))
    # Henkelansatz
    for x in (214,786):
        o.append(rect(x-22,520,44,84,'#B98452','#4A2E1B',5,rx=8)); o.append(el(x,548,5,5,'#4A2E1B')); o.append(el(x,578,5,5,'#4A2E1B'))
    o.append(path('M318 552H592C590 600 560 640 520 668C490 690 470 720 452 730C434 704 400 690 372 664C340 634 322 600 318 552Z','#FBF7EE','#8A6A45',5))
    o.append(path('M352 556C356 600 372 630 398 652M556 556C552 600 530 634 500 656',stroke='#A8322B',sw=6,extra='opacity=".8"'))
    o.append(path('M372 556C376 596 390 622 412 642M536 556C532 596 514 626 488 646',stroke='#A8322B',sw=2.5,extra='opacity=".8"'))
    o.append(leaf(150,800,-70,1.3)); o.append(leaf(842,806,62,1.1,'#A8322B','#6E1A15'))
    o.append(kernel(880,770,20,1.4)); o.append(kernel(120,760,-30,1.4)); o.append(kernel(905,790,-40,1.4))
    return ''.join(o)
if __name__=='__main__':
    open('/tmp/plakate/korb.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="40 10 920 900">{korb()}</svg>')
