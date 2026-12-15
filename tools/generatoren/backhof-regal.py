import subprocess, re, os, math, random, json
ROOT='/home/claude/marketing-event-heiligabend'
OUT=ROOT+'/site/firmen/backhof-kornblum/'
CACHE='/tmp/bkplakat-x7/t2p.json'
cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
GOLD='#C8922E'; BRAUN='#2E2118'; CREME='#F6EFE2'; PAPIER='#FBF7EE'; LEINEN='#E9DFCB'; WEICH='#5A4636'
def t2p(font,w,size,text,ls=0):
    k='|'.join(map(str,(font,w,size,text,ls)))
    if k not in cache:
        o=subprocess.run(['python3',ROOT+'/tools/text2path.py',font,str(w),str(size),text,str(ls)],capture_output=True,text=True,check=True).stdout.splitlines()
        cache[k]=[float(o[0].split()[1]),o[1]]
    return cache[k]
def T(font,w,size,text,x,y,fill,a='m',ls=0):
    wd,p=t2p(font,w,size,text,ls)
    x0=x-wd/2 if a=='m' else (x-wd if a=='e' else x)
    return '<g transform="translate(%.1f,%.1f)" fill="%s">%s</g>'%(x0,y,fill,p)
def embed(path,x,y,w,idsuf):
    s=open(path,encoding='utf-8').read()
    vb=re.search(r'viewBox="([^"]+)"',s).group(1); vw,vh=[float(v) for v in vb.split()[2:]]
    inner=re.sub(r'^.*?<svg[^>]*>','',s,flags=re.S); inner=re.sub(r'</svg>\s*$','',inner); inner=re.sub(r'<title>.*?</title>','',inner,flags=re.S)
    for i in set(re.findall(r'id="([^"]+)"',inner)): inner=inner.replace('"%s"'%i,'"%s%s"'%(i,idsuf)).replace('#%s)'%i,'#%s%s)'%(i,idsuf))
    return '<svg x="%.1f" y="%.1f" width="%.1f" height="%.1f" viewBox="%s">%s</svg>'%(x,y,w,w*vh/vw,vb,inner), w*vh/vw
BK=ROOT+'/site/firmen/backhof-kornblum/'; EV=ROOT+'/site/assets/brand/'

def braid(n,k,fill='#D9A04C',stroke='#8A5220',hi='#EBBE72',sw=None,sugar=0,seed=1,dark=None):
    """geflochtener Zopf, zentriert um 0,0; k = Massstab (1 = ca. 300 breit)"""
    rnd=random.Random(seed); o=[]; items=[]
    for i in range(-n,n+1):
        t=i/n; env=math.sqrt(max(0.0,1-0.68*t*t)); up=(i%2==0)
        items.append((i*118.0/n*k*1.0, (18.5 if up else -14)*env*k, 61*env*k, 35.5*env*k, -40 if up else 40))
    order=[items[-1]]+items[:-1]
    sw=sw or 5*k
    for cx,cy,rx,ry,rot in order:
        o.append('<g transform="translate(%.1f,%.1f) rotate(%d)">'%(cx,cy,rot))
        o.append('<ellipse rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="%.1f"/>'%(rx,ry,fill,stroke,sw))
        if hi: o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>'%(-rx*0.08,-ry*0.28,rx*0.62,ry*0.42,hi))
        if dark: o.append('<path d="M%.1f %.1f Q0 %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'%(-rx*0.55,ry*0.5,ry*0.95,rx*0.55,ry*0.5,dark,sw*0.8))
        for j in range(sugar):
            a=rnd.uniform(0,6.283); r=rnd.uniform(0,0.72)
            o.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#FFFDF7" transform="rotate(%d %.1f %.1f)"/>'%(rx*r*math.cos(a),ry*r*math.sin(a)-ry*0.1,3.6*k,2.6*k,0.9*k,rnd.randint(0,90),rx*r*math.cos(a),ry*r*math.sin(a)))
        o.append('</g>')
    return ''.join(o)

# ---------- Produkte vereinfacht (Regal) ----------
def signet_mini(x,y,w,suf,neg=False):
    return embed(BK+('signet-negativ.svg' if neg else 'signet.svg'),x-w/2,y-w/2,w,suf)[0]
def sackerl(x,y,w,h,band,suf,nuss=False):
    # x = links, y = Boden
    o='<g transform="translate(%.1f,%.1f)">'%(x,y-h)
    o+='<path d="M4 14 L%.1f 14 L%.1f %.1f L0 %.1f Z" fill="#DDBF90"/>'%(w-4,w,h,h)
    o+='<path d="M4 14 L10 0 L22 12 L34 0 L46 12 L58 0 L70 12 L82 0 L94 12 L%.1f 2 L%.1f 14 Z" fill="#CFAE7C"/>'%(w-8,w-4)
    o+='<rect x="12" y="26" width="%.1f" height="%.1f" rx="10" fill="#FBF7EE"/>'%(w-24,h*0.45)
    o+='<g transform="translate(%.1f,%.1f) rotate(-90)">%s</g>'%(w/2,26+h*0.225,braid(4,0.27,fill='#B97F3F' if nuss else '#DDA552',stroke='#7A4619',hi=None if nuss else '#EEC57E',sw=2))
    o+='<rect x="0" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>'%(h*0.62,w,h*0.27,band)
    o+=signet_mini(w/2,h*0.755,w*0.5,suf,neg=True)
    return o+'</g>'
def tasse(x,y,w,h,suf):
    o='<g transform="translate(%.1f,%.1f)">'%(x,y-h)
    o+='<path d="M0 %.1f L%.1f %.1f L%.1f %.1f L8 %.1f Z" fill="#C9A672"/>'%(h*0.42,w,h*0.42,w-8,h,h)
    for i in range(4):
        o+='<g transform="translate(%.1f,%.1f) rotate(-90)">%s</g>'%(w*(0.14+0.24*i),h*0.36,braid(3,0.21,stroke='#7A4619',hi='#EEC57E',sw=2))
    o+='<path d="M0 %.1f L%.1f %.1f L%.1f %.1f L8 %.1f Z" fill="#DDBF90"/>'%(h*0.5,w,h*0.5,w-8,h,h)
    o+='<rect x="2" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>'%(h*0.6,w-4,h*0.3,GOLD)
    o+=signet_mini(w/2,h*0.75,h*0.42,suf,neg=True)
    return o+'</g>'
def wecken(x,y,w,h,suf):
    o='<g transform="translate(%.1f,%.1f)">'%(x,y-h)
    o+='<rect x="2" y="2" width="%.1f" height="%.1f" rx="%.1f" fill="#D49A4A" stroke="#7A4619" stroke-width="2.5"/>'%(w-4,h-4,(h-4)/2)
    o+='<rect x="%.1f" y="8" width="%.1f" height="%.1f" rx="%.1f" fill="#E8BB72"/>'%(w*0.12,w*0.76,h*0.28,h*0.14)
    for cx,cy in ((0.18,0.6),(0.3,0.75),(0.78,0.62),(0.86,0.45),(0.7,0.8)):
        o+='<ellipse cx="%.1f" cy="%.1f" rx="3.4" ry="2.6" fill="#4A2A1A"/>'%(w*cx,h*cy)
    o+='<rect x="%.1f" y="0" width="%.1f" height="%.1f" fill="#FBF7EE"/><rect x="%.1f" y="0" width="%.1f" height="5" fill="%s"/><rect x="%.1f" y="%.1f" width="%.1f" height="5" fill="%s"/>'%(w*0.36,w*0.28,h,w*0.36,w*0.28,GOLD,w*0.36,h-5,w*0.28,GOLD)
    o+=signet_mini(w/2,h/2,w*0.24,suf)
    return o+'</g>'
def brot(x,y,w,h,suf):
    o='<g transform="translate(%.1f,%.1f)">'%(x,y-h)
    o+='<path d="M10 16 L%.1f 16 L%.1f %.1f L4 %.1f Z" fill="#B98D5C"/>'%(w-10,w-4,h,h)
    o+='<path d="M10 16 Q%.1f -14 %.1f 16 Z" fill="#7A4A22"/>'%(w/2,w-10)
    for i,(cx,cy) in enumerate(((0.3,6),(0.42,1),(0.55,4),(0.68,7),(0.48,10))):
        o+='<ellipse cx="%.1f" cy="%.1f" rx="5" ry="2.6" fill="#3F6B36" transform="rotate(%d %.1f %.1f)"/>'%(w*cx,cy,(-25,20,-10,30,5)[i],w*cx,cy)
    o+='<path d="M10 16 L%.1f 16 L%.1f 30 L8.5 30 Z" fill="#A87B4B"/>'%(w-10,w-8.5)
    lw=w*0.66; lh=h*0.56
    o+='<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="6" fill="#FBF7EE"/>'%((w-lw)/2,h*0.3,lw,lh)
    o+=signet_mini(w/2,h*0.3+lh*0.36,lw*0.62,suf)
    o+='<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#2F4A2B"/>'%((w-lw)/2,h*0.3+lh*0.7,lw,lh*0.3-6)
    o+=T('SourceSans3',700,11,'BIO',w/2,h*0.3+lh*0.7+ (lh*0.3-6)/2+4,'#FBF7EE',ls=2)
    return o+'</g>'

def stopper_face(w,h,suf,big=True):
    """Regalstopper-Motiv, Ursprung links oben, Groesse w x h (Proportion 90:130)"""
    k=w/900.0; o='<g transform="scale(%.4f)">'%k
    o+='<path d="M0 0 H840 a60 60 0 0 1 60 60 V1240 a60 60 0 0 1 -60 60 H0 Z" fill="%s"/>'%GOLD
    o+='<path d="M0 1010 H900 V1240 a60 60 0 0 1 -60 60 H0 Z" fill="%s"/>'%BRAUN
    o+=embed(BK+'signet-negativ.svg',450-190,40,380,suf)[0]
    o+=T('Fraunces',700,330,'Neu',450,720,BRAUN)
    o+='<rect x="150" y="790" width="600" height="6" fill="%s"/>'%CREME
    o+=T('Fraunces-Italic',500,118,'regional',450,930,CREME)
    if big:
        o+=T('SourceSans3',700,58,'ALLERHEILIGENSTRIEZEL',450,1128,CREME,ls=5)
        o+=T('Caveat',600,92,'mit der Hand geflochten',450,1232,'#E6B455')
    else:
        o+=T('SourceSans3',700,84,'HANDGEFLOCHTEN',450,1185,CREME,ls=8)
    return o+'</g>'

# ---------- regalstopper.svg ----------
def regalstopper():
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 1560" width="140mm" height="156mm" role="img" aria-label="Regalstopper Backhof Kornblum: Neu, regional – Druckvorlage 90 × 130 mm mit Klemmlasche">'
    o+='<title>Regalstopper Backhof Kornblum – Druckvorlage</title>'
    o+='<rect width="1400" height="1560" fill="#FFFFFF"/>'
    X,Y=360,110
    # Klemmlasche (25 mm) links
    o+='<path d="M%d %d H%d V%d H%d a30 30 0 0 1 -30 -30 V%d a30 30 0 0 1 30 -30 Z" fill="%s"/>'%(X-250,Y+150,X,Y+1150,X-250,Y+180,LEINEN)
    o+='<g transform="translate(%d,%d)">%s</g>'%(X,Y,stopper_face(900,1300,'-rs'))
    o+='<path d="M%d %d V%d" stroke="%s" stroke-width="4" stroke-dasharray="18 12" fill="none"/>'%(X,Y-40,Y+1340,BRAUN)
    # Schnittmarken
    for (x,y,dx,dy) in ((X-250,Y,-1,0),(X+900,Y,1,0),(X+900,Y+1300,1,0),(X-250,Y+1300,-1,0)):
        o+='<path d="M%d %d h%d" stroke="%s" stroke-width="3"/>'%(x+dx*20,y,dx*50,BRAUN)
    for (x,y,dy) in ((X+900,Y,-1),(X+900,Y+1300,1)):
        o+='<path d="M%d %d v%d" stroke="%s" stroke-width="3"/>'%(x,y+dy*20,dy*50,BRAUN)
    o+='<g transform="translate(%d,%d) rotate(-90)">%s</g>'%(X-110,Y+650,T('SourceSans3',600,40,'KLEMMLASCHE · in die Preisschiene stecken',0,0,WEICH,ls=3))
    o+=T('SourceSans3',600,34,'Falz 90°',X+18,Y-52,WEICH,a='s')
    # Bemassung
    o+='<path d="M%d %d H%d M%d %d v24 M%d %d v24" stroke="%s" stroke-width="3" fill="none"/>'%(X,Y+1385,X+900,X,Y+1373,X+900,Y+1373,WEICH)
    o+=T('SourceSans3',600,36,'90 mm',X+450,Y+1432,WEICH)
    o+='<path d="M%d %d V%d M%d %d h24 M%d %d h24" stroke="%s" stroke-width="3" fill="none"/>'%(X+975,Y,Y+1300,X+963,Y,X+963,Y+1300,WEICH)
    o+='<g transform="translate(%d,%d) rotate(90)">%s</g>'%(X+1000,Y+650,T('SourceSans3',600,36,'130 mm',0,0,WEICH))
    o+='<g transform="translate(%d,%d)">%s</g>'%(X-250,Y+1432,T('SourceSans3',600,36,'25 mm',125,0,WEICH))
    o+='<path d="M%d %d H%d M%d %d v24 M%d %d v24" stroke="%s" stroke-width="3" fill="none"/>'%(X-250,Y+1385,X-6,X-250,Y+1373,X-6,Y+1373,WEICH)
    return o+'</svg>'

# ---------- regal.svg ----------
def regal():
    o='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" role="img" aria-label="Regalansicht: So steht Backhof Kornblum im Geschäft">'
    o+='<title>Backhof Kornblum – So steht es im Geschäft</title>'
    o+='<rect width="1600" height="1000" fill="%s"/><rect y="905" width="1600" height="95" fill="%s"/><rect y="905" width="1600" height="6" fill="#D9CBB0"/>'%(CREME,LEINEN)
    L,R=350,1250; IW=R-L
    WOOD='#C99A62'; WOODD='#A9793F'; BACK='#EBDCC0'
    # Schatten am Boden
    o+='<ellipse cx="800" cy="950" rx="520" ry="16" fill="#D9CBB0"/>'
    # Rueckwand
    o+='<rect x="%d" y="225" width="%d" height="700" fill="%s"/>'%(L,IW,BACK)
    for xx in range(L+90,R,90): o+='<rect x="%d" y="225" width="2" height="700" fill="#DFCDAC"/>'%xx
    # Topper
    o+='<path d="M560 228 V110 Q560 30 640 30 H960 Q1040 30 1040 110 V228 Z" fill="%s"/>'%BRAUN
    o+='<path d="M572 228 V112 Q572 42 642 42 H958 Q1028 42 1028 112 V228" fill="none" stroke="%s" stroke-width="2.5"/>'%GOLD
    lg,lh=embed(BK+'logo-negativ.svg',800-100,50,200,'-tp'); o+=lg
    # Boeden
    boards=[430,655,880]; tops=[225,474,699]
    rows=[]
    for by in boards:
        o+='<rect x="%d" y="%d" width="%d" height="14" fill="%s"/>'%(L,by,IW,WOODD)
        o+='<rect x="%d" y="%d" width="%d" height="44" fill="#FFFFFF"/><rect x="%d" y="%d" width="%d" height="4" fill="#D9CBB0"/>'%(L,by+14,IW,L,by+54,IW)
    def tag(cx,by,name,price,w=190,hl=False):
        s='<rect x="%.1f" y="%d" width="%d" height="36" rx="3" fill="%s"/>'%(cx-w/2,by+18,w,GOLD if hl else CREME)
        s+=T('SourceSans3',600,15.5,name,cx-w/2+10,by+41.5,BRAUN,a='s')
        s+=T('Fraunces',700,23,price,cx+w/2-10,by+44.5,BRAUN,a='e')
        return s
    # Reihe 1 (Augenhoehe): Nuss x3, Allerheiligen x4
    n=0; x=L+18; by=boards[0]
    for i in range(3): o+=sackerl(x,by,112,168,'#5B3A22','-n%d'%i,nuss=True); x+=120
    nx=(L+18+x-8)/2; x+=22; ax=x
    for i in range(4): o+=sackerl(x,by,112,168,GOLD,'-a%d'%i); x+=120
    o+=tag(nx,by,'Nuss-Striezel 500 g','€ 7,40',232)
    o+=tag((ax+x-8)/2,by,'Allerheiligenstriezel 500 g','€ 5,90',290,hl=True)
    # Reihe 2 (Griffhoehe): Mini x3, Wecken 3x2
    by=boards[1]; x=L+18
    for i in range(3): o+=tasse(x,by,146,104,'-m%d'%i); x+=154
    mx=(L+18+x-8)/2; x+=22; wx=x
    for i in range(3):
        for j in range(3): o+=wecken(x,by-j*52,118,50,'-w%d%d'%(i,j))
        x+=126
    o+=tag(mx,by,'Mini-Striezel 4 Stück','€ 4,90',240)
    o+=tag((wx+x-8)/2,by,'Allerseelenwecken 250 g','€ 3,20',270)
    # Reihe 3 (Bueckzone): Kuerbiskernbrot x5
    by=boards[2]; x=L+34
    for i in range(5): o+=brot(x,by,154,150,'-b%d'%i); x+=168
    o+=tag(800,by,'Bio-Kürbiskernbrot 750 g','€ 5,60',280)
    # Seitenwangen + Fuesse
    for xx in (L-30,R):
        o+='<rect x="%d" y="205" width="30" height="745" fill="%s"/><rect x="%d" y="205" width="6" height="745" fill="%s"/>'%(xx,WOOD,xx+24 if xx<800 else xx,WOODD)
    o+='<rect x="%d" y="205" width="%d" height="22" fill="%s"/>'%(L-30,IW+60,WOOD)
    o+='<rect x="%d" y="938" width="%d" height="12" fill="%s"/>'%(L,IW,WOODD)
    # Regalstopper rechts an Reihe 1
    sx,sy=R+34,boards[0]-150
    o+='<rect x="%d" y="%d" width="%d" height="22" fill="#FFFFFF" stroke="#D9CBB0" stroke-width="2"/>'%(R-26,boards[0]+24,62,)
    o+='<g transform="translate(%d,%d)">%s</g>'%(sx,sy,stopper_face(126,182,'-st',big=False))
    # Bodenaufsteller rechts
    ax0=1335
    o+='<ellipse cx="%d" cy="952" rx="125" ry="10" fill="#D9CBB0"/>'%(ax0+110)
    o+='<path d="M%d 560 L%d 950 M%d 560 L%d 950" stroke="%s" stroke-width="12" stroke-linecap="round"/>'%(ax0+18,ax0+2,ax0+202,ax0+218,WOODD)
    o+='<rect x="%d" y="540" width="220" height="360" rx="6" fill="%s"/><rect x="%d" y="550" width="200" height="340" rx="3" fill="%s"/>'%(ax0,WOOD,ax0+10,BRAUN)
    cx=ax0+110
    o+=T('Fraunces-Italic',500,21,'Kosten Sie uns bei',cx,594,CREME)
    lg,lh=embed(EV+'logo-negativ.svg',cx-92,608,184,'-ev'); o+=lg
    o+='<rect x="%d" y="700" width="150" height="2" fill="%s"/>'%(cx-75,GOLD)
    o+=T('Fraunces',700,27,'Sa 23.10.2027',cx,742,'#E6B455')
    o+=T('SourceSans3',600,18,'10–17 Uhr',cx,772,CREME)
    o+=T('SourceSans3',600,18,'Seifenfabrik Graz',cx,798,CREME)
    o+='<rect x="%d" y="820" width="120" height="44" rx="22" fill="%s"/>'%(cx-60,GOLD)
    o+=T('Fraunces',700,25,'Stand 1',cx,851,BRAUN)
    # Zonen-Beschriftung links
    o+=T('Fraunces',600,34,'So steht es',40,70,BRAUN,a='s')+T('Fraunces',600,34,'im Geschäft',40,112,BRAUN,a='s')
    o+='<rect x="40" y="132" width="70" height="5" fill="%s"/>'%GOLD
    for (lab,sub,y0,y1) in (('Augenhöhe','Leitprodukt',240,430),('Griffhöhe','zum Mitnehmen',488,655),('Bückzone','schwer & groß',713,880)):
        ym=(y0+y1)/2
        o+='<path d="M292 %d h-14 V%d h14" fill="none" stroke="%s" stroke-width="3"/>'%(y0,y1,GOLD)
        o+=T('Caveat',700,46,lab,262,ym+4,BRAUN,a='e')
        o+=T('SourceSans3',400,19,sub,262,ym+32,WEICH,a='e')
    return o+'</svg>'

open(OUT+'regal.svg','w',encoding='utf-8').write(regal())
open(OUT+'regalstopper.svg','w',encoding='utf-8').write(regalstopper())
# Striezel fuer Plakat
open('/tmp/bkplakat-x7/striezel.svgfrag','w').write(braid(7,1,fill='#D9A04C',stroke='#7A4619',hi='#EBBE72',sw=5,sugar=9,seed=7))
json.dump(cache,open(CACHE,'w'))
