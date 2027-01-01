from satis import *
LK,RK,KK=(70,190,255),(255,92,160),(255,206,60)
def sq(s,o=0): # "midi:dauer" Liste
    L=[];b=o
    for w in s.split():
        m,d=(w.split(':')+['.5'])[:2]; d=float(d)
        if m!='-': L.append((b,d,int(m)))
        b+=d
    return L
def sh(L,b,tr=0): return [(x+b,d,m+tr) for x,d,m in L]
BK1=sq("59 61 62 64 66 62 66:1 65 61 65:1 64 60 64:1 59 61 62 64 66 62 66 71 69 66 62 66 69:2"); BK2=sq("66 68 70 71 73 70 73:1 74 70 74:1 73 70 73:1 66 68 70 71 73 70 73:1 74 70 74:1 73:2")
CC=sq("72:2 74 77 76 74 79:1 79:1 79 81 76 77 74:1 74:1 74 77 76 74 72 84 83 81 79 77 76 74")
TM_=sq("71:.25 69:.25 68:.25 69:.25 72:1 74:.25 72:.25 71:.25 72:.25 76:1 77:.25 76:.25 75:.25 76:.25 83:.25 81:.25 80:.25 81:.25 83:.25 81:.25 80:.25 81:.25 84:1 81 84 83 81 79 81 83 81 79 81 83 81 79 78 76:1")
SO=dict(
 berg=dict(n=("In der Halle des Bergkönigs","In the Hall of the Mountain King"),bpm=(104,208),L=sh(BK1,0,12)+sh(BK2,16,12)+sh(BK1,32,24)+[(48,.9,83),(48,.9,90),(50,.9,83),(50,.9,90),(52,2,95),(52,2,90)],ba=lambda b:(35 if b%2<1 else 42) if b<16 or b>=32 else (42 if b%2<1 else 37),h=(.60,.86),ak=lambda b:(59,62,66) if b<16 or b>=32 else (58,61,66)),
 cancan=dict(n=("Can-Can","Can-Can"),bpm=(128,212),L=sh(CC,0)+sh(CC,16)+sh(CC,32,2)+[(48,.5,86),(48.5,.5,81),(49,.5,86),(49.5,.5,81),(50,.9,86),(52,2,86),(52,2,90)],ba=lambda b:((36,43,36,36,43,43,36,43)[int(b%16//2)]-(0 if b%2<1 else 5))+(2 if b>=32 else 0),h=(.90,1.10),ak=lambda b:tuple(m+(2 if b>=32 else 0) for m in ((60,64,67),(59,62,67),(60,64,67),(60,64,67),(59,62,67),(59,62,67),(60,64,69),(59,62,67))[int(b%16//2)])),
 marsch=dict(n=("Türkischer Marsch","Turkish March"),bpm=(100,166),L=sh(TM_,0)+sh(TM_,16)+sh(TM_,32,12)+[(48,.9,88),(49,.5,86),(49.5,.5,88),(50,.9,89),(52,2,93),(52,2,88)],ba=lambda b:((45,40)[int(b%2)] if b%16<9 else (40,35)[int(b%2)]),h=(.42,.60),ak=lambda b:(57,60,64) if b%16<9 else (55,59,64)))
def tapliste():
    T=[(b,'LR'[b%2]) for b in range(16)]
    for q in range(4): T+=[(16+4*q,'L'),(17+4*q,'R'),(18+4*q,'L'),(19+4*q,'K')]
    for q in range(4): T+=[(32+4*q,'L'),(33+4*q,'R'),(34+4*q,'L'),(34.5+4*q,'R'),(35+4*q,'K')]
    return T+[(48,'L'),(50,'R'),(52,'K')]
def sohle(c,x,y,s,re,k,a=1,rand=None):
    """Schuhsohle von oben; re: rechter Fuss"""
    m=1 if re else -1; c.save(); c.translate(x,y); c.scale(s*m,s); c.rotate(.10); c.new_path(); c.move_to(-6,-100); c.curve_to(34,-112,50,-62,44,-18); c.curve_to(40,10,34,20,36,44); c.curve_to(40,92,-34,96,-34,46); c.curve_to(-33,18,-44,6,-46,-26); c.curve_to(-50,-70,-34,-94,-6,-100); c.close_path(); col(c,k,a); c.fill_preserve()
    if rand: col(c,rand,a); c.set_line_width(7); c.stroke()
    c.new_path(); col(c,BK,.28*a); c.set_line_width(7); c.set_line_cap(1)
    for yy,w in ((-72,20),(-52,28),(-32,30),(-12,28)): c.move_to(-w,yy); c.line_to(w,yy-4); c.stroke()
    for yy in (40,58): c.move_to(-20,yy); c.line_to(20,yy); c.stroke()
    c.restore()
def spiel_(key):
    o=SO[key]; b0,b1=o['bpm']; LE=1.62; gr=np.linspace(0,54,54*64+1); bp=b0+(b1-b0)*np.clip(gr/48,0,1)**1.1; ct=LE+np.concatenate([[0],np.cumsum(60/bp[:-1]/64)]); t_=lambda b:float(np.interp(b,gr,ct)); b_=lambda t:float(np.interp(t,ct,gr)) if t>LE else (t-LE)*b0/60
    TP=[(t_(b),a,b) for b,a in tapliste()]; TEND=t_(52)+1.9; LO=1.72; YO,YH=560,1330; bg=grund(hsv(o['h'][0],.62,.26),hsv(o['h'][1],.7,.06),540,1100); L2,L3=t_(16),t_(32)
    SC=lambda u:.34+.66*u**2; PY=lambda u:lerp(YO,YH,(SC(u)-.34)/.66)
    def quad(x0,x1,ua,ub): return [(540+(x0-540)*SC(ua),PY(ua)),(540+(x1-540)*SC(ua),PY(ua)),(540+(x1-540)*SC(ub),PY(ub)),(540+(x0-540)*SC(ub),PY(ub))]
    def poly(c,P_,k,a=1): c.new_path(); [c.line_to(*p) for p in P_]; c.close_path(); col(c,k,a); c.fill()
    def z(t):
        bt=b_(t); pu=math.exp(-(bt%1)*4) if bt>0 else 0; O=bg if pu<.02 else cv2.convertScaleAbs(bg,alpha=1+.55*pu); im,sf,c=leer(); hit={a:max([math.exp(-(t-T)*7) for T,A,_ in TP if A==a and 0<=t-T<.6]+[0]) for a in 'LRK'}
        for x0,x1,a,k in ((95,530,'L',LK),(550,985,'R',RK)): poly(c,quad(x0,x1,0,1.13),k,.07+.20*hit[a]+.10*hit['K'])
        c.set_line_cap(1)
        for x in (85,540,995): c.new_path(); c.move_to(540+(x-540)*SC(0),PY(0)); c.line_to(540+(x-540)*SC(1.13),PY(1.13)); col(c,WI,.55); c.set_line_width(5); c.stroke()
        for n in range(int(bt)-1,int(bt)+9):
            T=t_(n) if n>=0 else LE+n*60/b0; u=1-(T-t)/LO
            if 0<=u<=1.1: c.new_path(); c.move_to(540-455*SC(u),PY(u)); c.line_to(540+455*SC(u),PY(u)); col(c,WI,.13); c.set_line_width(3); c.stroke()
        for T,a,_ in sorted(TP,key=lambda q:-q[0]):
            u=1-(T-t)/LO
            if 0<=u and t<T:
                h=.082; al=min(1,u*5); k=dict(L=LK,R=RK,K=KK)[a]; x0,x1=dict(L=(108,518),R=(562,972),K=(108,972))[a]; ua,ub=max(0,u-h),u+h*.55; poly(c,quad(x0,x1,ua,ub),k,al); Q=quad(x0,x1,ub,ub+.014); poly(c,Q,tuple(int(q*.55) for q in k),al); c.new_path(); q1,q2=quad(x0,x1,ua,ub)[:2]; c.move_to(*q1); c.line_to(*q2); col(c,WI,.8*al); c.set_line_width(4); c.stroke()
        # Trefferlinie
        col(c,WI,.95); c.set_line_width(9); c.new_path(); c.move_to(80,YH); c.line_to(1000,YH); c.stroke()
        for T,a,_ in TP:
            q=t-T
            if 0<=q<.55:
                r=random.Random(int(T*1e3)); xs=dict(L=(313,),R=(767,),K=(313,767))[a]; k=dict(L=LK,R=RK,K=KK)[a]
                for x in xs:
                    c.new_path(); c.arc(x,YH+112,60+420*q,0,TAU); col(c,k,.7*(1-q/.55)); c.set_line_width(10*(1-q/.55)); c.stroke()
                    for m in range(16): an=r.uniform(math.pi*1.08,math.pi*1.92); v=r.uniform(300,900); kreis(c,x+math.cos(an)*v*q,YH+math.sin(an)*v*q+900*q*q,r.uniform(5,11)*(1-q/.55),k,1-q/.55)
        sf.flush(); O=glow(O,im,.5,6)
        def f(c):
            for T,a,_ in TP: # Symbole auf Kacheln
                u=1-(T-t)/LO
                if .12<=u and t<T:
                    s=SC(u); y=PY(u-.018); al=min(1,(u-.12)*6)
                    if a=='K': text(c,T2("KLATSCH!","CLAP!"),540,y+26*s,84*s,"Black",(70,44,0),al) if 0 else text(c,T2("KLATSCH!","CLAP!"),540,y+26*s,84*s,"Black",(70,44,0))
                    else: c.save(); c.translate(540+((313 if a=='L' else 767)-540)*s,y); c.scale(1,.72); sohle(c,0,0,.60*s+.10,a=='R',(10,26,60) if a=='L' else (74,8,40),al); c.restore()
            for a,x,k in (('L',313,LK),('R',767,RK)): e=max(hit[a],hit['K']*.0); sohle(c,x,YH+122,1.02-.14*e,a=='R',tuple(int(lerp(p*.35+20,p,e)) for p in k),1,WI)
            if hit['K']>.05: text(c,T2("KLATSCH!","CLAP!"),540,YH+140,92*(1+.25*hit['K']),"Black",KK)
            text(c,T2("LINKS","LEFT"),313,YH+262,34,"ExtraBold",LK); text(c,T2("RECHTS","RIGHT"),767,YH+262,34,"ExtraBold",RK)
            lv=1 if t<L2-.9 else 2 if t<L3-.9 else 3; tl=t-(0 if lv==1 else L2-.9 if lv==2 else L3-.9)
            if lv==1: otext(c,T2("Spiel mit deinen","Play this with"),540,278,80,WI,20); otext(c,T2("FÜSSEN!","YOUR FEET!"),540,418,116*(1+.05*pu),GE,24)
            else: q=max(.05,spring(tl*1.7)); c.save(); c.translate(540,345); c.scale(q,q); otext(c,f"LEVEL {lv}",0,-45,84,WI,20); otext(c,(T2("JETZT KLATSCHEN!","NOW CLAP!") if lv==2 else T2("TURBO!","TURBO!")),0,68,104,KK if lv==2 else PK,24,940); c.restore()
            bm=int(round(float(np.interp(max(0,bt),gr,bp)))); otext(c,f"{T2(*o['n'])}",540,505,40,WI,10,860); rr(c,830,560,170,100,26); col(c,BK,.7); c.fill_preserve(); col(c,WI,.7); c.set_line_width(4); c.stroke(); text(c,"TEMPO",915,594,24,"ExtraBold",(205,205,222)); text(c,str(bm),915,645,48,"Black",GE if bm<150 else PK)
        return kopf(O,f)
    def ton(S):
        from slib import put,tm,ns,flt,hz
        def lead(m,d,lv):
            x=tm(d+.10); f=hz(m); w=sum(np.sign(np.sin(2*np.pi*f*q*x+p))*.16 for q,p in ((1,0),(1.006,1),(.994,2))); w=flt(w,60,2600+1500*lv); w=w+.45*np.sin(2*np.pi*f*x)*np.exp(-x*3)+.18*np.sin(2*np.pi*2*f*x)*np.exp(-x*8); return w*np.minimum(1,x/.004)*np.exp(-x*2.2)*np.minimum(1,(d+.10-x)/.06)
        for b,d,m in o['L']: d_=max(.09,(t_(min(54,b+d))-t_(b))*.92); put("m",lead(m,d_,0 if b<16 else 1 if b<32 else 2),t_(b),.30 if b<48 else .26)
        def kick(v): x=tm(.30); return (np.sin(2*np.pi*(46*x+30*(1-np.exp(-x*32))/8*1.9))*np.exp(-x*11)+flt(ns(.30),1500,6000)*np.exp(-x*260)*.35)*v
        for q in range(3): put("f",S.pop(520 if q<2 else 780),LE-(3-q)*60/b0 if LE-(3-q)*60/b0>.02 else .02,.3)
        for b in range(48):
            T=t_(b); lv=b//16; dd=t_(b+.5)-T; put("f",kick(1),T,(.55,.72,.80)[lv]); x=tm(dd*.9); f=hz(o['ba'](b)); bs=flt(np.sign(np.sin(2*np.pi*f*x)),30,420+260*lv)*np.exp(-x*3)*np.minimum(1,x/.004)*np.minimum(1,(dd*.9-x)/.02); put("m",bs,T+(dd if lv else 0),.26); 
            if lv==0: put("m",bs,T+dd,.14)
            xx=tm(dd*.8); ak=sum(np.sin(2*np.pi*hz(m)*xx)+.3*np.sin(4*np.pi*hz(m)*xx) for m in o['ak'](b)); put("m",ak*np.exp(-xx*9)*np.minimum(1,xx/.004),T+dd,.07+.02*lv)
            put("f",flt(ns(.05),7000,15000)*np.exp(-tm(.05)*70),T+dd,.16)
            if lv: [put("f",flt(ns(.03),8000,15000)*np.exp(-tm(.03)*120),t_(b+q),.07) for q in (.25,.75)]
            if b%2 and lv: put("f",flt(ns(.14),1200,7000)*np.exp(-tm(.14)*26),T,.20)
        for T,a,b in TP:
            if a=='K': [put("f",flt(ns(.13),900,6500)*np.exp(-tm(.13)*34),T+d,.34) for d in (0,.012,.024)]
            else: x=tm(.10); put("f",np.sin(2*np.pi*(150 if a=='L' else 200)*x)*np.exp(-x*40),T,.35)
        for b in (48,50,52): put("f",kick(1),t_(b),.85); put("f",flt(ns(1.4),3000,12000)*np.exp(-tm(1.4)*3),t_(b),.13); [put("m",lead(m-12,.5 if b<52 else 1.5,1),t_(b),.13) for m in o['ak'](0)]
        for X in (L2,L3): put("f",S.rise(1.1),X-1.15,.2)
    return bau(TEND,z,(T2("WIE WEIT","HOW FAR"),T2("BIST DU GEKOMMEN?","DID YOU GET?"),(("LEVEL 1",T2("Aufgewärmt","Warmed up")),("LEVEL 2",T2("Rhythmus im Blut","Got rhythm")),("LEVEL 3",T2("Füße aus Stahl","Feet of steel")),(T2("Alles!","All of it!"),T2("Tanzprofi!","Dance pro!"))),T2("Schreib dein Level!","Comment your level!")),ton,[t_(52)])
