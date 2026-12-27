import sys; sys.path[:0]=['/home/claude/spiel','/home/claude/stopp','/home/claude/druck']
from spiel import *; import core as K, lib2, json
from bisect import bisect_right
D_='/home/claude/druck/d/'; NZ=26; BX,BYY,BX1,BY1=150,480,930,1440
OBEN=dict(leuchtturm=6.25,saturn=5.4,rakete=6.4,burg=6.2,torii=6.05,huette=5.6,pilzhaus=5.75,mond=6.35)
NAME=dict(leuchtturm="LIGHTHOUSE",saturn="SATURN",rakete="ROCKET",burg="CASTLE",torii="SHRINE GARDEN",huette="CABIN",pilzhaus="MUSHROOM HOUSE",mond="MOON WALK")
OR=(255,132,48); GE=(255,212,60)
_C=np.array([0,-18.5,8.6]); _f=np.array([0,0,2.75])-_C; _f/=np.linalg.norm(_f); _r=np.cross(_f,[0,0,1]); _r/=np.linalg.norm(_r); _u=np.cross(_r,_f)
def P(x,y,z): d=np.array([x,y,z])-_C; Z=d@_f; return 540+2350*(d@_r)/Z,960-2350*(d@_u)/Z
BG=cv2.imread(D_+'bg.png')
def feder(h,w,r=46): a=np.minimum(np.arange(w),np.arange(w)[::-1]); b=np.minimum(np.arange(h),np.arange(h)[::-1]); m=np.clip(np.minimum(a[None],b[:,None])/r,0,1); return (m*m*(3-2*m))[...,None].astype(np.float32)
class Modell:
    def __init__(s,n):
        s.n=n; a0,a1=(150,930) if n in('saturn','torii') else (230,860); F=feder(BY1-BYY,a1-a0); B=BG[BYY:BY1,BX:BX1]; s.L=[B.copy()]
        for i in range(1,NZ+1): q=B.astype(np.float32); r=q[:,a0-BX:a1-BX]; r[:]=cv2.imread(f'{D_}{n}_{i:02d}.png').astype(np.float32)*F+r*(1-F); s.L.append(q.astype(np.uint8))
        s.g=cv2.imread(f'{D_}{n}_g.png'); s.h=OBEN[n]
        d=cv2.absdiff(s.L[-1],s.L[0]).max(2); m=((d>40)&(s.L[-1].min(2)>95)).astype(np.uint8)*255; m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); s.k=[q+np.array([BX,BYY]) for q in kontur(m,30)]
        b=cv2.GaussianBlur(cv2.resize(s.g,(270,480),interpolation=cv2.INTER_AREA),(0,0),9); s.gl=cv2.add(s.g,cv2.convertScaleAbs(cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR),alpha=.75))
        # Gluehkante: orange in Schicht i
    def druck(s,im,v):
        """v=0..NZ gedruckte Schichten; Wischkante folgt der Duese. -> Duesenposition (x,z)"""
        v=max(0,min(NZ,v)); i=min(int(v),NZ-1); f=v-i; q=(1-math.cos(math.pi*f))/2; x=lerp(-2.5,2.5,q if i%2==0 else 1-q); X=int(round(P(x,-.3,s.h*(i+1)/NZ)[0]))-BX; X=max(0,min(BX1-BX,X)); im[...,:3]=BG; R=im[BYY:BY1,BX:BX1,:3]; a,b=s.L[i],s.L[i+1]
        if v>=NZ: R[:]=s.L[NZ]
        elif i%2==0: R[:,:X]=b[:,:X]; R[:,X:]=a[:,X:]
        else: R[:,X:]=b[:,X:]; R[:,:X]=a[:,:X]
        return x,s.h*(i+1)/NZ
def poly(c,P_,k,a=1): c.new_path(); [c.line_to(*p) for p in P_]; c.close_path(); col(c,k,a); c.fill()
def duese(c,x,z,an=1,t=0):
    px,py=P(x,-.3,z); py-=3; yb=P(0,3.1,z+1.5)[1]
    # Balken + Kopf
    y=py-150; c.set_source(grad(0,y-34,0,y+34,(0,(92,100,132)),(.5,(60,66,92)),(1,(36,40,60)))); c.rectangle(88,y-30,904,60); c.fill(); col(c,OR); c.rectangle(88,y+16,904,6); c.fill(); [ (rr(c,q-34,y-46,68,92,14),col(c,(44,48,68)),c.fill()) for q in (96,984)]
    rr(c,px-84,y-74,168,132,26); c.set_source(grad(0,y-74,0,y+58,(0,(255,158,82)),(1,(224,92,24)))); c.fill(); c.new_path(); c.arc(px,y-8,42,0,TAU); col(c,(36,40,60)); c.fill()
    for j in range(5): a=t*26+j*TAU/5; c.save(); c.translate(px,y-8); c.rotate(a); c.new_path(); c.move_to(0,0); c.curve_to(10,-14,16,-30,2,-36); c.curve_to(-8,-28,-8,-12,0,0); col(c,(150,160,190)); c.fill(); c.restore()
    rr(c,px-40,y+56,80,40,8); col(c,(176,184,206)); c.fill(); poly(c,[(px-30,y+96),(px+30,y+96),(px+8,py),(px-8,py)],(226,170,72)); poly(c,[(px-30,y+96),(px-12,y+96),(px-3,py),(px-8,py)],(255,214,130))
    if an:
        for r,a in ((34,.16),(20,.3),(9,.9)): c.new_path(); c.arc(px,py+3,r,0,TAU); col(c,(255,170,80) if r>9 else (255,240,200),a); c.fill()
def logo(c): font(c,"Black",32); a=adv(c,"SCHICHTWERK"); b=adv(c,"DSGN"); x=540-(a+b+8)/2; otext(c,"SCHICHTWERK",x+a/2,150,32,WI,8); otext(c,"DSGN",x+a+8+b/2,150,32,OR,8)
def schatten(c): c.set_source(grad(0,190,0,560,(0,(0,0,0,.0)),(.3,(0,0,0,.35)),(1,(0,0,0,0)))); c.rectangle(0,190,W,370); c.fill()
def stempel(c,s,q,y,k=GR,sz=112): 
    if q>.01: c.save(); c.translate(540,y); c.rotate(-.03); c.scale(q,q); font(c,"Black",sz); w=min(930,adv(c,s)+110); rr(c,-w/2,-sz*.77,w,sz*1.47,sz*.46); col(c,k); c.fill_preserve(); col(c,BK); c.set_line_width(13); c.stroke(); text(c,s,0,sz*.34,sz,"Black",(6,40,24) if k==GR else (50,24,4),maxw=w-80); c.restore()
def leds(im,g,q):
    """q 0..1: Licht geht an"""
    if q>=1: im[...,:3]=g
    else: im[...,:3]=cv2.addWeighted(im[...,:3],1-q,g,q,0)
def blende(c,left,k=(WI,OR,BK)):
    if 0<left<.22:
        q=1-left/.22
        for i,kk in enumerate(k): c.new_path(); c.arc(540,940,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
def hintergrund(g): return (cv2.resize(cv2.GaussianBlur(cv2.resize(g,(135,240),interpolation=cv2.INTER_AREA),(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC)*.42).astype(np.uint8)
def musik(S,ding,tm,T,bpm=112,v=.05):
    b=60/bpm; ch=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)]
    for i in range(int(T/(4*b))+1):
        x=tm(4*b); C_=ch[i%4]; [S.put("m",(np.sin(2*np.pi*S.hz(m)*x)+.3*np.sin(4*np.pi*S.hz(m)*x))*np.minimum(1,x/.3)*np.minimum(1,(4*b-x)/.4),i*4*b,v) for m in C_]; [S.put("m",ding(S.hz(C_[(q*2)%3]+24),.3,10),(i*4+q*.5)*b,v) for q in range(8)]; [S.put("m",np.sin(2*np.pi*S.hz(C_[0]-24)*tm(.3))*np.exp(-tm(.3)*8),(i*4+q)*b,.16) for q in range(4)]
def motor(S,tm,T0,T1,n):
    """Druckergeraeusch: Schrittmotor singt je Schicht"""
    d=(T1-T0)/n; rs=np.random.default_rng(4)
    for i in range(n):
        x=tm(d*.96); f=(196,220,262,294,330,392)[(i*2+(i//6))%6]*(1+(i/n)*.5); S.put("f",(np.sign(np.sin(2*np.pi*f*x))*.22+np.sin(2*np.pi*f*x)*.5)*np.minimum(1,x/.01)*np.minimum(1,(d*.96-x)/.02),T0+i*d,.045); S.put("f",S.flt(S.ns(.03),2500,9000)*np.exp(-tm(.03)*140),T0+i*d,.16)
# =================== Format A: Was wird gedruckt?
def raten(name):
    m=Modell(name); T0,T1=.35,15.35; TL=T1+.55; TZ=TL+.35; TEND=TZ+2.35; TOTAL=TEND+3.9; N=round(TOTAL*FPS); LAY=240; eb=hintergrund(m.g)
    ZW=("Can you guess it before layer 120?","See it already?","Changed your mind?","Last chance… sure?")
    def v_(t): return lerp(1.3,NZ,cl((t-T0)/(T1-T0)))
    def frame(g):
        t=g/FPS; im=np.zeros((H,W,4),np.uint8); im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4)
        if t<TEND:
            v=v_(t); x,z=m.druck(im,v); q=0
            if t>TL: q=.55 if TL+.05<t<TL+.10 else 0 if t<TL+.2 else io((t-TL-.2)/.3)
            if q>0: leds(im,m.gl,q)
            sf.mark_dirty(); c=C.Context(sf); u=cl((t-T1)/.5); 
            if t<TL+.2: duese(c,lerp(x,2.6,io(u)),z+3.2*u*u,t<T1,t)
            schatten(c)
            if t<TZ: otext(c,"What am I",540,318,100,WI,20); otext(c,"PRINTING?",540,428,122,OR if False else GE,22)
            else:
                e=spring((t-TZ)*1.5); c.save(); c.translate(540,320); c.scale(max(.01,e),max(.01,e)); otext(c,"Did you get it?",0,0,100,WI,20); c.restore(); stempel(c,NAME[name],spring((t-TZ-.15)*1.4),440); parts(c,540,900,t-TZ-.1,80,1100,[OR,WI,GE,(255,110,150)],5,1100,1.5,up=450)
            if t<TL:
                f=v/NZ; k=min(3,int(f*4)); la=int(round(f*LAY)); otext(c,ZW[k],485,1530,46,(255,225,80),12,800); X,Y,w,h=90,1556,790,110; rr(c,X,Y,w,h,40); col(c,BK,.88); c.fill_preserve(); col(c,WI,.9); c.set_line_width(5); c.stroke(); text(c,"LAYER",X+36,Y+40,28,"ExtraBold",(205,205,222),anchor="l"); text(c,f"{la}",X+36,Y+94,58,"Black",GE,anchor="l"); text(c,f"/ {LAY}",X+w-36,Y+82,46,"Black",WI,anchor="r"); rr(c,X+190,Y+46,390,20,10); col(c,WI,.18); c.fill(); rr(c,X+190,Y+46,max(20,390*f),20,10); col(c,OR); c.fill()
        else:
            tt=t-TEND; im[...,:3]=eb; sf.mark_dirty(); c=C.Context(sf); endcard(c,tt,"WHICH LAYER","DID YOU KNOW?",(("1–80","Eagle eye"),("81–150","Really strong"),("151–220","Not bad"),("221+","Clean your glasses!")),"Comment your layer number!")
            if tt<.10: col(c,BK,1-tt/.10); c.paint()
        logo(c); blende(c,TEND-t); sf.flush(); return im[...,:3].copy()
    def sound(fn):
        import slib as S; from slib import put,ding,boom,whoosh,pop,rise,tm
        S.start(TOTAL); musik(S,ding,tm,TL); motor(S,tm,T0,T1,NZ); put("f",rise(2.2),T1-2.2,.2); put("f",ding(1319,.5,8),T1,.25); put("f",whoosh(.5),T1+.05,.35); put("f",pop(700),TL+.05,.3); put("f",boom(1.),TL+.25,.7); [put("f",ding(q,1.5,3.2),TL+.3+j*.06,.24) for j,q in enumerate((523,659,784,1047,1319))]; put("f",pop(500),TZ+.17,.4); put("f",whoosh(.34),TEND-.26,.5); put("f",boom(.6),TEND,.3); [put("f",pop(330*2**(j*3/12)),TEND+.4+j*.18,.42) for j in range(4)]; put("f",ding(1047,.9,5),TEND+1.22,.26); put("f",ding(1568,.9,5),TEND+1.3,.2); S.save(fn+".wav",[TL+.25])
    return frame,sound,N
# =================== Format B: Stopp den Druck bei 100 %
RUN=(4.6,3.9,3.2,2.4); POST=1.25; LB=("EASY","MEDIUM","HARD","TURBO"); TEA=("The light only turns on for PERFECT!","Too easy? It gets faster…","Can you still light up the next one?","Last round: TURBO speed!")
def stopp(namen):
    Ms=[Modell(n) for n in namen]; D=[r+.35+POST for r in RUN]; ST=[0]; [ST.append(ST[-1]+d) for d in D]; TE_=ST[-1]; TOTAL=TE_+3.9; N=round(TOTAL*FPS); eb=hintergrund(Ms[0].g)
    TP=[round((ST[k]+.35+RUN[k])*FPS)/FPS for k in range(4)]
    def frame(g):
        t=g/FPS; im=np.zeros((H,W,4),np.uint8); im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4)
        if t<TE_:
            k=min(3,bisect_right(ST,t+1e-6)-1); m=Ms[k]; T=TP[k]; o=t-T; f=max(0,1+o/RUN[k]); ok=abs(g-round(T*FPS))<=1; x,z=m.druck(im,NZ*min(1,f))
            if ok: im[...,:3]=m.gl
            sf.mark_dirty(); c=C.Context(sf); over=max(0,f-1)
            if o>0 and not ok: # Fehldruck: Faeden
                px,py=P(0,0,m.h); r=random.Random(k); c.set_line_width(7); c.set_line_cap(1)
                for j in range(int(min(1,o/.7)*9)+1): a=r.uniform(-1,1); c.new_path(); c.move_to(px+a*20,py-6); c.curve_to(px+a*150,py-90-r.random()*60,px+a*190+r.uniform(-60,60),py+20,px+a*170,py+90+r.random()*110); col(c,(236,234,228)); c.stroke()
            if not ok:
                duese(c,x if f<1 else .9*math.sin(o*16),z+min(1.0,over*2.2),1,t)
                a=.95
                for q in m.k:
                    for u,w_ in q: c.new_path(); c.arc(u,w_,5.2,0,TAU); col(c,OR if o<=0 else (255,90,110),a); c.fill()
            schatten(c)
            if o<=.25 and not ok: otext(c,"STOP the print",540,318,96,WI,20); otext(c,"at exactly 100 %",540,424,96,GE,20)
            pc=100*f; X,Y,w,h=90,1556,790,110; otext(c,TEA[k],485,1530,44,(255,225,80),12,800); rr(c,X,Y,w,h,40); col(c,GR if ok else BK,1 if ok else .88); c.fill_preserve(); col(c,WI,.95); c.set_line_width(5); c.stroke(); tc=(6,40,24) if ok else WI; text(c,f"ROUND {k+1}/4",X+36,Y+40,28,"ExtraBold",tc,anchor="l"); text(c,LB[k],X+36,Y+92,52,"Black",tc if ok else LC[k],anchor="l"); text(c,"100,0 %" if ok else f"{pc:.1f} %".replace(".",","),X+w-36,Y+82,72,"Black",tc if ok else (255,90,110) if o>0 else GE,anchor="r"); 
            if ok: stempel(c,"PERFECT!",1,365,GR,136)
            elif o>.25: stempel(c,"TOO LATE!",spring((o-.25)*1.8),365,(255,120,130),112)
            if k and t-ST[k]<.12: col(c,BK,1-(t-ST[k])/.12); c.paint()
            if k<3: blende(c,ST[k+1]-t)
            else: blende(c,TE_-t)
        else:
            tt=t-TE_; im[...,:3]=eb; sf.mark_dirty(); c=C.Context(sf); endcard(c,tt,"HOW MANY DID","YOU LIGHT UP?",(("4×","Reflex machine"),("3×","Really strong"),("1–2×","Not bad"),("0×","Try again!")),"Comment your score!")
            if tt<.10: col(c,BK,1-tt/.10); c.paint()
        logo(c); sf.flush(); return im[...,:3].copy()
    def sound(fn):
        import slib as S; from slib import put,ding,boom,whoosh,pop,rise,tm
        S.start(TOTAL); musik(S,ding,tm,TE_,124)
        for k in range(4): a=ST[k]+.35; motor(S,tm,a,TP[k],int(RUN[k]*7)); put("f",rise(min(1.4,RUN[k]*.5)),TP[k]-min(1.4,RUN[k]*.5),.2); put("f",ding(1568,.9,5),TP[k]-.01,.45); put("f",ding(2093,.9,5),TP[k]+.02,.3); [put("f",np.sin(2*np.pi*(170-40*j)*tm(.18))*np.exp(-tm(.18)*9),TP[k]+.32+j*.17,.4) for j in range(2)]; put("f",whoosh(.34),ST[k+1]-.26,.5)
        put("f",boom(.6),TE_,.3); [put("f",pop(330*2**(j*3/12)),TE_+.4+j*.18,.42) for j in range(4)]; put("f",ding(1047,.9,5),TE_+1.22,.26); S.save(fn+".wav",TP)
    return frame,sound,N
