import sys; sys.path[:0]=['/home/claude/satis','/home/claude/spiel','/home/claude/stopp','/home/claude/mini']
from satis import *; import json
M='/home/claude/mini/m/'; IN=json.load(open(M+'info.json')); FI=json.load(open(M+'fig.json')); BG=[cv2.imread(f'{M}bg{i}.png')[...,:3] for i in (3,2,1,0)]; SX,SY=IN['spitze']; PX,PY=IN['port']; U=IN['pu']
def lad(f): a=cv2.imread(f,-1); return a
SP={n:[lad(f'{M}{n}_{i}.png') for i in range(10)] for n in FI}; FL=[cv2.resize(lad(f'{M}fl{s}.png'),(250,250),interpolation=cv2.INTER_AREA) for s in (1,2)]; NS=40; ST_=[cv2.resize(lad(f'{M}st{i}.png'),(W,H),interpolation=cv2.INTER_CUBIC) for i in range(NS)]
def auf(O,sp,x,y,al=1.):
    """RGBA-Sprite (vormultipliziert unbekannt -> normal) bei x,y (oben links)"""
    x,y=int(round(x)),int(round(y)); h,w=sp.shape[:2]; X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    s=sp[Y0-y:Y1-y,X0-x:X1-x]; a=cv2.merge([s[...,3]]*3); 
    if al<1: a=cv2.convertScaleAbs(a,alpha=al)
    R=O[Y0:Y1,X0:X1]; R[:]=cv2.add(cv2.multiply(s[...,:3],a,scale=1/255),cv2.multiply(R,255-a,scale=1/255))
def schatten_(O,x,y,rx,ry,a):
    x0,y0,x1,y1=[int(v) for v in (max(0,x-rx*1.6),max(0,y-ry*2),min(W,x+rx*1.6),min(H,y+ry*2))]
    if x1<=x0 or y1<=y0: return
    yy,xx=np.mgrid[y0:y1,x0:x1]; d=np.clip(1-((xx-x)/rx)**2-((yy-y)/ry)**2,0,1)**.8*a; O[y0:y1,x0:x1]=(O[y0:y1,x0:x1]*(1-d[...,None])).astype(np.uint8)
T0=1.7; CY=2.55; TS=T0+3*CY+.35; TP=TS+1.15; TEND=TP+3.0; PILE=(805,1385)
# Akku bis zum Einstecken rot lassen
by0,by1,bx0,bx1=int(PY-U*3.9),int(PY-U*1.7),int(540-U*1.25),int(540+U*1.25)
ROT=BG[3].copy(); dif=cv2.absdiff(BG[2],BG[3]).max(2); msk=np.zeros((H,W),np.uint8); msk[660:900,400:690]=(dif[660:900,400:690]>10)*255; msk=cv2.dilate(msk,np.ones((7,7),np.uint8)); ROT[msk>0]=BG[2][msk>0]; BG.append(BG[3]); BG[3]=ROT
def last(t):
    """Kranhaken: -> x,y,Ballen sichtbar?,Nr"""
    if t<T0: q=0; k=0; return SX+18*math.sin(t*2.2),SY+190+10*math.sin(t*1.7),False,0
    k=int((t-T0)/CY)
    if k>2: u=cl((t-T0-3*CY)/.8); return SX+10*math.sin(t*2)*(1-u),lerp(SY+360,SY+150,io(u)),False,3
    q=t-T0-k*CY; gx=PX+(-85,70,0)[k]; gy=PY-95; up=SY+330
    if q<.6: u=io(q/.6); return lerp(SX,gx,u),lerp(SY+190 if k==0 else SY+360,gy,u),False,k
    if q<.8: return gx+4*math.sin(q*60),gy,True,k
    if q<1.5: u=io((q-.8)/.7); return lerp(gx,SX+30*math.sin(q*3),u),lerp(gy,up,u),True,k
    if q<2.0: u=io((q-1.5)/.5); return lerp(SX,SX+235,u),lerp(up,up-25,u),True,k
    u=io((q-2.)/.55); return lerp(SX+235,SX,u),lerp(up-25,SY+360,u),False,k
def pos(n,t,f=11): return int(t*f*(1 if n!='w3' else .8)+hash_(n))%10
def hash_(n): return sum(map(ord,n))%10
def szene(t):
    k=0 if t<T0 else min(3,sum(t>=T0+j*CY+.72 for j in range(3))); O=BG[k].copy()
    for j in range(3):
        q=t-(T0+j*CY+.72)
        if 0<=q<.25: O=cv2.addWeighted(BG[j],1-q/.25,BG[j+1],q/.25,0)
    if t>=TP: O=BG[4].copy()
    def fig(n,dx=0,dy=0,al=1,i=None): x0,y0,x1,y1,px,py=FI[n]; schatten_(O,px+dx+12,py+dy+2,78,24,.42*al); auf(O,SP[n][pos(n,t) if i is None else i],x0+dx,y0+dy,al)
    weg=io((t-TS+.1)/.7)
    if t<TP: fig('w3',al=1-weg) if weg<1 else None
    if t>TP-.35:
        for n,d in (('j2',0),('j4',.12),('j1',.05),('j3',.18)):
            e=cl((t-TP+.35-d)/.35)
            if e>0: fig(n,0,-120*(1-e)**2 if 0 else 60*(1-io(e)),io(e))
    # Haufen
    for j in range(3):
        tr=T0+j*CY+2.0; q=t-tr
        if q>=0:
            x1,y1=PILE[0]+(-60,70,5)[j],PILE[1]+(10,16,-70)[j]; u=min(1,q/.42); x=lerp(SX+235,x1,u); y=lerp(last(tr-.01)[1]+95,y1,u*u); b=1+.18*math.exp(-max(0,q-.42)*12)*math.sin(max(0,q-.42)*30)*(q>.42); s=FL[j%2]; w_=int(210*(2-b)); h_=int(210*b); 
            if u>=1: schatten_(O,x+10,y+70,110,30,.4)
            auf(O,cv2.resize(s,(w_,h_)),x-w_/2,y-h_/2+(210-h_)/2)
    if weg<1: fig('w1',-260*weg,90*weg); fig('w2',330*weg,90*weg); fig('w4',-330*weg,60*weg)
    hx,hy,bal,kk=last(t)
    im=np.empty((H,W,4),np.uint8); im[...,:3]=O; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf)
    if t<TP+9:
        for d in (-9,9): c.new_path(); c.move_to(SX+d*.7,SY+8); c.line_to(hx+d,hy-34); col(c,(34,34,42)); c.set_line_width(4.5); c.stroke()
        rr(c,hx-26,hy-46,52,54,12); col(c,(255,176,30)); c.fill_preserve(); col(c,(70,60,40)); c.set_line_width(4); c.stroke(); c.save(); rr(c,hx-26,hy-46,52,54,12); c.clip(); [ (c.move_to(hx-40+o,hy+12),c.line_to(hx-10+o,hy-50),col(c,(40,40,48)),c.set_line_width(9),c.stroke()) for o in (0,26,52)]; c.restore(); c.new_path(); c.arc(hx,hy+28,17,-math.pi/2,math.pi*.75); col(c,(60,64,78)); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    sf.flush(); O=im[...,:3].copy()
    if bal: auf(O,cv2.resize(FL[kk%2],(210,210)),hx-105,hy-2)
    im=np.empty((H,W,4),np.uint8); im[...,:3]=O; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf)
    def staub(x,y,tt,sd,n=26,R=170):
        q=t-tt
        if 0<=q<1.1:
            r=random.Random(sd)
            for m in range(n): a=r.uniform(0,TAU); v=R*(1-math.exp(-q*4))*r.uniform(.3,1); kreis(c,x+math.cos(a)*v,y+math.sin(a)*v*.6-40*q,r.uniform(12,34)*(.6+q),(206,202,208),.34*(1-q/1.1))
    for j in range(3): staub(PX+(-85,70,0)[j],PY,T0+j*CY+.62,j); staub(PILE[0]+(-60,70,5)[j],PILE[1]+60,T0+j*CY+2.42,j+9,18,130)
    if t<TS: # Schaufel-Broesel
        for n,(x,y) in (('w1',(PX-130,PY+30)),('w2',(PX+150,PY+40))):
            for b in range(int(t*9)-9,int(t*9)+1):
                r=random.Random(b*7+hash_(n)); q=t-b/9
                if 0<=q<.7: kreis(c,x+r.uniform(-30,30)+r.uniform(-260,260)*q,y-r.uniform(100,330)*q+900*q*q,r.uniform(4,10),(150,150,164),1-q/.7)
    sf.flush(); O=im[...,:3].copy()
    if t>TS:
        u=cl((t-TS)/(TP-TS)); i=int(round((NS-1)*(u**1.7))); auf(O,ST_[i],0,0)
        if t>TP:
            q=t-TP; g=math.exp(-q*3)
            if g>.02: O=cv2.add(O,np.full_like(O,0)+np.array([int(40*g),int(90*g),int(30*g)],np.uint8))
    return O
def zoom(O,z,x,y):
    if z<=1.001: return O
    A=np.float32([[z,0,x*(1-z)],[0,z,y*(1-z)]]); return cv2.warpAffine(O,A,(W,H),flags=cv2.INTER_LINEAR)
def z(t):
    zo=1+.30*(1-io(t/1.5)); ru=7*math.exp(-(t-TP)*9) if t>=TP else 0; zo=max(zo,1.0+.05*math.exp(-abs(t-TP)*3)) if t>TP-.3 else zo; O=zoom(szene(t),zo,PX,PY)
    if ru>.3: O=np.roll(O,int(ru*math.sin(t*90)),1)
    def f(c):
        c.set_source(grad(0,150,0,560,(0,(0,0,0,.0)),(.3,(0,0,0,.38)),(1,(0,0,0,0)))); c.rectangle(0,150,W,410); c.fill()
        if t<TP:
            otext(c,T2("Handy lädt nicht mehr?","Phone won't charge?"),540,290,78,WI,18,980); otext(c,T2("RUF DIE MINI-CREW!","CALL THE MINI CREW!"),540,392,88,GE,20,980)
            p=100 if t<T0 else max(0,100-sum(34*cl((t-T0-j*CY-.72)/.5) for j in range(3))); X,Y,w=90,1560,900; rr(c,X,Y,w,104,36); col(c,BK,.82); c.fill_preserve(); col(c,WI,.9); c.set_line_width(5); c.stroke(); text(c,T2("STAUB","DUST"),X+40,Y+67,44,"Black",WI,anchor="l"); rr(c,X+235,Y+34,440,36,18); col(c,WI,.2); c.fill(); rr(c,X+235,Y+34,max(36,440*p/100),36,18); col(c,MI if p<5 else GE if p<60 else PK); c.fill(); text(c,f"{int(p)} %",X+w-36,Y+68,48,"Black",MI if p<5 else WI,anchor="r")
        else:
            q=spring((t-TP)*1.6); c.save(); c.translate(540,345); c.scale(max(.05,q),max(.05,q)); otext(c,T2("LÄDT WIEDER!","CHARGING AGAIN!"),0,0,122 if not EN else 104,MI,24,980); c.restore(); parts(c,540,760,t-TP,90,1200,[MI,WI,GE,OR],6,1100,1.8,up=420)
    return kopf(O,f)
def ton(S):
    from slib import put,tm,ns,flt,hz,pop,ding,boom,whoosh,rise
    def piz(m,l=.35): x=tm(l); f=hz(m); return (np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*8)+.2*np.sin(6*np.pi*f*x)*np.exp(-x*14))*np.exp(-x*9)*np.minimum(1,x/.002)
    b=.25; Mel=[60,64,67,64,72,67,64,67,62,65,69,65,74,69,65,69,59,62,67,62,71,67,62,67,60,64,67,72,76,72,67,64]
    for i in range(int(TEND/b)):
        m=Mel[i%32]; put("m",piz(m+12),i*b,.16 if i%2==0 else .10); 
        if i%4==0: put("m",piz((48,50,43,48)[(i//8)%4],.6),i*b,.30)
        if i%4==2: put("m",flt(ns(.05),4000,12000)*np.exp(-tm(.05)*70),i*b,.10)
    for i in range(int(TS*2.2)): x=tm(.22); put("f",flt(ns(.22),900,4200)*np.sin(np.pi*x/.22)**2,i/2.2+.05,.13); put("f",flt(ns(.14),2500,9000)*np.sin(np.pi*tm(.14)/.14)**2,i/2.2+.27,.07)
    for j in range(3):
        a=T0+j*CY
        for s,d,f0 in ((a,.55,190),(a+.8,.7,150),(a+1.5,.45,220)): x=tm(d); put("f",(np.sign(np.sin(2*np.pi*(f0+60*x)*x))*.25+np.sin(2*np.pi*(f0+60*x)*x)*.4)*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.05),s,.07)
        put("f",pop(300),a+.62,.5); put("f",boom(.4),a+2.42,.35); put("f",ding((784,988,1175)[j],.5,7),a+.78,.16)
    put("f",whoosh(.9),TS+.15,.4); put("f",rise(1.),TP-1.,.15); put("f",flt(ns(.05),800,6000)*np.exp(-tm(.05)*70),TP,.9); put("f",boom(.6),TP,.5); [put("f",ding(q,1.3,3.4),TP+.06+i*.08,.28) for i,q in enumerate((659,784,1047,1319))]
    for i in range(14): x=tm(.22); r=random.Random(i); f=r.uniform(420,820); put("f",np.sin(2*np.pi*(f*x+f*.35*np.sin(np.pi*x/.22)*.05))*np.sin(np.pi*x/.22),TP+.25+r.uniform(0,1.5),.07)
frame,_s,N=bau(TEND,z,(T2("MINI-WERKSTATT","MINI WORKSHOP"),T2("WAS ALS NÄCHSTES?","WHAT'S NEXT?"),(("A",T2("Kopfhörer putzen","Clean the earbuds")),("B",T2("Staubiger Laptop","Dusty laptop")),("C",T2("Verkalkter Wasserkocher","Limescale kettle")),("D",T2("Deine Idee!","Your idea!"))),T2("Schreib's + folge für Teil 2!","Comment + follow for part 2!")),ton,[TP])
def sound(): _s('s_mini1')
