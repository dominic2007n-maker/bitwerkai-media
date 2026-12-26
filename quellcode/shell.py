import core as K; from core import *
# Level: (Zeigen, Tausche, Dauer je Tausch, Raten, Zeigen Loesung)
LV=[(1.0,4,.40,1.6,1.0),(.8,7,.25,1.6,1.0),(.8,12,.16,1.9,1.1)]; NMS=["LEICHT","MITTEL","UNMÖGLICH?"]
PAL=[((8,22,46),((0,150,255),(0,230,190),(90,70,255)),(70,220,255)),((36,18,4),((255,150,20),(255,70,60),(255,210,50)),(255,190,50)),((38,4,30),((255,30,110),(130,40,255),(255,90,40)),(255,80,140)),((14,10,40),((112,40,255),(0,190,255),(255,70,150)),(255,212,40))]
ST=[0]; [ST.append(ST[-1]+a+n*d+g+z) for a,n,d,g,z in LV]; END=4.0; TOTAL=round(ST[-1]+END,3); N=round(TOTAL*FPS)
XS=(230,540,850); rn=random.Random(21); SW=[]; START=[1,0,2]; ANS=[]
for i,(a,n,d,g,z) in enumerate(LV):
    L=[]; last=None
    for _ in range(n):
        p=rn.choice([q for q in ((0,1),(1,2),(0,2)) if q!=last]); L.append(p); last=p
    SW.append(L); pos=START[i]
    for p in L: pos=p[1] if pos==p[0] else p[0] if pos==p[1] else pos
    ANS.append(pos)
def cup(c,acc):
    c.new_path(); c.move_to(-92,-250); c.line_to(92,-250); c.line_to(132,0); c.line_to(-132,0); c.close_path(); c.set_line_join(1); c.set_source(grad(-132,0,132,0,(0,(150,52,16)),(.32,(255,160,80)),(.6,(240,96,30)),(1,(130,40,14)))); c.fill()
    rr(c,-100,-268,200,34,17); c.set_source(grad(-100,0,100,0,(0,(190,80,30)),(.35,(255,205,150)),(1,(150,56,20)))); c.fill(); rr(c,-142,-26,284,36,18); c.set_source(grad(-142,0,142,0,(0,(170,64,22)),(.3,(255,190,120)),(1,(130,42,14)))); c.fill(); bolt(c,0,-138,96,(255,250,240),.95)
def batt(c,t):
    glow(c,0,-90,210,(70,255,140),.6); rr(c,-26,-196,52,26,9); col(c,(235,240,250)); c.fill(); rr(c,-62,-176,124,172,26); col(c,(10,30,22)); c.fill_preserve(); col(c,(240,246,255)); c.set_line_width(9); c.stroke(); rr(c,-46,-160,92,140,14); c.set_source(grad(0,-160,0,-20,(0,(120,255,170)),(1,(20,170,90)))); c.fill(); bolt(c,0,-92,74,(255,255,255))
FL=1080
def frame(g):
    T=g/FPS; k=sum(T+1e-6>=s for s in ST[1:]); t=T-ST[k]; base,bl,acc=PAL[k]; im=np.zeros((H,W,4),np.uint8); im[...,:3]=bg(base,bl,T,.05)[...,::-1]; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf); dots(c,T,acc,str(k+1) if k<3 else "?")
    if k<3:
        a,n,d,gu,z=LV[k]; D=a+n*d+gu+z; tg=t-a-n*d; tr=tg-gu
        if k==0 and t<a+.2: pop_text(c,"Behalte den Akku",540,320,92,9,(255,255,255),"Black"); pop_text(c,"im Auge!",540,440,128,9,acc)
        elif tg<0: pop_text(c,f"LEVEL {k+1}",540,320,80,t if k else 9,(255,255,255),"ExtraBold"); pop_text(c,NMS[k],540,440,128,t-.08 if k else 9,acc)
        elif tr<0: pop_text(c,"Wo ist er?",540,320,96,tg*1.4,(255,255,255)); pop_text(c,"1, 2 oder 3?",540,440,120,tg*1.4-.1,acc)
        else: pop_text(c,"Hattest du's?",540,320,92,tr*1.6,(255,255,255)); pop_text(c,f"Becher {ANS[k]+1}!",540,440,128,tr*1.6-.05,(70,255,140))
        # Tisch
        c.save(); c.translate(540,FL+30); c.scale(1,.24); g_=C.RadialGradient(0,0,60,0,0,640); g_.add_color_stop_rgba(0,*[v/255 for v in acc],.55); g_.add_color_stop_rgba(1,*[v/255 for v in acc],0); c.set_source(g_); c.arc(0,0,640,0,TAU); c.fill(); c.restore()
        order=[0,1,2]; P={i:(XS[i],0,1.,0) for i in range(3)}; m=(t-a)/d+1e-6
        for j in range(n):
            u=cl(m-j); 
            if u<=0: break
            p,q=SW[k][j]; i0,i1=order.index(p),order.index(q); e=io(u); s=math.sin(math.pi*e)
            far=abs(p-q); P[i0]=(lerp(XS[p],XS[q],e),46*s,1+.10*s,1); P[i1]=(lerp(XS[q],XS[p],e),-60*s,1-.12*s,-1)
            if u>=1: order[i0],order[i1]=q,p; P[i0]=(XS[q],0,1.,0); P[i1]=(XS[p],0,1.,0)
        ak=START[k]; sq={i:1. for i in range(3)}; lift={i:0. for i in range(3)}
        if t<a: lift[ak]=1-io((t-a+.42)/.26) if (k==0 or t>.28) else io((t-.04)/.24)
        if tr>=0:
            for i in range(3):
                if order[i]==ANS[k]: lift[i]=back(tr/.26,1.2)
                else: lift[i]=.0+back((tr-.45)/.25)*.55 if tr>.45 else 0
        assert t<a+n*d or order[ak]==ANS[k]
        for i in sorted(P,key=lambda i:P[i][3]):
            x,dy,s,_=P[i]; L=lift[i]; soft(c,x,FL+dy+8,160*s*(1-.35*L),24,.6)
            if i==ak and L>.02: c.save(); c.translate(x,FL+dy); b=1+.05*math.sin(T*10); c.scale(b,b); batt(c,T); c.restore()
            c.save(); wob=.05*math.sin(tg*22+i)*(0<=tg<gu)*math.exp(-tg*2); c.translate(x,FL+dy-L*250); c.rotate(L*.16*(1 if i!=2 else -1)+wob); c.scale(s,s); cup(c,acc); c.restore()
            if 0<=tg: c.new_path(); q=back(tg/.2); c.arc(x,FL+100,46*q,0,TAU); ok=tr>=0 and i==ak; col(c,(70,255,140) if ok else (255,255,255),1 if tr<0 or ok else .3); c.fill(); text(c,str(order[i]+1),x,FL+120,58*max(q,.05),"Black",(14,10,34))
        if tr>0: X=XS[ANS[k]]; ring(c,X,FL-90,tr/.7,460,(70,255,140),22); parts(c,X,FL-140,tr,50,820,[(70,255,140),(255,255,255),acc],k+3,1400,.95,up=300)
        # Fortschritt / Ratezeit
        y=1330; rr(c,140,y,800,30,15); col(c,(255,255,255),.15); c.fill(); v=1-tg/gu if 0<=tg<gu else (0 if tg>=gu else 1); 
        if v>.02: rr(c,140,y,max(30,800*v),30,15); col(c,acc if v>.35 or tg<0 else (255,70,90)); c.fill()
        lab="Akku merken" if t<a else "Nicht blinzeln!" if tg<0 else "Leg dich fest!" if tr<0 else ("Weiter geht's schneller" if k<2 else "Respekt, wenn ja!"); text(c,lab,540,y+92,44,"ExtraBold",(255,255,255),.85)
    else:
        D=END; pop_text(c,"WIE VIELE",540,360,112,t*1.2,(255,255,255)); pop_text(c,"RICHTIG?",540,500,150,t*1.2-.1,(70,255,140))
        for i,(p,q,kc) in enumerate((("3/3","Adlerauge",(80,255,150)),("2/3","Richtig gut",(60,200,255)),("1/3","Glückstreffer",(255,190,50)),("0/3","Nochmal schauen!",(255,70,110)))):
            e=spring((t-.45-i*.2)*1.3); y=590+i*152
            if e<=.01: continue
            c.save(); c.translate((1-e)*(-900 if i%2 else 900),0); rr(c,110,y,860,128,36); col(c,(255,255,255),.11); c.fill_preserve(); col(c,kc,.9); c.set_line_width(4); c.stroke(); rr(c,128,y+16,210,96,26); col(c,kc); c.fill(); text(c,p,233,y+88,64,"Black",(14,10,30)); text(c,q,376,y+83,54,"ExtraBold",anchor="l"); c.restore()
        cta(c,t-1.4,"Schreib dein Ergebnis!")
    return finish(c,sf,im,D-t,t,k,PAL,4)
def cta(c,t,s):
    q=spring(t*1.3)
    if q>.01: c.save(); c.translate(540,1300); z=q*(1+.03*math.sin(t*9)); c.scale(z,z); rr(c,-430,-62,860,124,62); col(c,(255,212,40)); c.fill(); text(c,s,0,22,60,"Black",(24,12,40),maxw=780); c.restore()
    q=io((t-.4)/.4)
    if q>0: c.save(); c.translate(0,(1-q)*60); rr(c,150,1406,780,122,32); col(c,(10,10,18),.8*q); c.fill_preserve(); col(c,(255,122,26),q); c.set_line_width(4); c.stroke(); text(c,"Meine 3D-Druck-Modelle:",540,1454,31,"SemiBold",(215,218,228),q); text(c,"cults3d.com/@schichtwerkdsgn",540,1502,41,"ExtraBold",(255,150,60),q); c.restore()
def finish(c,sf,im,left,t,k,pal,n):
    text(c,"BITWERK",518,150,32,"Black",(255,255,255),.75); font(c,"Black",32); w1=adv(c,"BITWERK"); text(c,"AI",518+w1/2+3,150,32,"Black",(255,150,60),.95,"l")
    if left<.22:
        q=1-left/.22; nb=pal[(k+1)%n]
        for i,kk in enumerate((nb[2],nb[1][0],nb[0])): c.new_path(); c.arc(540,870,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
    if t<.08 and k: col(c,pal[k][0],1-t/.08); c.paint()
    sf.flush(); o=im[...,:3].copy(); q=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(120,120,120,0)); q=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),7),.55,cv2.GaussianBlur(q,(0,0),24),.65,0); return cv2.add(o,cv2.resize(q,(W,H)))
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,rise,pop,flt,ns,tm
    S.start(TOTAL); f="f"; G=[(ST[i]+LV[i][0]+LV[i][1]*LV[i][2],LV[i][3]) for i in range(3)]; S.beat(TOTAL,.46,[(33,(57,60,64,69)),(33,(57,60,64,69)),(29,(53,57,60,65)),(28,(52,56,59,64))],lambda t:any(a<t<a+g for a,g in G),1)
    for i,(a,n,d,g,z) in enumerate(LV):
        s=ST[i]; 
        if i: put(f,whoosh(.34),s-.26,.5); put(f,boom(.7),s,.35)
        put(f,ding(1319,.6,7),s+(.02 if i==0 else .2),.25); put(f,click(700),s+a-.16,.9)
        for j in range(n): put(f,whoosh(max(.12,d*.95)),s+a+j*d,.42,.5*(-1)**j); put(f,click(900),s+a+(j+1)*d,.45)
        q=s+a+n*d
        for j in range(int(g/.4)): put(f,click(2100),q+.05+j*.4,.8); put(f,ding(440+60*j,.25,16),q+.05+j*.4,.22)
        put(f,rise(g*.9),q+g*.1,.14); [put(f,ding(x,.9,5),q+g+j*.07,.25) for j,x in enumerate((784,988,1175,1568))]; put(f,boom(.8),q+g,.6); put(f,whoosh(.2),q+g+.42,.3)
    a=ST[3]; put(f,whoosh(.34),a-.26,.5); [put(f,pop(330*2**(j*3/12)),a+.45+j*.2,.42) for j in range(4)]; put(f,ding(1047,.9,5),a+1.42,.26); put(f,ding(1568,.9,5),a+1.5,.2); S.save("shell.wav",[a+g for a,g in G])
