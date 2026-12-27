import sys; sys.path[:0]=['/home/claude/spiel','/home/claude/stopp','/home/claude/schnitt']
from spiel import *; import core as K
T=K.LG.T
# ---- Kamera (wie bilder.tisch)
_C=np.array([0,-9,10.]); _f=np.array([0,.1,0])-_C; _f/=np.linalg.norm(_f); _r=np.cross(_f,[0,0,1]); _r/=np.linalg.norm(_r); _u=np.cross(_r,_f); FO=2400
def P(x,y,z=0): d=np.array([x,y,z])-_C; Z=d@_f; return 540+FO*(d@_r)/Z,960-FO*(d@_u)/Z
BW,BH,BZ,BY=3.75,4.7,.5,.25; TW,TH=1000,1250; X0,X1,Y0,Y1=-BW/2,BW/2,BY-BH/2,BY+BH/2
NC,NR=24,30
def bis(n):
    """Halbierungsreihenfolge der n-1 Schnittlinien"""
    O=[]; Q=[(0,n)]
    while Q:
        Q.sort(key=lambda s:-(s[1]-s[0])); a,b=Q.pop(0)
        if b-a<2: continue
        m=(a+b)//2; O.append(m); Q+=[(a,m),(m,b)]
    return O
def folge():
    c,r=bis(NC),bis(NR); O=[]; k=0; L=[2,2,2,2,3,2,3,3,4,3,4,3,4,4,4,3,5,4]
    for i,n in enumerate(L):
        q=r if i%2==0 else c; O+=[("r" if i%2==0 else "c",q.pop(0)) for _ in range(min(n,len(q)))]
    while c or r: q,s=(r,"r") if len(r)>=len(c) else (c,"c"); O.append((s,q.pop(0)))
    return O
CUT=folge(); NK=len(CUT); DT=np.array([lerp(.60,.185,(i/(NK-1))**.6) for i in range(NK)]); TC=np.round((.55+np.concatenate([[0],np.cumsum(DT[:-1])]))*60)/60
TE_=float(TC[-1])+.30; ST_=.62; TR=TE_+ST_; TL=.55; TZ=TR+TL; TEND=TZ+2.05; TOTAL=TEND+3.9; N=round(TOTAL*FPS)
SKY=dict(aegypten=((250,170,110),(255,226,170)),japan=((255,150,130),(255,222,205)),niederlande=((90,175,250),(205,235,255)),italien=((80,165,250),(200,232,255)),frankreich=((240,130,140),(255,214,170)),fuchs=((150,220,235),(225,248,225)),pinguin=((90,170,245),(205,235,255)),burger=((255,120,100),(255,190,130)),auto=((120,110,220),(255,170,150)),schneemann=((40,60,140),(120,150,225)))
INFO=dict(aegypten=("L","ÄGYPTEN","EGYPT"),japan=("L","JAPAN","JAPAN"),niederlande=("L","NIEDERLANDE","NETHERLANDS"),italien=("L","ITALIEN","ITALY"),frankreich=("L","FRANKREICH","FRANCE"),fuchs=("T","FUCHS","FOX"),pinguin=("T","PINGUIN","PENGUIN"),burger=("D","BURGER","BURGER"),auto=("D","SPORTWAGEN","SPORTS CAR"),schneemann=("D","SCHNEEMANN","SNOWMAN"))
EN=K.LG.EN
TI={"L":(("Welches LAND","steckt im Block?"),("Which COUNTRY","is in the block?")),"T":(("Welches TIER","steckt im Block?"),("Which ANIMAL","is in the block?")),"D":(("Was steckt","IM BLOCK?"),("What's hiding","IN THE BLOCK?"))}
ZW=(("Schaffst du es vor Schnitt 30?","Can you get it before cut 30?"),("Siehst du schon etwas?","Can you see it yet?"),("Hast du schon eine Idee?","Any idea yet?"),("Bist du dir sicher?","Are you sure?"))
def poly(c,P_,k,a=1): c.new_path(); [c.line_to(*p) for p in P_]; c.close_path(); col(c,k,a); c.fill()
def messer(c,px,py,z,th,al=1):
    """th=0: Griff rechts; th=-90 Grad: Griff zum Betrachter"""
    co,si=math.cos(th),math.sin(th); q=-si; lx,ly=.62*q,.10*(1-q)+.02
    def W_(u,w,n=0): return P(px+co*u+lx*w-si*n*(1-q)*0+(n*1.0*q),py+si*u+ly*w+n*(1-q),z+w*(1-.18*q))
    S=[P(px+co*u+.35+z*.5,py+si*u-.12+z*.1,BZ+.01) for u in (-2.5,2.2)]; c.new_path(); c.move_to(*S[0]); c.line_to(*S[1]); c.set_line_cap(1); col(c,(0,0,0),.20*al*max(0,1-z*.35)); c.set_line_width(26+z*18); c.stroke()
    B=[(-2.55,0),(-2.48,.22),(-2.25,.45),(-1.8,.68),(-1.1,.82),(2.15,.86),(2.15,0)]; A_=[W_(*p) for p in B]; a,b=W_(0,0),W_(0,.86); c.new_path(); [c.line_to(*p) for p in A_]; c.close_path(); c.set_source(grad(a[0],a[1],b[0],b[1],(0,(246,249,255)),(.22,(200,208,226)),(.24,(150,160,186)),(.6,(204,211,228)),(1,(120,130,158)))); c.fill()
    poly(c,[W_(-2.5,0),W_(-2.35,.13),W_(2.15,.17),W_(2.15,0)],(255,255,255),.85); poly(c,[W_(-1.1,.82),W_(2.15,.86),W_(2.15,.86,.05),W_(-1.1,.82,.05)],(236,240,250)); c.new_path(); c.move_to(*W_(-1.6,.55)); c.line_to(*W_(1.8,.62)); col(c,(255,255,255),.5); c.set_line_width(5); c.stroke()
    H_=[(2.1,.30),(2.1,.92),(4.35,.98),(4.6,.80),(4.6,.42),(4.3,.24)]; poly(c,[W_(u,w,.0) for u,w in H_],(255,128,58)); poly(c,[W_(2.1,.92),W_(4.35,.98),W_(4.35,.98,.24),W_(2.1,.92,.24)],(255,176,110)); poly(c,[W_(2.1,.30),W_(2.1,.50),W_(4.6,.58),W_(4.6,.42),W_(4.3,.24)],(214,88,30)); poly(c,[W_(2.02,.20),W_(2.02,.98),W_(2.22,.98),W_(2.22,.20)],(70,76,100))
    for u in (2.7,3.4,4.1): x,y=W_(u,.64); c.new_path(); c.arc(x,y,11,0,TAU); col(c,(245,247,252)); c.fill()
def machen(name):
    B=cv2.imread('/home/claude/schnitt/b/tisch.png'); a=cv2.imread(f'/home/claude/schnitt/b/{name}.png',-1).astype(np.float32); al=a[...,3:]/255; h,w=al.shape[:2]; o,u=[np.array(k[::-1],np.float32) for k in SKY[name]]; q=np.clip(np.linspace(0,1.55,h),0,1)[:,None,None]; sky=np.repeat(o*(1-q)+u*q,w,1)
    if name in("japan","aegypten"): cx,cy,r=(int(w*.80),int(h*.15),int(w*.10)) if name=="japan" else (int(w*.76),int(h*.17),int(w*.10)); m=np.zeros((h,w),np.uint8); cv2.circle(m,(cx,cy),r,255,-1,cv2.LINE_AA); g=cv2.GaussianBlur(m,(0,0),60).astype(np.float32)[...,None]/255; m=m.astype(np.float32)[...,None]/255; k=np.array((60,70,240) if name=="japan" else (170,240,255),np.float32); sky=sky+(np.array((200,240,255),np.float32)-sky)*g*.8; sky=sky*(1-m)+k*m
    pic=(a[...,:3]*al+sky*(1-al)).clip(0,255); PIC=cv2.resize(pic.astype(np.uint8),(TW,TH),interpolation=cv2.INTER_AREA); I=cv2.integral(PIC.astype(np.float64))
    def zellen(xs,ys): D=I[np.ix_(ys,xs)]; s=D[1:,1:]-D[:-1,1:]-D[1:,:-1]+D[:-1,:-1]; f=np.outer(np.diff(ys),np.diff(xs))[...,None]; return (s/f).astype(np.uint8)
    # Farben etwas kraeftiger, damit frueh Kontrast da ist
    def linien(n): xs=sorted([round(i*TW/NC) for s,i in CUT[:n] if s=="c"]); ys=sorted([round(i*TH/NR) for s,i in CUT[:n] if s=="r"]); return np.array([0]+xs+[TW]),np.array([0]+ys+[TH])
    def flaeche(xs,ys): z=zellen(xs,ys); ix=np.repeat(np.arange(len(xs)-1),np.diff(xs)); iy=np.repeat(np.arange(len(ys)-1),np.diff(ys)); return z[iy][:,ix],z
    CA={}
    def tex(n,neu=1.):
        """Oberflaeche nach n Schnitten; neu=0..1: Fuge oeffnet sich"""
        if n not in CA:
            if len(CA)>3: CA.clear()
            xs,ys=linien(n); t,z=flaeche(xs,ys); t=t.copy(); hi=np.clip(t.astype(np.int16)+26,0,255).astype(np.uint8)
            for x in xs[:-1]: t[:,x:x+4]=hi[:,x:x+4]
            for y in ys[:-1]: t[y:y+4]=hi[y:y+4]
            for x in xs[1:-1]: t[:,x-3:x+2]=(t[:,x-3:x+2]*.32).astype(np.uint8)
            for y in ys[1:-1]: t[y-3:y+2]=(t[y-3:y+2]*.32).astype(np.uint8)
            CA[n]=(t,z,xs)
        t,z,xs=CA[n]
        if neu<1 and n>0:
            t=t.copy(); s,i=CUT[n-1]; g=int(2+12*(1-neu))
            if s=="c": x=round(i*TW/NC); t[:,x-g:x+g]=(t[:,x-g:x+g]*.22).astype(np.uint8)
            else: y=round(i*TH/NR); t[y-g:y+g]=(t[y-g:y+g]*.22).astype(np.uint8)
        return t,z,xs
    Q0=np.float32([P(X0,Y1,BZ),P(X1,Y1,BZ),P(X1,Y0,BZ),P(X0,Y0,BZ)]); FL=np.float32([(150,455),(930,455),(930,1430),(150,1430)]); FQ=np.float32([P(X0,Y0,BZ),P(X1,Y0,BZ),P(X1,Y0,0),P(X0,Y0,0)])
    s=np.zeros((H,W),np.uint8); cv2.fillPoly(s,[np.int32([P(X0+.1,Y1+.1,0),P(X1+.55,Y1+.05,0),P(X1+.55,Y0-.18,0),P(X0+.2,Y0-.22,0)])],255); s=cv2.GaussianBlur(s,(0,0),22); TB=(B.astype(np.float32)*(1-s[...,None].astype(np.float32)/255*.55)).astype(np.uint8)
    def warp(im,t,Q,quad=None):
        M=cv2.getPerspectiveTransform(np.float32([(0,0),(t.shape[1],0),(t.shape[1],t.shape[0]),(0,t.shape[0])]),Q); x0,y0=np.maximum(np.floor(Q.min(0)).astype(int)-2,0); x1,y1=np.minimum(np.ceil(Q.max(0)).astype(int)+2,(W,H)); Tm=np.array([[1,0,-x0],[0,1,-y0],[0,0,1]],np.float64)@M; sz=(int(x1-x0),int(y1-y0)); o=cv2.warpPerspective(t,Tm,sz,flags=cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); m=np.zeros((sz[1],sz[0]),np.uint8); cv2.fillConvexPoly(m,np.int32((Q-(x0,y0))*16),255,cv2.LINE_AA,4); m=cv2.merge([m]*3); R=im[y0:y1,x0:x1,:3]; im[y0:y1,x0:x1,:3]=cv2.add(cv2.multiply(R,255-m,scale=1/255),cv2.multiply(o,m,scale=1/255))
    def lage(i):
        s,j=CUT[i]
        return ((.15,Y1-j*BH/NR,0.) if s=="r" else (X0+j*BW/NC,BY-.05,-math.pi/2))
    def pose(t):
        n=int(np.searchsorted(TC,t+1e-6,side="right")); i=max(0,n-1); j=min(NK-1,n)
        if n==0: a=(2.4,1.6,-.5); b=lage(0); u=cl(t/TC[0]); q=io(cl(u/.7)); z=lerp(1.7,1.0,q) if u<.7 else 1.0*(1-((u-.7)/.3)**2)
        elif n>=NK: a=lage(NK-1); b=(5.5,2.5,-.3); u=cl((t-TC[-1])/.4); q=u*u; z=.0+1.8*u
        else: a,b=lage(i),lage(j); d=TC[j]-TC[i]; u=(t-TC[i])/d; q=io(cl((u-.12)/.55)); tu=1 if a[2]!=b[2] else 0; hm=min(1.15,.45+d*.95+.35*tu); z=hm*math.sin(cl(u/.5)*math.pi/2) if u<.5 else hm*(1-((u-.5)/.5)**2.2)
        return tuple(lerp(x,y,q) for x,y in zip(a,b))+(z,)
    typ,de,en=INFO[name]; ANT=en if EN else de; TIT=TI[typ][EN]
    def frame(g):
        t=g/FPS; im=np.zeros((H,W,4),np.uint8); im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); n=int(np.searchsorted(TC,t+1e-6,side="right")); q=t-(TC[n-1] if n else -9)
        if t<TEND:
            im[...,:3]=TB; e=io((t-TR)/TL); 
            if t<TE_:
                tx,z,xs=tex(n,cl(q/.16)); 
                if n and q<.10: tx=cv2.addWeighted(tex(n-1)[0] if 0 else tx,1,tx,0,0)
            else:
                k=[60,120,250,0][min(3,int((t-TE_)/(ST_/4)))]
                if k: xs=np.unique(np.round(np.linspace(0,TW,k+1)).astype(int)); ys=np.unique(np.round(np.linspace(0,TH,int(k*1.25)+1)).astype(int)); tx,z=flaeche(xs,ys)
                else: tx=PIC; z=cv2.resize(PIC,(NC,NR),interpolation=cv2.INTER_AREA); xs=np.round(np.linspace(0,TW,NC+1)).astype(int)
            dy=7*math.exp(-q*16) if n and t<TE_ else 0; Q=Q0*(1-e)+FL*e+np.float32([0,dy])
            if e<=0:
                f=np.repeat(z[-1:],1,0); ix=np.repeat(np.arange(len(xs)-1),np.diff(xs)); fr=(f[:,ix].astype(np.float32)*.60).astype(np.uint8); fr=np.repeat(fr,60,0)
                if t<TE_: 
                    for x in xs[1:-1]: fr[:,x-3:x+2]=(fr[:,x-3:x+2]*.45).astype(np.uint8)
                warp(im,fr,FQ+np.float32([0,dy*.5]))
            else: im[...,:3]=cv2.convertScaleAbs(im[...,:3],alpha=1-.55*e); r=np.float32([[-14,-14],[14,-14],[14,14],[-14,14]])*e; warp(im,np.full((8,8,3),255,np.uint8),Q+r)
            warp(im,tx,Q)
            if q<.05 and n and t<TE_: pass
            sf.mark_dirty(); c=C.Context(sf)
            if t<TC[-1]+.42: x,y,th,z_=pose(t); messer(c,x,y,BZ-.05+z_,th)
            if n and t<TE_ and q<.22:
                s,j=CUT[n-1]; a=(1-q/.22); r=random.Random(n)
                for i in range(12): u=r.random(); xx,yy=((X0+u*BW,Y1-j*BH/NR) if s=="r" else (X0+j*BW/NC,Y0+u*BH)); px,py=P(xx+r.uniform(-.35,.35)*q*5,yy+r.uniform(-.2,.2)*q*5,BZ+.1+3.2*q-9*q*q); c.new_path(); c.arc(px,py,r.uniform(3,7)*a,0,TAU); col(c,WI,.8*a); c.fill()
            c.set_source(grad(0,170,0,560,(0,(0,0,0,.0)),(.35,(0,0,0,.42)),(1,(0,0,0,0)))); c.rectangle(0,170,W,390); c.fill()
            if t<TZ-.1: otext(c,TIT[0],540,318,96,WI,20); otext(c,TIT[1],540,422,96,(255,212,60),20)
            else: 
                q2=spring((t-TZ+.1)*1.5); c.save(); c.translate(540,318); c.scale(max(.01,q2),max(.01,q2)); otext(c,"Got it?" if EN else "Hattest du's?",0,0,104,WI,20); c.restore()
                q3=spring((t-TZ-.12)*1.4)
                if q3>.01: c.save(); c.translate(540,1330); c.rotate(-.03); c.scale(q3,q3); font(c,"Black",120); w_=min(920,adv(c,ANT)+110); rr(c,-w_/2,-92,w_,176,56); col(c,GR); c.fill_preserve(); col(c,BK); c.set_line_width(14); c.stroke(); text(c,ANT,0,40,120,"Black",(6,40,24),maxw=w_-90); c.restore()
                parts(c,540,900,t-TZ-.1,80,1100,[GR,WI,(255,212,60),(255,110,150)],5,1100,1.5,up=450)
            if t<TR:
                xs,ys=linien(n); tl=(len(xs)-1)*(len(ys)-1); fr=0 if n<13 else 1 if n<27 else 2 if n<41 else 3; otext(c,ZW[fr][EN],485,1392,48,(255,225,80),12,800); x,y,w_,h_=90,1424,790,136; rr(c,x,y,w_,h_,44); col(c,BK,.88); c.fill_preserve(); col(c,WI,.9); c.set_line_width(5); c.stroke(); text(c,"CUT" if EN else "SCHNITT",x+38,y+46,30,"ExtraBold",(205,205,222),anchor="l"); text(c,"PIECES" if EN else "TEILE",x+w_-38,y+46,30,"ExtraBold",(205,205,222),anchor="r"); pu=1+.12*math.exp(-q*14) if n else 1; text(c,f"{n}/{NK}",x+38,y+112,66*pu,"Black",(255,212,60),anchor="l"); text(c,str(tl) if t<TE_ else "HD",x+w_-38,y+112,66,"Black",WI,anchor="r")
                rr(c,x+330,y+62,240,18,9); col(c,WI,.18); c.fill(); rr(c,x+330,y+62,max(18,240*n/NK),18,9); col(c,(255,212,60)); c.fill()
            if TR-.02<t<TR+.14: col(c,WI,.5*(1-(t-TR)/.14 if t>TR else 1)); c.paint()
        else:
            tt=t-TEND; b=cv2.GaussianBlur(cv2.resize(PIC,(135,240),interpolation=cv2.INTER_AREA),(0,0),7); im[...,:3]=(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*.30).astype(np.uint8); sf.mark_dirty(); c=C.Context(sf)
            endcard(c,tt,*(("WHICH CUT","DID YOU KNOW IT?",(("1–20","Eagle eye"),("21–35","Really strong"),("36–50","Not bad"),("51+","Clean your glasses!")),"Comment your cut number!") if EN else ("BEI WELCHEM","SCHNITT?",(("1–20","Adlerauge"),("21–35","Richtig stark"),("36–50","Geht noch was"),("51+","Brille putzen!")),"Schreib deine Schnittzahl!")))
            if tt<.10: col(c,BK,1-tt/.10); c.paint()
        font(c,"Black",32); w1=adv(c,"BITWERK"); otext(c,"BITWERK",518,150,32,WI,8); otext(c,"AI",518+w1/2+4+adv(c,"AI")/2,150,32,(255,160,70),8)
        left=TEND-t
        if 0<left<.22:
            q=1-left/.22
            for i,kk in enumerate((WI,(255,212,60),BK)): c.new_path(); c.arc(540,940,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
        sf.flush(); return im[...,:3].copy()
    def sound(fn):
        import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise,tm
        S.start(TOTAL); f="f"; rs=np.random.default_rng(3)
        def hack(v,k):
            x=tm(.16); return S.flt(S.ns(.16),900,7500)*np.exp(-x*70)*.9+np.sin(2*np.pi*(190+k)*x*np.exp(-x*3))*np.exp(-x*34)*1.0+S.flt(S.ns(.16),200,900)*np.exp(-x*40)*.5
        for i,t in enumerate(TC): put(f,hack(1,rs.uniform(-18,18)+i*1.6),t,.62); put(f,S.flt(S.ns(.09),4500,12000)*np.exp(-tm(.09)*30),t-.05,.07)
        for j in range(14): put(f,hack(1,110+j*9),TE_+j*ST_/14,.42)
        ch=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)]
        for b in range(int(TR/2)+1):
            x=tm(2.2); [put("m",(np.sin(2*np.pi*S.hz(m)*x)+.3*np.sin(4*np.pi*S.hz(m)*x))*np.minimum(1,x/.4)*np.minimum(1,(2.2-x)/.5),b*2.,.05) for m in ch[b%4]]; [put("m",ding(S.hz(ch[b%4][q%3]+24),.35,9),b*2.+q*.5,.05) for q in range(4)]
        put(f,rise(1.6),TE_-1.0,.2); put(f,whoosh(.5),TR,.5); [put(f,ding(q,1.3,3.6),TZ-.02+j*.06,.24) for j,q in enumerate((523,659,784,1047,1319))]; put(f,boom(.9),TZ,.6); put(f,pop(500),TZ+.14,.4); put(f,whoosh(.34),TEND-.26,.5); put(f,boom(.6),TEND,.3); [put(f,pop(330*2**(j*3/12)),TEND+.4+j*.18,.42) for j in range(4)]; put(f,ding(1047,.9,5),TEND+1.22,.26); put(f,ding(1568,.9,5),TEND+1.3,.2); S.save(fn+".wav",[TZ])
    return frame,sound
