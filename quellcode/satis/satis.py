import sys; sys.path[:0]=['/home/claude/spiel','/home/claude/stopp','/home/claude/satis']
from spiel import *; import core as K, colorsys
EN=K.LG.EN; GE=(255,212,60); PK=(255,86,140); BL=(70,170,255); MI=(60,232,170); OR=(255,140,50); VI=(170,110,255)
def T2(de,en): return en if EN else de
def hsv(h,s=.72,v=1.): return tuple(int(255*q) for q in colorsys.hsv_to_rgb(h%1,s,v))
CX,CY=540,930
def grund(a,b,vx=540,vy=900):
    y,x=np.mgrid[0:H//4,0:W//4]; d=np.clip(np.hypot((x*4-vx)/900,(y*4-vy)/1300),0,1)[...,None]; im=np.array(a[::-1],np.float32)*(1-d)+np.array(b[::-1],np.float32)*d; im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC); im+=np.random.default_rng(1).normal(0,1.1,(H,W,1)); return im.clip(0,255).astype(np.uint8)
def leer(): im=np.zeros((H,W,4),np.uint8); s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); return im,s,C.Context(s)
def glow(bg,im,st=1.0,sg=7):
    """im (schwarz + Leuchtendes) auf Hintergrund addieren, mit Schein"""
    q=cv2.resize(im[...,:3],(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),sg),st,cv2.GaussianBlur(q,(0,0),sg*3),st*.7,0); return cv2.add(cv2.add(bg,cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)),im[...,:3])
def kreis(c,x,y,r,k,a=1): c.new_path(); c.arc(x,y,max(0,r),0,TAU); col(c,k,a); c.fill()
def kugel(c,x,y,r,k): kreis(c,x,y,r,k); c.set_source(C.RadialGradient(x-r*.35,y-r*.4,0,x,y,r)) if 0 else None; kreis(c,x-r*.3,y-r*.36,r*.30,(255,255,255),.55)
def titel(c,a,b,k=GE): otext(c,a,540,318,92,WI,20); otext(c,b,540,424,96,k,20)
def marke2(c): marke(c)
def ende(c,tt,bild,sf,im,args): pass
def bau(TEND,zeichne,args,ton,hits):
    """zeichne(t)->BGR-Bild ohne Titel; args=Endkarte"""
    TOTAL=TEND+3.9; N=round(TOTAL*FPS); eb=[None]
    def frame(g):
        t=g/FPS
        if t<TEND: B=zeichne(t)
        else:
            if eb[0] is None: eb[0]=(cv2.resize(cv2.GaussianBlur(cv2.resize(zeichne(TEND-.05),(135,240),interpolation=cv2.INTER_AREA),(0,0),7),(W,H),interpolation=cv2.INTER_CUBIC)*.35).astype(np.uint8)
            B=eb[0]
        im=np.empty((H,W,4),np.uint8); im[...,:3]=B; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf)
        if t>=TEND: endcard(c,t-TEND,*args)
        if t>=TEND and t-TEND<.1: col(c,BK,1-(t-TEND)/.1); c.paint()
        marke(c); L=TEND-t
        if 0<L<.22:
            q=1-L/.22
            for i,kk in enumerate((WI,GE,BK)): c.new_path(); c.arc(540,940,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
        sf.flush(); return im[...,:3].copy()
    def sound(fn):
        import slib as S; from slib import put,ding,boom,whoosh,pop,tm
        S.start(TOTAL); ton(S); put("f",whoosh(.34),TEND-.26,.5); put("f",boom(.6),TEND,.3); [put("f",pop(330*2**(j*3/12)),TEND+.4+j*.18,.42) for j in range(4)]; put("f",ding(1047,.9,5),TEND+1.22,.26); put("f",ding(1568,.9,5),TEND+1.3,.2); S.save(fn+".wav",hits)
    return frame,sound,N
def flaeche(S,T,ch=((57,60,64,69),(53,57,60,65),(48,55,64,67),(55,59,62,67)),v=.045,d=3.2):
    for b in range(int(T/d)+1):
        x=S.tm(d+.5); [S.put("m",(np.sin(2*np.pi*S.hz(m-12)*x)+.35*np.sin(4*np.pi*S.hz(m-12)*x*1.002))*np.minimum(1,x/.7)*np.minimum(1,(d+.5-x)/.7),b*d,v) for m in ch[b%4]]; S.put("m",np.sin(2*np.pi*S.hz(ch[b%4][0]-24)*x)*np.minimum(1,x/.2)*np.minimum(1,(d+.5-x)/.6),b*d,v*2)
def mar(S,m,l=.8):
    x=S.tm(l); f=S.hz(m); return (np.sin(2*np.pi*f*x)*np.exp(-x*5)+.35*np.sin(2*np.pi*f*3.93*x)*np.exp(-x*16)+.10*np.sin(2*np.pi*f*9.2*x)*np.exp(-x*40))*np.minimum(1,x/.002)
PEN=[57,60,62,64,67,69,72,74,76,79,81,84,86,88,91,93]
def panel3(c,l,a,r,b,k=GE):
    X,Y,w,h=90,1424,790,136; rr(c,X,Y,w,h,44); col(c,BK,.80); c.fill_preserve(); col(c,WI,.85); c.set_line_width(4); c.stroke(); text(c,l,X+38,Y+46,30,"ExtraBold",(205,205,222),anchor="l"); text(c,a,X+38,Y+112,66,"Black",k,anchor="l"); text(c,r,X+w-38,Y+46,30,"ExtraBold",(205,205,222),anchor="r"); text(c,b,X+w-38,Y+112,66,"Black",WI,anchor="r")
def kopf(B,f):
    im=np.empty((H,W,4),np.uint8); im[...,:3]=B; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf); f(c); sf.flush(); return im[...,:3].copy()
# ---------------------------------------------------------------- 1 Ringe
def ringe():
    NR=9; R0=92; DR=41; GAP=.46; dt=1/240; BR=20
    def sim(seed):
        r=random.Random(seed); x,y=0.,-10.; a=r.uniform(0,TAU); v=430.; vx,vy=v*math.cos(a),v*math.sin(a); G=520.; k=0; P=[]; B=[]; F=[]; ph=[r.uniform(0,TAU) for _ in range(NR)]; om=[(1 if i%2 else -1)*(1.0+.09*i) for i in range(NR)]; E=.5*v*v-G*10; last=0
        for i in range(int(34/dt)):
            t=i*dt; vy+=G*dt; x+=vx*dt; y+=vy*dt; d=math.hypot(x,y)
            if k<NR and d>R0+DR*k-BR-4:
                n=(x/d,y/d); vn=vx*n[0]+vy*n[1]
                if vn>0:
                    an=(math.atan2(y,x)-ph[k]-om[k]*t)%TAU; g=GAP*(1.0-.03*k)
                    if min(an,TAU-an)<g/1.0*.5*min(1.4,(1.9-.10*k)): F.append((t,k,x,y)); k+=1; last=t
                    else:
                        vx-=2*vn*n[0]; vy-=2*vn*n[1]; j=r.uniform(-.16,.16); c_,s_=math.cos(j),math.sin(j); vx,vy=vx*c_-vy*s_,vx*s_+vy*c_; s=math.sqrt(max(2.6e5+k*4.2e4+2*G*y,6e4)/max(1,vx*vx+vy*vy)); vx*=s; vy*=s; q=(R0+DR*k-BR-4.5)/d; x*=q; y*=q; B.append((t,k,x,y))
            if i%4==0: P.append((x,y,k))
            if k==NR and t-last>1.7: return P,B,F,ph,om,t
        return None
    best=None
    for s in range(1500):
        q=sim(s)
        if q and 18.5<q[2][-1][0]<25 and q[2][0][0]>.7 and q[2][-1][0]-q[2][-2][0]>1.8 and max(b[0]-a[0] for a,b in zip(q[2],q[2][1:]))<7.5: best=q; break
    P,B,F,ph,om,_=best; TF=F[-1][0]; TEND=TF+2.1; print("ringe",s,TF,len(B)); bg=grund((38,20,74),(10,8,26)); FT=[f[0] for f in F]
    def z(t):
        im,sf,c=leer(); i=min(len(P)-1,int(t*60)); k=P[i][2]
        for j in range(NR):
            h=hsv(.92+.075*j); r=R0+DR*j
            if j>=k: a=ph[j]+om[j]*t; g=GAP*(1-.03*j)*.5*min(1.4,(1.9-.10*j))+.02; hit=max([1-(t-b[0])/.22 for b in B if b[1]==j and 0<=t-b[0]<.22]+[0]); c.new_path(); c.arc(CX,CY,r,a+g,a+TAU-g); c.set_line_cap(1); c.set_line_width(13+9*hit); col(c,lk(h,WI,hit*.8) if 'lk' in globals() else h); c.stroke()
            else:
                q=t-FT[j]
                if q<.8:
                    rn=random.Random(j)
                    for m in range(64): an=TAU*m/64; v=rn.uniform(120,620); kreis(c,CX+math.cos(an)*(r+v*q),CY+math.sin(an)*(r+v*q)+500*q*q,rn.uniform(4,9)*(1-q/.8),h,1-q/.8)
        for m in range(26,0,-1):
            if i-m>=0: kreis(c,CX+P[i-m][0],CY+P[i-m][1],BR*(1-m/30),hsv(.12+.02*m),.5*(1-m/27))
        kugel(c,CX+P[i][0],CY+P[i][1],BR,WI); sf.flush(); O=glow(bg,im,.8)
        def f(c):
            if t<TF: titel(c,T2("Schafft es der Ball","Can the ball"),T2("NACH DRAUSSEN?","ESCAPE?"))
            else: otext(c,T2("GESCHAFFT!","IT'S OUT!"),540,370,128*(.6+.4*spring((t-TF)*1.6)),MI,24); parts(c,540,900,t-TF,90,1200,[MI,WI,GE,PK],8,1100,1.6,up=420)
            l=NR-k; panel3(c,T2("RINGE ÜBRIG","RINGS LEFT"),str(l),T2("ZEIT","TIME"),f"{min(t,TF):.1f} s".replace(".","," if not EN else "."))
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND); [S.put("f",mar(S,PEN[(n*3+b[1])%12]+(b[1]//3)*0),b[0],.30) for n,b in enumerate(B)]
        for j,f in enumerate(F): S.put("f",S.whoosh(.35),f[0],.4); [S.put("f",S.ding(S.hz(PEN[min(15,j+q*2)]+12),.9,5),f[0]+q*.05,.20) for q in range(3)]
        S.put("f",S.boom(.9),TF,.6)
    return bau(TEND,z,(T2("WIE LANGE","HOW LONG"),T2("HAST DU GETIPPT?","DID YOU GUESS?"),((T2("20–25 s","20–25 s"),T2("Hellseher","Psychic")),("10–20 s",T2("Optimist","Optimist")),("0–10 s",T2("Viel zu früh","Way too early")),("∞",T2("Pessimist","Pessimist"))),T2("Schreib deinen Tipp!","Comment your guess!")),ton,[TF])
# ---------------------------------------------------------------- 2 Farbenkrieg
def krieg():
    GX,GY,CS=18,20,48; X0,Y0=540-GX*CS//2,475; KS=(PK,BL,GE,MI); NM=T2(("PINK","BLAU","GELB","GRÜN"),("PINK","BLUE","YELLOW","GREEN")); TW=23.; dt=1/240
    def sim(seed):
        r=random.Random(seed); G=np.zeros((GY,GX),np.int8); G[:GY//2,GX//2:]=1; G[GY//2:,:GX//2]=2; G[GY//2:,GX//2:]=3; b=[]
        for k,(x,y) in enumerate(((4,5),(14,5),(4,15),(14,15))): a=r.uniform(0,TAU); b.append([x,y,math.cos(a),math.sin(a)])
        Fr=[]; Ev=[]; Ct=[]
        for i in range(int(TW/dt)):
            t=i*dt; v=19+t*1.5
            for k in range(4):
                x,y,vx,vy=b[k]; nx,ny=x+vx*v*dt,y+vy*v*dt; R=.34
                for ax in (0,1):
                    px,py=(nx+math.copysign(R,vx),y) if ax==0 else (x,ny+math.copysign(R,vy)); hit=0
                    if not(0<=px<GX and 0<=py<GY): hit=1
                    elif G[int(py),int(px)]!=k: Ev.append((t,k,int(px),int(py))); G[int(py),int(px)]=k; hit=2
                    if hit:
                        j=r.uniform(-.07,.07)
                        if ax==0: vx=-vx; nx=x
                        else: vy=-vy; ny=y
                        a=math.atan2(vy,vx)+j; vx,vy=math.cos(a),math.sin(a)
                        if abs(vx)<.22: vx=math.copysign(.22,vx)
                        if abs(vy)<.22: vy=math.copysign(.22,vy)
                b[k]=[min(max(nx,R),GX-R),min(max(ny,R),GY-R),vx,vy]
            if i%4==0: Fr.append((G.copy(),[tuple(q[:2]) for q in b])); Ct.append(np.bincount(G.ravel(),minlength=4))
        return Fr,Ev,np.array(Ct)
    for s in range(400):
        Fr,Ev,Ct=sim(s); e=np.sort(Ct[-1])[::-1]; L=Ct.argmax(1); ch=int((np.diff(L[300:])!=0).sum()); lt=np.nonzero(L!=L[-1])[0]
        if 5<=e[0]-e[1]<=26 and ch>=6 and lt[-1]>60*18.5: break
    print("krieg",s,Ct[-1],ch,len(Ev)); W_=int(Ct[-1].argmax()); TEND=TW+2.5; bg=grund((30,30,52),(12,12,24)); EV={}
    for n,(t,k,x,y) in enumerate(Ev): EV.setdefault(int(t*60),[]).append((x,y))
    dunkel=[tuple(int(q*.62+14) for q in k) for k in KS]
    def z(t):
        i=min(len(Fr)-1,int(t*60)); G,b=Fr[i]; pal=np.array([k[::-1] for k in dunkel],np.uint8); f=cv2.resize(pal[G],(GX*CS,GY*CS),interpolation=cv2.INTER_NEAREST); O=bg.copy(); f[::CS]=f[::CS]//2; f[:,::CS]=f[:,::CS]//2
        for q in range(16):
            for x,y in EV.get(i-q,[]): p=1-q/16; s=f[y*CS:(y+1)*CS,x*CS:(x+1)*CS]; s[:]=cv2.addWeighted(s,1-.6*p,np.full_like(s,KS[G[y,x]][::-1]),.6*p,0)
        O[Y0:Y0+GY*CS,X0:X0+GX*CS]=f; im,sf,c=leer()
        for k in range(4):
            for m in range(10,0,-1):
                if i-m>=0: p=Fr[i-m][1][k]; kreis(c,X0+p[0]*CS,Y0+p[1]*CS,18*(1-m/12),KS[k],.4*(1-m/11))
            kugel(c,X0+b[k][0]*CS,Y0+b[k][1]*CS,19,tuple(min(255,q+40) for q in KS[k]))
        sf.flush(); O=glow(O,im,.6,5); ct=Ct[i]; n=GX*GY
        def f2(c):
            if t<TW: titel(c,T2("Welche Farbe","Which color"),T2("GEWINNT?","WINS?")); r=TW-t; 
            else: q=spring((t-TW)*1.5); otext(c,T2(f"{NM[W_]} GEWINNT!",f"{NM[W_]} WINS!"),540,370,112*max(.05,q),KS[W_],22); parts(c,540,900,t-TW,90,1200,[KS[W_],WI],9,1100,1.6,up=420)
            X=90
            for k in range(4): w=790*ct[k]/n; c.rectangle(X,1462,w+1,70); col(c,KS[k]); c.fill(); text(c,f"{round(100*ct[k]/n)}%",X+w/2,1510,36,"Black",BK) if w>76 else None; X+=w
            if t<TW and TW-t<5.05: otext(c,str(math.ceil(TW-t)),540,1010,230*(1+.25*(1-(TW-t)%1 if 0 else ((TW-t)%1))),WI,26)
        return kopf(O,f2)
    def ton(S):
        flaeche(S,TEND); la=-1
        for n,(t,k,x,y) in enumerate(Ev):
            if t-la>.045: S.put("f",mar(S,PEN[(x+y//2)%11]+(0,12,5,7)[k]*(k==1),.5),t,.15); la=t
        [S.put("f",S.pop(700),TW-5+j,.45) for j in range(5)]; S.put("f",S.boom(.9),TW,.6); [S.put("f",S.ding(q,1.3,3.6),TW+j*.06,.24) for j,q in enumerate((523,659,784,1047))]
    return bau(TEND,z,(T2("HAST DU","DID YOU"),T2("RICHTIG GETIPPT?","GUESS RIGHT?"),((NM[W_],T2("Volltreffer!","Nailed it!")),(T2("Platz 2","2nd place"),T2("Knapp dran","So close")),(T2("Platz 3","3rd place"),T2("Naja …","Well…")),(T2("Platz 4","4th place"),T2("Autsch","Ouch"))),T2("Schreib deine Farbe!","Comment your color!")),ton,[TW])
# ---------------------------------------------------------------- 3 Gleichklang
def klang():
    n=13; TS=21.; bg=grund((16,42,66),(6,10,24)); A=[2*(23-j) for j in range(n)]; BX=CX; BYY=1230; R=lambda j:110+31*j; TEND=TS+2.6
    def an(j,t): p=(A[j]*t/TS)%2; return p if p<=1 else 2-p   # 0 links, 1 rechts; A gerade/ungerade -> Treffen bei TS
    HI=[(m*TS/A[j],j) for j in range(n) for m in range(1,A[j]+1)]
    def z(t):
        im,sf,c=leer(); tt=min(t,TS); so=t>=TS
        for j in range(n):
            h=hsv(.50+.45*j/n); q=[tt*A[j]/TS]; l=(tt*A[j]/TS)%1*TS/A[j]; a=max(0,1-l/.35) if tt*A[j]/TS>=1 else 0
            if so: a=max(0,1-(t-TS)/1.6)
            c.new_path(); c.arc(BX,BYY,R(j),math.pi,TAU); c.set_line_width(4+5*a); col(c,h,.32+.68*a); c.stroke()
        for j in range(n):
            h=hsv(.50+.45*j/n)
            for m in range(7,-1,-1):
                u=max(0,tt-m*.012); w=math.pi*(1+an(j,u)); kreis(c,BX+R(j)*math.cos(w),BYY+R(j)*math.sin(w),14*(1-m/10),WI if m==0 else h,1 if m==0 else .4*(1-m/8))
        if so or t<.5:
            pass
        c.set_line_width(5); col(c,WI,.55); c.new_path(); c.move_to(BX-R(n-1)-26,BYY); c.line_to(BX+R(n-1)+26,BYY); c.stroke(); sf.flush(); O=glow(bg,im,.9)
        def f(c):
            if not so: titel(c,T2("Wann sind alle","When are they all"),T2("WIEDER GLEICH?","IN SYNC AGAIN?"))
            else: otext(c,"JETZT!" if not EN else "NOW!",540,370,140*max(.05,spring((t-TS)*1.6)),MI,24); parts(c,540,900,t-TS,90,1200,[MI,WI,BL,VI],10,1100,1.6,up=420)
            panel3(c,T2("PUNKTE","DOTS"),str(n),T2("ZEIT","TIME"),f"{min(t,TS):.1f} s".replace(".","," if not EN else "."),MI)
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND,v=.035); SK=[48,52,55,59,60,64,67,71,72,76,79,83,84]
        for t,j in HI:
            if t<TS-.01: S.put("f",mar(S,SK[n-1-j],1.),t,.20)
        [S.put("f",mar(S,m,2.2),TS+j*.012,.26) for j,m in enumerate(SK)]; S.put("f",S.boom(.9),TS,.5)
    return bau(TEND,z,(T2("HAST DU'S","DID YOU"),T2("KOMMEN HÖREN?","HEAR IT COMING?"),((T2("Ja, genau","Yes, exactly"),T2("Musikgehör","Musical ear")),(T2("Fast","Almost"),T2("Richtig gut","Really good")),(T2("Nein","No"),T2("Nochmal hören","Listen again")),(T2("Gänsehaut","Goosebumps"),T2("Willkommen im Club","Join the club"))),T2("Mit Ton nochmal schauen!","Watch again with sound!")),ton,[TS])
# ---------------------------------------------------------------- 4 Wachsender Ball
def wachs():
    RR_=430; dt=1/960
    def sim(g,seed):
        r=random.Random(seed); x,y=r.uniform(-60,60),-200.; vx,vy=r.uniform(-150,150),0.; R=22.; P=[]; B=[]; G=1100.
        for i in range(int(40/dt)):
            t=i*dt; vy+=G*dt; x+=vx*dt; y+=vy*dt; d=math.hypot(x,y)
            if d+R>RR_ and d>0:
                nx,ny=x/d,y/d; vn=vx*nx+vy*ny
                if vn>0:
                    vx-=2*vn*nx; vy-=2*vn*ny; j=r.uniform(-.05,.05); c_,s_=math.cos(j),math.sin(j); vx,vy=vx*c_-vy*s_,vx*s_+vy*c_; v=math.hypot(vx,vy); f=max(v,760)/v; vx*=f; vy*=f; B.append((t,x+nx*R,y+ny*R)); R=min(R*g+1.2,RR_-4)
                q=(RR_-R)/d if d+R>RR_ else 1; x*=q; y*=q
            if i%16==0: P.append((x,y,R,len(B)))
            if R>RR_-6: return P,B,t
        return None
    for g in (1.028,1.024,1.021,1.032,1.018,1.036):
        q=None
        for s in range(12):
            q=sim(g,s)
            if q and 19.5<q[2]<24: break
            q=None
        if q: break
    P,B,TF=q; print("wachs",g,s,TF,len(B)); TEND=TF+2.4; bg=grund((60,20,60),(14,8,26)); bild=np.zeros((H,W,4),np.uint8); st=[-1]
    def spur(i):
        """alte Baelle als bunte Ringe dauerhaft stehen lassen"""
        if i<st[0]: bild[:]=0; st[0]=-1
        s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=bild,stride=W*4); c=C.Context(s)
        for m in range(st[0]+1,i+1):
            if m%2==0: x,y,R,n=P[m]; kreis(c,CX+x,CY+y,R,hsv(.55+m*.0022,.75,.95)); c.new_path(); c.arc(CX+x,CY+y,R,0,TAU); col(c,(20,10,34),.55); c.set_line_width(3); c.stroke()
        s.flush(); st[0]=i
    msk=np.zeros((H,W),np.uint8); cv2.circle(msk,(CX,CY),RR_,255,-1,cv2.LINE_AA)
    def z(t):
        i=min(len(P)-1,int(t*60)); spur(i); O=bg.copy(); im,sf,c=leer(); m=bild[...,:3].max(2)>0; O[m]=(bild[...,:3][m]*.85).astype(np.uint8); hit=max([1-(t-b[0])/.25 for b in B if 0<=t-b[0]<.25]+[0]); x,y,R,n=P[i]
        c.new_path(); c.arc(CX,CY,RR_+7,0,TAU); c.set_line_width(12+8*hit); col(c,WI); c.stroke(); sf.flush(); O=glow(O,im,.5)
        def f(c):
            kreis(c,CX+x,CY+y,R,WI); kreis(c,CX+x,CY+y,R*.86,hsv(.55+i*.0022,.7,1)); kreis(c,CX+x-R*.32,CY+y-R*.38,R*.2,WI,.7)
            if t<TF: titel(c,T2("Jeder Sprung: größer!","Every bounce: bigger!"),T2("WANN STECKT ER FEST?","WHEN IS IT STUCK?"),GE)
            else: otext(c,T2("VOLL!","FULL!"),540,370,140*max(.05,spring((t-TF)*1.6)),MI,24); parts(c,540,900,t-TF,90,1200,[MI,WI,GE,PK],11,1100,1.6,up=420)
            panel3(c,T2("SPRÜNGE","BOUNCES"),str(n),T2("GRÖSSE","SIZE"),f"{min(100,round(100*R/RR_))} %")
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND); la=-1
        for n,b in enumerate(B):
            if b[0]-la>.03: S.put("f",mar(S,48+min(44,int(44*n/len(B)))+(n%2)*0,.6),b[0],.30); la=b[0]
        S.put("f",S.boom(1.),TF,.7); [S.put("f",S.ding(q,1.3,3.6),TF+j*.06,.24) for j,q in enumerate((523,659,784,1047))]
    nb=len(B); a=nb//10*10
    return bau(TEND,z,(T2("WIE VIELE SPRÜNGE","HOW MANY BOUNCES"),T2("HAST DU GETIPPT?","DID YOU GUESS?"),((str(nb),T2("Unfassbar!","Unreal!")),(f"±10",T2("Sehr stark","Really strong")),("±30",T2("Nicht schlecht","Not bad")),(T2("Daneben","Way off"),T2("Nochmal!","Again!"))),T2("Schreib deinen Tipp!","Comment your guess!")),ton,[TF])
# ---------------------------------------------------------------- 5 Kugelregen
def regen():
    KS=(PK,OR,GE,MI,BL); NM=T2(("PINK","ORANGE","GELB","GRÜN","BLAU"),("PINK","ORANGE","YELLOW","GREEN","BLUE")); n=5; X0,X1=90,990; BWI=(X1-X0)/n; TOP,BO=520,1395; JT=1120; FULL=46; BR=13; dt=1/240
    pegs=[(X0+BWI*(.5*(r%2)+q*.5)+ (0 if r%2 else BWI*.25),TOP+95+r*78) for r in range(6) for q in range(0,11)]; pegs=[(x,y) for x,y in pegs if X0+30<x<X1-30]
    def sim(seed):
        r=random.Random(seed); L=[]; Z=[0]*n; FL=[]; HT=[]; Ev=[]; sp=0.; sid=0; ziel=None; tw=None
        for i in range(int(40/dt)):
            t=i*dt
            if tw is None and t>=sp: sp+=max(.05,.16-.0035*t); L.append([r.uniform(X0+60,X1-60),TOP-40.,r.uniform(-60,60),60.,sid]); sid+=1
            N_=[]
            for b in L:
                b[3]+=1500*dt; b[0]+=b[2]*dt; b[1]+=b[3]*dt
                if b[0]<X0+BR: b[0]=X0+BR; b[2]=abs(b[2])*.6
                if b[0]>X1-BR: b[0]=X1-BR; b[2]=-abs(b[2])*.6
                if b[1]<JT:
                    for m,(px,py) in enumerate(pegs):
                        dx,dy=b[0]-px,b[1]-py
                        if abs(dy)<26 and dx*dx+dy*dy<(BR+11)**2:
                            d=math.hypot(dx,dy) or 1; nx,ny=dx/d,dy/d; vn=b[2]*nx+b[3]*ny
                            if vn<0: b[2]-=1.55*vn*nx; b[3]-=1.55*vn*ny; b[2]+=r.uniform(-40,40); HT.append((t,m))
                            b[0]=px+nx*(BR+11.2); b[1]=py+ny*(BR+11.2)
                else:
                    k=min(n-1,max(0,int((b[0]-X0)/BWI))); l,rr_=X0+k*BWI+BR+7,X0+(k+1)*BWI-BR-7; b[0]=min(max(b[0],l),rr_)
                    if b[1]>BO-(BO-JT-20)*Z[k]/FULL-BR: Ev.append((t,k,Z[k])); Z[k]+=1; continue
                N_.append(b)
            L=N_
            if i%4==0: FL.append(([(b[0],b[1],b[4]) for b in L],tuple(Z)))
            if tw is None and max(Z)>=FULL: tw=t
            if tw is not None and t>tw+2.5: return FL,HT,Ev,tw
        return None
    for s in range(300):
        q=sim(s)
        if not q: continue
        FL,HT,Ev,TF=q; e=sorted(FL[int(TF*60)][1])[::-1]; ld=[int(np.argmax(f[1])) for f in FL[240:int(TF*60)]]; w=int(np.argmax(FL[int(TF*60)+1][1]))
        if e[0]-e[1]<=2 and sum(a!=b for a,b in zip(ld,ld[1:]))>=4 and w!=2: break
    print("regen",s,TF,e,len(HT)); TEND=TF+2.5; W_=w; bg=grund((26,46,58),(8,14,24)); SL=6
    def z(t):
        i=min(len(FL)-1,int(t*60)); L,Z=FL[i]; O=bg.copy(); im,sf,c=leer()
        hm={}
        for (tt,m) in HT:
            if 0<=t-tt<.18: hm[m]=max(hm.get(m,0),1-(t-tt)/.18)
        for m,(px,py) in enumerate(pegs): a=hm.get(m,0); kreis(c,px,py,10+4*a,tuple(int(lerp(p,q,a)) for p,q in zip((120,140,170),(255,240,180))))
        for x,y,d in L: kugel(c,x,y,BR,hsv(d*.618,.55,1))
        sf.flush(); 
        def jars(c):
            for k in range(n):
                x=X0+k*BWI+7; w=BWI-14; h=(BO-JT-20)*min(1,Z[k]/FULL); wv=[ (x+w*q/16,BO-h+5*math.sin(q*.8+t*5+k)) for q in range(17)]; rr(c,x,JT,w,BO-JT,26); c.save(); c.clip(); c.new_path(); [c.line_to(*p) for p in wv]; c.line_to(x+w,BO+4); c.line_to(x,BO+4); c.close_path(); c.set_source(grad(0,BO-h,0,BO,(0,tuple(min(255,int(v*1.12+10)) for v in KS[k])),(1,tuple(int(v*.62) for v in KS[k])))); c.fill(); c.restore(); rr(c,x,JT,w,BO-JT,26); col(c,WI,.75); c.set_line_width(5); c.stroke(); rr(c,x+14,JT+22,10,BO-JT-60,5); col(c,WI,.18); c.fill()
        O=kopf(O,jars); O=glow(O,im,.45,5)
        def f(c):
            if t<TF: titel(c,T2("Welches Glas ist","Which jar is"),T2("ZUERST VOLL?","FULL FIRST?"))
            else: otext(c,T2(f"{NM[W_]} GEWINNT!",f"{NM[W_]} WINS!"),540,370,112*max(.05,spring((t-TF)*1.5)),KS[W_],22); parts(c,X0+(W_+.5)*BWI,JT,t-TF,90,1200,[KS[W_],WI],12,1100,1.6,up=420)
            [otext(c,f"{min(100,round(100*Z[k]/FULL))}%",X0+(k+.5)*BWI,1450,44,KS[k],12) for k in range(n)]
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND); la=-1
        for t,m in HT:
            if t-la>.035: S.put("f",mar(S,PEN[(m*5)%12]+12,.35),t,.10); la=t
        [S.put("f",S.pop(260+z_*9),t,.16) for t,k,z_ in Ev]; S.put("f",S.boom(.9),TF,.6); [S.put("f",S.ding(q,1.3,3.6),TF+j*.06,.24) for j,q in enumerate((523,659,784,1047))]
    return bau(TEND,z,(T2("AUF WELCHE FARBE","WHICH COLOR"),T2("HAST DU GESETZT?","DID YOU PICK?"),((NM[W_],T2("Volltreffer!","Nailed it!")),(T2("Platz 2","2nd place"),T2("So knapp!","So close!")),(T2("Platz 3","3rd place"),T2("Naja …","Well…")),(T2("Sonst","Other"),T2("Nächstes Mal","Next time"))),T2("Schreib deine Farbe!","Comment your color!")),ton,[TF])
# ---------------------------------------------------------------- 6 Pi-Linie
def pilinie():
    TF=23.; TEND=TF+2.2; L1,L2=205,205; bg=grund((18,24,60),(6,6,20)); SUB=10
    def th(t): u=t/TF; return TAU*(2.2*u+18.8*u**2.1)      # beschleunigt, endet bei 21 Umdrehungen
    Q=[]; 
    def pt(a): return CX+L1*math.cos(a)+L2*math.cos(math.pi*a),CY+L1*math.sin(a)+L2*math.sin(math.pi*a)
    ST=4; can=np.zeros((H,W,4),np.uint8); st=[-1]
    def mal(i):
        if i<st[0]: can[:]=0; st[0]=-1
        s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=can,stride=W*4); c=C.Context(s); c.set_line_cap(1); c.set_operator(C.OPERATOR_OVER)
        for m in range(max(0,st[0]),i):
            a,b=th(min(TF,m/60)),th(min(TF,(m+1)/60)); k=max(1,int((b-a)/.03)); col(c,hsv(.52+a/TAU*.021,.62,1),.92); c.set_line_width(3.2); c.new_path(); [c.line_to(*pt(a+(b-a)*q/k)) for q in range(k+1)]; c.stroke()
        s.flush(); st[0]=i
    def z(t):
        i=int(round(min(t,TF)*60)); mal(i); im,sf,c=leer(); a=th(min(t,TF)); x1,y1=CX+L1*math.cos(a),CY+L1*math.sin(a); x2,y2=pt(a); al=1 if t<TF else max(0,1-(t-TF)/.5)
        c.set_line_cap(1); c.set_line_width(9); col(c,WI,.9*al); c.new_path(); c.move_to(CX,CY); c.line_to(x1,y1); c.line_to(x2,y2); c.stroke(); kreis(c,CX,CY,13,WI,al); kreis(c,x1,y1,13,WI,al); kreis(c,x2,y2,15,GE,1); x0,y0=pt(0); p=.5+.5*math.sin(t*6); c.new_path(); c.arc(x0,y0,20+8*p,0,TAU); c.set_line_width(4); col(c,PK,.9); c.stroke(); sf.flush(); O=glow(bg,can,.55,5); O=glow(O,im,.4,5); d=math.hypot(x2-x0,y2-y0)
        def f(c):
            if t<TF: titel(c,T2("Trifft die Linie","Will the line ever"),T2("JE IHREN START?","MEET ITS START?"),PK)
            else: otext(c,T2("KNAPP DANEBEN!","SO CLOSE!"),540,345,104*max(.05,spring((t-TF)*1.5)),PK,22); otext(c,T2("Pi geht nie auf","Pi never repeats"),540,440,60,WI,16)
            panel3(c,T2("RUNDEN","TURNS"),f"{a/TAU:.0f}" if a>TAU else "0",T2("WINKEL × PI","ANGLE × PI"),"π = 3,14159…" if not EN else "π = 3.14159…",PK)
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND,v=.05); la=0; k=0
        for i in range(int(TF*240)):
            a=th(i/240)*(math.pi-1)/TAU
            if int(a)>la: la=int(a); S.put("f",mar(S,PEN[(k*2)%7+min(7,k//7)],.7),i/240,.24); k+=1
        S.put("f",S.boom(.7),TF,.5); S.put("f",mar(S,56,1.4),TF+.05,.3); S.put("f",mar(S,53,1.4),TF+.3,.3)
    return bau(TEND,z,(T2("HÄTTEST DU'S","DID YOU"),T2("GEDACHT?","EXPECT THAT?"),((T2("Ja, klar","Yes, sure"),T2("Mathe-Profi","Math pro")),(T2("Fast","Almost"),T2("Gutes Gefühl","Good instinct")),(T2("Nein","No"),T2("Willkommen bei Pi","Welcome to pi"))),T2("Schreib Ja oder Nein!","Comment yes or no!")),ton,[TF])
