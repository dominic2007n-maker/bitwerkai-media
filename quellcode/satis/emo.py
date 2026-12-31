from satis import *
rs=np.random.default_rng(7)
LI=[(rs.uniform(-60,1140),rs.uniform(980,1980) if i%3 else rs.uniform(700,1200),rs.uniform(18,64),[(255,170,90),(255,210,150),(120,170,255),(255,110,110),(190,150,255)][rs.integers(5)],rs.uniform(.10,.42),rs.uniform(0,6)) for i in range(70)]
def bokeh(t,st=1.):
    im=np.zeros((H//2,W//2,4),np.uint8); s=C.ImageSurface(C.FORMAT_RGB24,W//2,H//2,data=im,stride=W//2*4); c=C.Context(s); c.scale(.5,.5); c.set_operator(C.OPERATOR_ADD)
    for x,y,r,k,a,p in LI:
        X=x+14*math.sin(t*.25+p); A=a*st*(.8+.2*math.sin(t*1.3+p)); kreis(c,X,y,r,k,A); c.new_path(); c.arc(X,y,r,0,TAU); col(c,k,A*.6); c.set_line_width(3); c.stroke()
    s.flush(); return cv2.resize(cv2.GaussianBlur(im[...,:3],(0,0),2.2),(W,H),interpolation=cv2.INTER_LINEAR)
def zeile(c,s,y,a,sz=74,k=WI):
    if a<=0.01: return
    c.push_group(); text(c,s,540,y,sz,"Bold",k,maxw=930); c.pop_group_to_source(); c.paint_with_alpha(a)
def ein(t,a,b,f=.55): return io((t-a)/f)*(1-io((t-b+f)/f))
def herz(c,x,y,s,k,a):
    c.new_path(); c.move_to(x,y+s*.9); c.curve_to(x-s*1.5,y-s*.1,x-s*.8,y-s*1.05,x,y-s*.35); c.curve_to(x+s*.8,y-s*1.05,x+s*1.5,y-s*.1,x,y+s*.9); col(c,k,a); c.fill()
def funken(c,t,B):
    for (tb,x,y,h,R,sd) in B:
        q=t-tb
        if -.9<q<0: yy=lerp(1900,y,1-(q/-.9)**2); kreis(c,x,yy,7,(255,230,190),.8)
        if 0<=q<2.2:
            r=random.Random(sd); f=1-math.exp(-q*3.2); al=(1-q/2.2)**1.4
            for m in range(90):
                a=r.uniform(0,TAU); v=R*math.sqrt(r.uniform(.15,1)); px,py=x+math.cos(a)*v*f,y+math.sin(a)*v*f+70*q*q; kreis(c,px,py,r.uniform(4,8)*(1-.4*q/2.2),hsv(h+r.uniform(-.04,.04),.55,1),al)
def klavier(S,m,t,v=.2,l=3.2):
    x=S.tm(l); f=S.hz(m); w=sum(a*np.sin(2*np.pi*f*n*x*(1+.0004*n*n))*np.exp(-x*(1.1+.75*n)) for n,a in ((1,1),(2,.45),(3,.22),(4,.12),(5,.06))); S.put("m",w*np.minimum(1,x/.004)*np.minimum(1,(l-x)/.3),t,v)
def fertigmachen(TOT,z,ton,hits):
    N=round(TOT*FPS)
    def frame(g):
        t=g/FPS; O=z(t); return O
    def sound(fn): import slib as S; S.start(TOT); ton(S); S.save(fn+".wav",hits)
    return frame,sound,N
def flocken(c,t):
    r=random.Random(4)
    for i in range(80): x=r.uniform(0,W); v=r.uniform(40,130); y=(r.uniform(0,H)+v*t)%H; kreis(c,x+20*math.sin(t*.8+i),y,r.uniform(1.5,4.5),WI,r.uniform(.15,.5))
# ---------- 1: die letzten Sekunden
def uhr():
    TM=8.; TOT=14.; bg=grund((34,28,58),(8,8,20)); B=[(TM+.05,540,560,.10,430,1),(TM+.6,250,420,.93,330,2),(TM+1.1,830,470,.55,340,3),(TM+1.9,480,380,.14,400,4),(TM+2.7,220,560,.75,320,5),(TM+3.2,860,360,.98,330,6),(TM+4.2,540,470,.12,420,7)]
    def z(t):
        nz=t>=TM; O=cv2.add(bg,bokeh(t,.75 if not nz else .95)); im,sf,c=leer(); funken(c,t,B); flocken(c,t); sf.flush(); O=glow(O,im,.8)
        fl=max(0,1-abs(t-TM)/.5) if nz else 0
        if fl: O=cv2.add(O,np.full_like(O,int(70*fl)))
        def f(c):
            s=int(t) if t<TM else 0; q=t%1; H_=f"23:59:{52+int(t)}" if not nz else f"00:00:0{int(t-TM)}"; pu=1+.035*math.exp(-q*9); c.save(); c.translate(540,940); c.scale(pu,pu)
            font(c,"Black",178); x=-sum(max(adv(c,'0'),1) if u!=':' else 58 for u in H_)/2
            for u in H_:
                w=adv(c,'0') if u!=':' else 58; col(c,BK,.35); text(c,u,x+w/2,8,178,"Black",BK); text(c,u,x+w/2,0,178,"Black",WI if not nz else (255,226,160)); x+=w; font(c,"Black",178)
            c.restore(); text(c,"31.12.2026" if not nz else "01.01.2027",540,1050,64,"Bold",(200,204,226) if not nz else (255,226,160))
            zeile(c,T2("Egal, wie schwer","No matter how hard"),560,ein(t,-.5,3.7)); zeile(c,T2("dieses Jahr war …","this year was …"),655,ein(t,-.4,3.7))
            zeile(c,T2("Egal, wie oft du","No matter how often"),560,ein(t,3.8,7.7)); zeile(c,T2("aufgeben wolltest …","you wanted to quit …"),655,ein(t,4.2,7.7))
            if nz: a=io((t-TM-.15)/.6); zeile(c,T2("Du hast es geschafft.","You made it."),610,a,92,WI); b=io((t-TM-2.)/.7); zeile(c,T2("Ich bin stolz auf dich.","I'm proud of you."),1240,b,70,(255,226,160)); herz(c,540,1345,46*(1+.10*max(0,math.sin((t-TM)*5.2))**6),(255,86,110),b)
            marke(c); col(c,BK,max(0,1-t/.25) if t<.25 else 0) ; c.paint() if t<.0 else None
        return kopf(O,f)
    def ton(S):
        P=[(0,(45,57,64,69)),(2,(41,53,60,69)),(4,(48,55,64,67)),(6,(43,55,62,67)),(8,(41,53,60,69,72)),(10,(43,55,62,71,74)),(12,(48,60,64,67,72,76))]
        for t,n in P: [klavier(S,m,t+j*.05,.17 if t<8 else .22) for j,m in enumerate(n)]
        for t,m in ((.5,76),(1,72),(2.5,72),(3,69),(4.5,71),(5,72),(6.5,74),(7,71),(8.5,77),(9,76),(9.5,72),(10.5,79),(11,74),(12.5,84)): klavier(S,m,t,.17)
        for k in range(8): S.put("f",S.flt(S.ns(.05),1800,7000)*np.exp(-S.tm(.05)*110),k,.42)
        x=S.tm(2.6); S.put("f",S.flt(S.ns(2.6),300,2500)*(x/2.6)**3,TM-2.6,.10); S.put("f",S.boom(1.2),TM,.55)
        for b in B: S.put("f",S.boom(.9),b[0],.22); [S.put("f",S.flt(S.ns(.03),2500,9000)*np.exp(-S.tm(.03)*120),b[0]+.25+q*.04+rs.uniform(0,.03),.05) for q in range(22)]
    return fertigmachen(TOT,z,ton,[TM])
# ---------- 2: Wunderkerze
def kerze():
    TOT=17.; TB=13.6; Y0,Y1=700,1330; bg=grund((44,26,34),(8,6,14),540,1000); LN=[(-.7,3.1,("An alle, die dieses Jahr","To everyone who lost"),("jemanden verloren haben.","someone this year.")),(3.2,6.3,("An alle, die nachts geweint","To everyone who cried at night"),("und morgens gelächelt haben.","and smiled in the morning.")),(6.4,9.5,("An alle, die weitergemacht haben,","To everyone who kept going"),("obwohl keiner es gesehen hat.","when nobody noticed."))]
    def z(t):
        u=cl(t/TB); y=lerp(Y0,Y1,u); x=540+3*math.sin(t*2); an=t<TB; hell=1 if an else max(0,1-(t-TB)/.6); O=cv2.add(bg,bokeh(t,.34)); im,sf,c=leer(); c.set_operator(C.OPERATOR_ADD)
        # Stab: verglueht oben, frisch unten
        c.set_line_cap(1); g=C.LinearGradient(0,Y0,0,y); 
        c.set_operator(C.OPERATOR_OVER); st=1 if an else 1-.85*io((t-TB)/.8); c.push_group(); c.new_path(); c.move_to(540,Y0); c.line_to(540,y); c.set_line_width(5); col(c,(96,56,44)); c.stroke(); c.new_path(); c.move_to(540,max(Y0,y-90)); c.line_to(540,y); c.set_line_width(7); col(c,(255,110,40),.75*hell); c.stroke(); c.new_path(); c.move_to(540,y); c.line_to(540,Y1); c.set_line_width(13); col(c,(120,116,124)); c.stroke(); c.new_path(); c.move_to(540,Y1); c.line_to(540,1610); c.set_line_width(5); col(c,(150,150,160)); c.stroke(); c.pop_group_to_source(); c.paint_with_alpha(st); c.set_operator(C.OPERATOR_ADD)
        n0=int(t*620)
        for i in range(max(0,n0-260),n0+1):
            tb=i/620
            if tb>TB: continue
            q=t-tb; r=random.Random(i); L=r.uniform(.12,.42)
            if q>L or q<0: continue
            yb=lerp(Y0,Y1,tb/TB); a=r.uniform(0,TAU); v=r.uniform(260,900); f=1-math.exp(-q*5); d=v*f/5*1.7; X=540+math.cos(a)*d; Y=yb+math.sin(a)*d+240*q*q; d2=max(0,d-26-20*r.random()); al=(1-q/L); k=(255,236,190) if r.random()<.6 else (255,176,84); c.new_path(); c.move_to(540+math.cos(a)*d2,yb+math.sin(a)*d2+200*q*q); c.line_to(X,Y); c.set_line_width(r.uniform(1.6,4)); col(c,k,al); c.stroke()
            if r.random()<.22:
                for m in range(4): e=r.uniform(0,TAU); l=r.uniform(10,34)*al; c.new_path(); c.move_to(X,Y); c.line_to(X+math.cos(e)*l,Y+math.sin(e)*l); c.set_line_width(1.8); col(c,(255,240,210),al); c.stroke()
        fk=(.85+.15*math.sin(t*37)*math.sin(t*23))*hell
        G=C.RadialGradient(540,y,0,540,y,230); [G.add_color_stop_rgba(p,1,.84,.56,a*fk) for p,a in ((0,1),(.07,.85),(.2,.34),(.5,.09),(1,0))]; c.set_source(G); c.arc(540,y,230,0,TAU); c.fill()
        sf.flush(); O=glow(O,im,1.0,8)
        def f(c):
            for a,b,l1,l2 in LN: zeile(c,T2(*l1),440,ein(t,a,b),62); zeile(c,T2(*l2),528,ein(t,a+.25,b),62)
            zeile(c,T2("Ihr seid noch hier.","You're still here."),485,ein(t,9.7,TB+.1),92)
            b=io((t-TB-.1)/.7); zeile(c,T2("2027 gehört euch.","2027 is yours."),900,b,104,(255,226,160)); herz(c,540,1040,54*(1+.10*max(0,math.sin(t*5.2))**6),(255,86,110),b); marke(c)
        return kopf(O,f)
    def ton(S):
        P=[(0,(50,57,62,65)),(1.6,(46,53,62,65)),(3.2,(41,53,60,69)),(4.8,(48,55,64,67)),(6.4,(50,57,62,65)),(8,(46,53,62,70)),(9.7,(41,53,60,69,72)),(11.6,(48,55,64,67,72)),(13.6,(53,57,60,65,69,77))]
        for t,n in P: [klavier(S,m,t+j*.07,.19,3.6) for j,m in enumerate(n)]
        for t,m in ((.8,74),(1.2,77),(2.4,74),(2.8,72),(4,69),(4.4,72),(5.6,76),(6,74),(7.2,77),(7.6,81),(8.8,79),(9.2,77),(10.4,81),(11,84),(12.3,79),(12.8,76),(14.4,81),(15,84)): klavier(S,m,t,.16)
        x=S.tm(TB); S.put("f",S.flt(S.ns(TB),3500,11000)*(.5+.5*np.abs(np.sin(x*61)*np.sin(x*43)))*np.minimum(1,x/.2)*np.minimum(1,(TB-x)/.3),0,.05); S.put("f",S.boom(1.),TB+.05,.25)
    return fertigmachen(TOT,z,ton,[TB])
