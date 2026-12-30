from satis import *
from collections import deque
X0,Y0,SZ=90,478,900
def fertig(c,t,TF,s,k=MI,seed=20): otext(c,s,540,370,128*max(.05,spring((t-TF)*1.6)),k,24,940); parts(c,540,900,t-TF,90,1200,[k,WI,GE,PK],seed,1100,1.6,up=420)
def schluss(S,T): S.put("f",S.boom(.9),T,.6); [S.put("f",S.ding(q,1.3,3.6),T+j*.06,.24) for j,q in enumerate((523,659,784,1047))]
# ---------------------------------------------------------------- Sand
def sand(name="pilzhaus"):
    n=100; CS=9; src=cv2.imread(f'/home/claude/druck/d/{name}_g.png'); src=cv2.add(src,cv2.convertScaleAbs(cv2.GaussianBlur(src,(0,0),22),alpha=.5)); crop=src[512:1412,90:990]; pix=cv2.resize(crop,(n,n),interpolation=cv2.INTER_AREA); r=np.random.default_rng(2); T0,T1=.1,20.5; TF=T1+.75; TEND=TF+2.3
    pix=np.clip(pix.astype(float)*(1.12+r.normal(0,.075,(n,n,1)))+6,0,255).astype(np.uint8)
    x=np.arange(n); hz=.55*np.sin(x*.10+1)+.35*np.sin(x*.23+2)+.25*np.sin(x*.051); rows=np.arange(n)[::-1]; u=(rows[:,None]+7*hz[None]*np.minimum(1,rows[:,None]/14.)*np.sin(rows[:,None]*.09+x[None]*.02)+r.uniform(0,1.6,(n,n))); u=np.maximum.accumulate(u[::-1],0)[::-1]; u=(u-u.min())/(u.max()-u.min()); land=T0+(T1-T0)*u**.86
    fall=.30+.34*np.sqrt((np.arange(n)[:,None]+16)/n)*np.ones((1,n)); idx=np.argsort(land.ravel()); L=land.ravel()[idx]; Fz=fall.ravel()[idx]; bg=grund((58,34,30),(16,10,20)); sx=r.normal(0,16,n*n)[idx]
    big=cv2.resize(pix,(SZ,SZ),interpolation=cv2.INTER_NEAREST).astype(np.float32); g=np.ones((SZ,SZ,1),np.float32); 
    for k in range(CS): g[k::CS]*= (1.06 if k==0 else .86 if k==CS-1 else 1); g[:,k::CS]*=(1.06 if k==0 else .86 if k==CS-1 else 1)
    big=np.clip(big*g,0,255).astype(np.uint8)
    def z(t):
        O=bg.copy(); O[Y0-6:Y0+SZ+6,X0-6:X0+SZ+6]=(O[Y0-6:Y0+SZ+6,X0-6:X0+SZ+6]*.55).astype(np.uint8); m=cv2.resize((land<=t).astype(np.uint8),(SZ,SZ),interpolation=cv2.INTER_NEAREST).astype(bool); R=O[Y0:Y0+SZ,X0:X0+SZ]; R[m]=big[m]
        a=np.searchsorted(L,t); b=np.searchsorted(L,t+.7)
        for q in range(a,b):
            p=1-(L[q]-t)/Fz[q]
            if p<0: continue
            i=idx[q]; yy,xx=divmod(int(i),n); px=X0+xx*CS+4+sx[q]*(1-p); y1=Y0+yy*CS; py=Y0-150+(y1-Y0+150)*p*p; k=tuple(int(v) for v in pix[yy,xx]); py=max(py,Y0+4) if p>0 else py
            if y1-Y0+150>0 and (Y0-150+(y1-Y0+150)*p*p)<Y0+22: continue
            cv2.rectangle(O,(int(px)-4,int(py)-int(6+16*p)),(int(px)+4,int(py)+4),k,-1)
        if t>T1+.2:
            q=io((t-T1-.2)/.5); R[:]=cv2.addWeighted(R,1-q,crop,q,0); w=(t-T1-.2)/.8
            if w<1: yy,xx=np.mgrid[0:SZ:4,0:SZ:4]; s=np.exp(-((xx+yy)/(2*SZ)-w)**2/.004)*110; R[:]=cv2.add(R,cv2.resize(cv2.merge([s.astype(np.uint8)]*3),(SZ,SZ)))
        def f(c):
            if t<TF: titel(c,T2("Was malt","What is the"),T2("DER SAND?","SAND DRAWING?"))
            else: fertig(c,t,TF,T2("PILZHAUS!","MUSHROOM HOUSE!"),MI)
            rr(c,X0-5,Y0-5,SZ+10,SZ+10,16); col(c,WI,.85); c.set_line_width(7); c.stroke(); panel3(c,T2("KÖRNER","GRAINS"),(str(int(a)) if EN else f"{int(a):,}".replace(",",".")),T2("FERTIG","DONE"),f"{int(100*a/n/n)} %")
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND,v=.05); x=S.tm(T1); S.put("f",S.flt(S.ns(T1),2500,9000)*np.minimum(1,x/.5)*np.minimum(1,(T1-x)/.4)*(.8+.2*np.sin(x*3)),0,.10)
        for k in range(100): S.put("f",mar(S,PEN[(k*3)%7+min(8,k//12)],.7),T0+(T1-T0)*(k/100)**.86,.22)
        schluss(S,TF-.4)
    return bau(TEND,z,(T2("WANN HAST DU'S","WHEN DID YOU"),T2("ERKANNT?","GET IT?"),((T2("< 30 %","< 30 %"),T2("Adlerauge","Eagle eye")),("30–60 %",T2("Richtig stark","Really strong")),("60–90 %",T2("Geht noch was","Not bad")),("100 %",T2("Erst am Ende","Only at the end"))),T2("Schreib deine Prozentzahl!","Comment your percentage!")),ton,[TF-.4])
# ---------------------------------------------------------------- Verdoppeln
def doppel():
    RR_=408; BR=15; TW=21.; dt=1/240; om=1.25; GH=.50; mx=900
    def sim(seed,rec):
        r=np.random.default_rng(seed); P=np.zeros((1,2)); V=np.array([[300.,-520.]]); H_=np.zeros(1); out=[]; Fr=[]; Ev=[]; Cn=[]; Bo=[]; tot=1
        for i in range(int(TW/dt)):
            t=i*dt; V[:,1]+=620*dt; P=P+V*dt; d=np.hypot(P[:,0],P[:,1]); w=d>RR_-BR; vn=(P*V).sum(1); hit=w&(vn>0)
            if hit.any():
                j=np.nonzero(hit)[0]; a=np.arctan2(P[j,1],P[j,0]); g=(a-om*t+np.pi)%(2*np.pi)-np.pi; esc=np.abs(g)<GH; J=j[~esc]
                if len(J):
                    N_=P[J]/d[J,None]; V[J]-=2*(V[J]*N_).sum(1)[:,None]*N_; th=r.normal(0,.13,len(J)); c_,s_=np.cos(th),np.sin(th); V[J]=np.stack([V[J,0]*c_-V[J,1]*s_,V[J,0]*s_+V[J,1]*c_],1); sp=np.hypot(V[J,0],V[J,1]); V[J]*=(np.clip(sp,820,1050)/sp)[:,None]; P[J]=N_*(RR_-BR-.5); Bo.append(t)
                E=j[esc]
                if len(E):
                    for e in E: out.append([P[e,0],P[e,1],V[e,0],V[e,1],t,H_[e]]); Ev.append(t)
                    k=np.ones(len(P),bool); k[E]=False; m=2*len(E); an=r.uniform(0,2*np.pi,m); P=np.concatenate([P[k],r.normal(0,8,(m,2))]); V=np.concatenate([V[k],np.stack([np.cos(an),np.sin(an)],1)*820]); H_=np.concatenate([H_[k],tot+np.arange(m)]); tot+=m
                    if len(P)>mx: return None
            if i%4==0:
                Cn.append(len(P))
                if rec: Fr.append((P.astype(np.float32).copy(),H_.copy()))
        return Fr,Cn,Ev,Bo,out
    for s in range(4000):
        q=sim(s,False)
        if q and 220<q[1][-1]<700 and q[2][0]<1.5 and q[1][300]>=3 and q[1][600]>=8: break
    Fr,Cn,Ev,Bo,out=sim(s,True); print("doppel",s,Cn[::180],Cn[-1]); TEND=TW+2.5; bg=grund((20,34,72),(8,10,26)); ST={}
    def pt(h):
        h=int(h)
        if h not in ST: ST[h]=hsv(h*.618,.62,1)
        return ST[h]
    def z(t):
        i=min(len(Fr)-1,int(t*60)); im,sf,c=leer(); a=om*min(t,TW); c.new_path(); c.arc(CX,CY,RR_+7,a+GH,a+TAU-GH); c.set_line_cap(1); c.set_line_width(13); col(c,WI); c.stroke()
        for m,al in ((6,.16),(3,.34)):
            if i>=m and len(Fr[i-m][0])<260:
                for (x,y),h in zip(*Fr[i-m]): kreis(c,CX+x,CY+y,BR*.8,pt(h),al)
        for o in out:
            q=t-o[4]
            if 0<=q<1.1: kreis(c,CX+o[0]+o[2]*q,CY+o[1]+o[3]*q+500*q*q,BR,pt(o[5]),1-q/1.1)
        for (x,y),h in zip(*Fr[i]): kreis(c,CX+x,CY+y,BR,pt(h)); kreis(c,CX+x-4,CY+y-5,4,WI,.6)
        sf.flush(); O=glow(bg,im,.55); nz=Cn[i]; pu=max([1-(t-e)/.2 for e in Ev[-1:0:-1] if 0<=t-e<.2]+[0])
        def f(c):
            if t<TW: titel(c,T2("1 raus = 2 neue","1 out = 2 new"),T2("WIE VIELE WERDEN'S?","HOW MANY IN THE END?"))
            else: fertig(c,t,TW,T2(f"{Cn[-1]} BÄLLE!",f"{Cn[-1]} BALLS!"),MI,21)
            panel3(c,T2("BÄLLE","BALLS"),str(nz),T2("NOCH","LEFT"),f"{max(0,TW-t):.1f} s".replace(".","," if not EN else "."))
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND); la=-1
        for n,b in enumerate(Bo):
            if b-la>.06: S.put("f",mar(S,PEN[(n*3)%10],.4),b,.13); la=b
        la=-1
        for n,e in enumerate(Ev):
            if e-la>.05: S.put("f",S.pop(420+min(900,n*3)),e,.30); S.put("f",mar(S,PEN[min(15,4+n//22)]+12,.6),e,.14); la=e
        schluss(S,TW)
    nb=Cn[-1]
    return bau(TEND,z,(T2("WIE VIELE","HOW MANY"),T2("HAST DU GETIPPT?","DID YOU GUESS?"),((str(nb),T2("Unmöglich!","Impossible!")),("±30",T2("Sehr stark","Really strong")),("±100",T2("Nicht schlecht","Not bad")),(T2("Daneben","Way off"),T2("Nochmal!","Again!"))),T2("Schreib deinen Tipp!","Comment your guess!")),ton,[TW])
# ---------------------------------------------------------------- Labyrinth
def labyrinth():
    n=25; M_=2*n+1; TF=20.; TEND=TF+2.8; CE=18
    def bau_(seed):
        r=random.Random(seed); G=np.zeros((M_,M_),np.uint8); st=[(0,0)]; G[1,1]=1; seen={(0,0)}
        while st:
            x,y=st[-1] if r.random()<.86 else st[r.randrange(len(st))]; nb=[(x+a,y+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=x+a<n and 0<=y+b<n and (x+a,y+b) not in seen]
            if not nb: st.remove((x,y)); continue
            u=r.choice(nb); seen.add(u); G[2*u[1]+1,2*u[0]+1]=1; G[y+u[1]+1,x+u[0]+1]=1; st.append(u)
        D=np.full((M_,M_),-1); D[1,1]=0; Q=deque([(1,1)]); V={}
        while Q:
            a,b=Q.popleft()
            for p,q in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                if G[q,p] and D[q,p]<0: D[q,p]=D[b,a]+1; V[(p,q)]=(a,b); Q.append((p,q))
        return G,D,V
    for s in range(600):
        G,D,V=bau_(s); e=D[M_-2,M_-2]
        if e>.93*D.max() and D.max()>150: break
    print("lab",s,e,D.max()); W_=[(M_-2,M_-2)]
    while W_[-1]!=(1,1): W_.append(V[W_[-1]])
    W_=W_[::-1]; bg=grund((14,40,52),(6,10,20)); off=(SZ-M_*CE)//2; ox,oy=X0-9,Y0-6; PX=lambda a:ox+a*CE+9; PY=lambda b:oy+b*CE+9; dz=D.astype(float); PAL=np.zeros((M_,M_,3),np.uint8)
    for b in range(M_):
        for a in range(M_):
            if D[b,a]>=0: PAL[b,a]=hsv(.52+.48*D[b,a]/e,.75,1)[::-1]
    base=np.zeros((M_,M_,3),np.uint8); base[G>0]=(38,26,20); base[G==0]=(150,120,92); bs=cv2.resize(base,(M_*CE,)*2,interpolation=cv2.INTER_NEAREST); wm=cv2.resize((G==0).astype(np.uint8),(M_*CE,)*2,interpolation=cv2.INTER_NEAREST); er=cv2.erode(wm,np.ones((9,9),np.uint8)); bs[wm>0]=(38,26,20); bs[cv2.dilate(er,np.ones((3,3),np.uint8))>0]=(196,170,140)
    def fr_(t): return -1+(e+1)*(min(1,t/TF))**1.0
    def z(t):
        k=fr_(t); O=bg.copy(); O[oy:oy+M_*CE,ox:ox+M_*CE]=bs; m=(D>=0)&(D<=k); lay=np.zeros((M_,M_,3),np.uint8); lay[m]=PAL[m]; fz=np.clip(1-(k-dz)/9,0,1)*m; lay=np.clip(lay*(.72+.28*fz[...,None])+fz[...,None]*150,0,255).astype(np.uint8)
        if t>TF: lay=(lay*(1-.72*io((t-TF)/.4))).astype(np.uint8)
        im=np.zeros((H,W,3),np.uint8); q=cv2.resize(lay,(M_*CE,)*2,interpolation=cv2.INTER_NEAREST); q[er>0]=0; im[oy:oy+M_*CE,ox:ox+M_*CE]=q
        if t>TF:
            l=int(len(W_)*min(1,(t-TF)/1.1)); P_=np.int32([(PX(a),PY(b)) for a,b in W_[:max(2,l)]]); cv2.polylines(im,[P_],False,(60,212,255),11,cv2.LINE_AA)
        O=glow(O,im,.55,5)
        def f(c):
            if t<TF: titel(c,T2("Findet das Licht","Can the light"),T2("DEN AUSGANG?","FIND THE EXIT?"))
            else: fertig(c,t,TF,T2("GEFUNDEN!","FOUND IT!"),GE,22)
            for a,b,k_ in ((1,1,MI),(M_-2,M_-2,PK)): p=.5+.5*math.sin(t*6); c.new_path(); c.arc(PX(a),PY(b),15+6*p,0,TAU); c.set_line_width(6); col(c,k_); c.stroke()
            panel3(c,T2("FELDER","TILES"),str(int(m.sum())),T2("SACKGASSEN","DEAD ENDS"),str(int(((k-dz>0)&TOT).sum())))
        return kopf(O,f)
    TOT=np.zeros((M_,M_),bool)
    for b in range(1,M_-1):
        for a in range(1,M_-1):
            if G[b,a] and G[b-1,a]+G[b+1,a]+G[b,a-1]+G[b,a+1]==1 and (a,b) not in ((1,1),(M_-2,M_-2)): TOT[b,a]=True
    def ton(S):
        flaeche(S,TEND); x=S.tm(TF); S.put("f",S.flt(S.ns(TF),300,1400)*np.minimum(1,x/.6)*np.minimum(1,(TF-x)/.4),0,.05)
        for d in range(0,e,2): S.put("f",mar(S,PEN[(d//2*5)%8+min(7,d*8//e)],.6),(d+1)/(e+1)*TF,.20)
        for q in np.sort(D[TOT]): S.put("f",S.pop(240),(q+1)/(e+1)*TF,.12)
        schluss(S,TF); [S.put("f",mar(S,PEN[j%16]+12,.5),TF+j*.07,.18) for j in range(16)]
    return bau(TEND,z,(T2("HÄTTEST DU IHN","WOULD YOU HAVE"),T2("GEFUNDEN?","FOUND IT?"),((T2("Sofort","Instantly"),T2("Orientierungsprofi","Born navigator")),(T2("Mit Zeit","In time"),T2("Solide","Solid")),(T2("Niemals","Never"),T2("Google Maps an","Maps on, please"))),T2("Schreib Ja oder Nein!","Comment yes or no!")),ton,[TF])
# ---------------------------------------------------------------- Sortieren
def sortieren():
    n=120; TS=19.5; TEND=TS+3.2; r=random.Random(5); A=list(range(n)); r.shuffle(A); ST=[A[:]]; HI=[(0,0)]
    for g in (57,23,10,4,1):
        for i in range(g,n):
            j=i
            while j>=g and A[j-g]>A[j]: A[j-g],A[j]=A[j],A[j-g]; ST.append(A[:]); HI.append((j-g,j)); j-=g
    print("sort",len(ST)); ST=np.array(ST); K_=len(ST)-1; bg=grund((40,24,64),(10,8,24)); R0,R1=120,425
    def z(t):
        k=int(K_*cl(t/TS)**.93); S_=ST[k]; im,sf,c=leer(); w=TAU/n; sw=(t-TS)/.9*n if t>TS else -9
        for i in range(n):
            v=S_[i]; a=-math.pi/2+i*w; h=hsv(v/n,.78,1); hot=t<TS and i in HI[k]; q=max(0,1-abs(i-sw)/9) if t>TS else 0; L=R0+(R1-R0)*(.18+.82*v/(n-1))+26*q; c.new_path(); c.arc(CX,CY+10,L,a,a+w*.93); c.arc_negative(CX,CY+10,R0,a+w*.93,a); c.close_path(); col(c,WI if hot else tuple(int(lerp(p,255,q)) for p in h)); c.fill()
        sf.flush(); O=glow(bg,im,.42)
        ok=int((S_==np.arange(n)).sum())
        def f(c):
            if t<TS: titel(c,T2("Wann ist der Regenbogen","When is the rainbow"),T2("FERTIG SORTIERT?","SORTED?"))
            else: fertig(c,t,TS,T2("PERFEKT!","PERFECT!"),MI,23)
            text(c,f"{int(100*ok/n)}%",CX,CY+32,64,"Black",WI); panel3(c,T2("SCHRITTE","STEPS"),str(k),T2("ZEIT","TIME"),f"{min(t,TS):.1f} s".replace(".","," if not EN else "."))
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND,v=.035); la=-1
        for k in range(1,K_+1):
            t=TS*(k/K_)**(1/.93)
            if t-la>.028: v=ST[k][HI[k][0]]; f=220*2**(v/n*2.6); x=S.tm(.07); S.put("f",(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.sin(np.pi*x/.07),t,.13); la=t
        for i in range(0,n,2): S.put("f",mar(S,57+int(i/n*31),.5),TS+.9*i/n,.12)
        schluss(S,TS+.95)
    return bau(TEND,z,(T2("WIE BEFRIEDIGEND","HOW SATISFYING"),T2("WAR DAS?","WAS THAT?"),(("10/10",T2("Nochmal!","Again!")),("8–9",T2("Sehr schön","So good")),("5–7",T2("Ganz okay","Okay")),("< 5",T2("Wirklich?!","Really?!"))),T2("Schreib deine Note!","Comment your rating!")),ton,[TS+.95])
# ---------------------------------------------------------------- Steine
def steine():
    GX,GY=11,10; BW_,BH_=66,46; x0=540-GX*BW_/2; y0=Y0+190; BR=15; X1,Y1=X0+SZ,Y0+SZ-10; dt=1/240; VV=lambda t:1250+min(t,14)*85
    def sim(seed):
        r=random.Random(seed); G=np.ones((GY,GX),bool); b=[540.,Y1-60.]; a=r.uniform(-2.2,-.9); v=[math.cos(a),math.sin(a)]; F=[]; Ev=[]; Wa=[]; n=GX*GY; te=None
        for i in range(int(32/dt)):
            t=i*dt; s=VV(t)*dt; hit=False
            for ax in (0,1):
                b[ax]+=v[ax]*s; lo,hi=((X0,X1),(Y0,Y1))[ax]
                if b[ax]<lo+BR or b[ax]>hi-BR:
                    b[ax]=min(max(b[ax],lo+BR),hi-BR); v[ax]=-v[ax]; Wa.append(t); hit=True; continue
                px=b[0]+(math.copysign(BR,v[0]) if ax==0 else 0); py=b[1]+(math.copysign(BR,v[1]) if ax==1 else 0); u,w=int((px-x0)//BW_),int((py-y0)//BH_)
                if 0<=u<GX and 0<=w<GY and G[w,u]: G[w,u]=False; n-=1; Ev.append((t,u,w)); b[ax]-=v[ax]*s; v[ax]=-v[ax]
            if hit and n:
                q=np.argwhere(G); w,u=q[r.randrange(len(q))]; tx,ty=x0+(u+.5)*BW_,y0+(w+.5)*BH_; an=math.atan2(ty-b[1],tx-b[0]); er=.10 if n>6 else .09; o=math.atan2(v[1],v[0]); an+=r.gauss(0,er)
                if (math.cos(an)*v[0]+math.sin(an)*v[1])>-.2: v=[math.cos(an),math.sin(an)]
                if abs(v[1])<.12: v[1]=math.copysign(.12,v[1])
            if i%4==0: F.append((b[0],b[1],n))
            if n==0 and te is None: te=t
            if te is not None and t>te+2.5: return F,Ev,Wa,te
        return None
    for s in range(3000):
        q=sim(s)
        if s<12 and q: print('zeit',round(q[3],1),round(q[1][-1][0]-q[1][-2][0],1))
        if q and 17.5<q[3]<25.5 and .9<q[1][-1][0]-q[1][-2][0]<5: break
    F,Ev,Wa,TF=q; print("steine",s,TF,Ev[-1][0]-Ev[-2][0]); TEND=TF+2.4; bg=grund((22,26,66),(8,8,26)); WEG={(u,w):t for t,u,w in Ev}
    def z(t):
        i=min(len(F)-1,int(t*60)); im,sf,c=leer(); x,y,n=F[i]; 
        for w in range(GY):
            for u in range(GX):
                te=WEG[(u,w)]; h=hsv((u+w)/(GX+GY),.74,1); X,Y=x0+u*BW_,y0+w*BH_
                if te>t: rr(c,X+3,Y+3,BW_-6,BH_-6,9); col(c,h); c.fill(); rr(c,X+8,Y+7,BW_-16,6,3); col(c,WI,.35); c.fill()
                elif t-te<.45:
                    q=t-te; rn=random.Random(u*99+w)
                    for m in range(7): a=rn.uniform(0,TAU); v=rn.uniform(80,340); kreis(c,X+27+math.cos(a)*v*q,Y+19+math.sin(a)*v*q+600*q*q,rn.uniform(4,9)*(1-q/.45),h,1-q/.45)
        for m in range(18,0,-1):
            if i>=m: kreis(c,F[i-m][0],F[i-m][1],BR*(1-m/21),OR,.45*(1-m/19))
        kugel(c,x,y,BR,WI); sf.flush(); O=glow(bg,im,.5)
        def f(c):
            rr(c,X0-5,Y0-5,SZ+10,SZ,18); col(c,WI,.85); c.set_line_width(7); c.stroke()
            if t<TF: titel(c,T2("Trifft er auch","Will it hit"),T2("DEN LETZTEN STEIN?","THE LAST BRICK?"))
            else: fertig(c,t,TF,T2("ALLE WEG!","ALL GONE!"),MI,24)
            panel3(c,T2("STEINE","BRICKS"),str(n),T2("ZEIT","TIME"),f"{min(t,TF):.1f} s".replace(".","," if not EN else "."))
        return kopf(O,f)
    def ton(S):
        flaeche(S,TEND); la=-1
        for k,(t,u,w) in enumerate(Ev):
            if t-la>.03: S.put("f",mar(S,PEN[(GY-1-w+u//5)%16],.6),t,.26); la=t
        [S.put("f",S.pop(210),t,.13) for t in Wa]; schluss(S,TF)
    return bau(TEND,z,(T2("WIE NERVÖS","HOW NERVOUS"),T2("WARST DU?","WERE YOU?"),((T2("Gar nicht","Not at all"),T2("Eiskalt","Ice cold")),(T2("Ein bisschen","A little"),T2("Normal","Normal")),(T2("Sehr","Very"),T2("Verstehe ich","Same here")),(T2("Geschrien","Screamed"),T2("Respekt","Respect"))),T2("Schreib deine Zeit!","Comment your guess!")),ton,[TF])
