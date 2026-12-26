from lib2 import *
PRE,RACE,OUT,END=3.0,14.0,2.0,3.7; ST=cum([PRE+RACE+OUT,END]); TOTAL=ST[-1]; N=round(TOTAL*FPS)
CO=[(255,80,95),(70,170,255),(255,205,60),(80,240,140),(200,110,255)]; NM=["ROT","BLAU","GELB","GRÜN","LILA"]
# Kurven: Sieger GRÜN startet schwach und holt spaet auf
r=np.random.default_rng(536); u=np.linspace(0,1,int(RACE*60)+1); PR=[]
for e,f in ((.85,95.5),(1.0,98.2),(.92,91.5),(1.35,100.),(1.08,97.)):
    v=np.interp(u*9,np.arange(10),r.uniform(.15,2.2,10)); v=np.maximum(v,.1)*np.maximum(u,.004)**(e-1); p=np.cumsum(v); PR.append(p/p[-1]*f)
PR=np.array(PR); WIN=3; assert PR[:,-1].argmax()==WIN and (PR[[0,1,2,4]]<99).all()
LEAD=PR.argmax(0); WECHSEL=[i for i in range(60,len(LEAD)) if LEAD[i]!=LEAD[i-1]]
def frame(g):
    T=g/FPS; k,t=segm(ST,T); base,bl,acc=P1; c,sf,im=begin(T,base,bl,acc,"" if k==0 else "?")
    if k==0:
        tr=t-PRE; i=int(cl(tr,0,RACE)*60); i=min(i,len(u)-1); p=PR[:,i] if tr>0 else np.zeros(5); done=tr-RACE
        if tr<0: pop_text(c,"Welcher Akku ist",540,310,84,9,(255,255,255),"ExtraBold"); pop_text(c,"ZUERST VOLL?",540,436,124,9,acc)
        elif done<0:
            L=int(LEAD[i]); s0=max([w for w in WECHSEL if w<=i],default=0); pop_text(c,"In Führung:",540,310,76,9 if tr>.6 else tr*2,(255,255,255),"ExtraBold"); pop_text(c,NM[L],540,440,150,(i-s0)/60*2.2+.02,CO[L])
        else: pop_text(c,NM[WIN]+" GEWINNT!",540,400,140,done*1.8,CO[WIN],maxw=940)
        for j in range(5):
            x=150+j*195; y0,y1=560,1190; lead=tr>.3 and j==(WIN if done>=0 else LEAD[i]); al=.35 if done>.1 and j!=WIN else 1; sh=5*math.sin(T*60+j)*(cl((p[j]-85)/15) if done<0 else 0); c.save(); c.translate(sh,0); c.push_group()
            if lead: glow(c,x,880,330,CO[j],.35)
            rr(c,x-30,y0-30,60,34,10); col(c,(238,242,252)); c.fill(); rr(c,x-76,y0,152,y1-y0,34); col(c,(8,8,22),.8); c.fill_preserve(); col(c,(238,242,252) if not lead else CO[j]); c.set_line_width(9); c.stroke()
            hh=(y1-y0-34)*p[j]/100; c.save(); rr(c,x-60,y0+17,120,y1-y0-34,20); c.clip(); lv=y1-17-hh; c.move_to(x-60,y1); [c.line_to(x-60+q,lv+6*math.sin(q*.06+T*9+j)*(p[j]>1)*(p[j]<99)) for q in range(0,121,10)]; c.line_to(x+60,y1); c.close_path(); c.set_source(grad(0,y0,0,y1,(0,CO[j]),(1,tuple(int(v*.5) for v in CO[j])))); c.fill(); c.restore()
            text(c,f"{int(p[j])}%",x,y0+80 if p[j]<80 else y0+110,44,"Black",(255,255,255),shadow=.6); text(c,NM[j],x,1258,38,"Black",CO[j]); c.pop_group_to_source(); c.paint_with_alpha(al); c.restore()
        if tr<0: n=math.ceil(-tr); fr=1-(-tr-int(-tr)) if tr>-3 else 0; pill(c,"Setz jetzt auf eine Farbe!",1345,T); text(c,str(n),540,1545,120*(1.25-.25*io((t%1)*3)),"Black",(255,255,255),1-.5*(t%1))
        elif done<0:
            m="Los geht's!" if tr<1.5 else "Noch ist alles offen …" if tr<5 else "Einer schläft noch …" if tr<8 else "Da holt jemand auf!" if tr<11.5 else "GLEICH! Wer schafft's?"; pill(c,m,1400,T,1,tr>8)
        else: pill(c,"Hattest du auf Grün gesetzt?",1400,T,spring(done*1.7)); ring(c,150+WIN*195,800,done/.8,700,CO[WIN],24); parts(c,150+WIN*195,620,done,90,1000,[CO[WIN],(255,255,255),acc],5,1100,1.6,up=300)
    else: endcard(c,t,"WER HAT","GEWONNEN?",(("GRÜN","Hellseher!"),("BLAU","So knapp!"),("LILA","Fast"),("Rest","Nächstes Mal")),"Worauf hast du gesetzt?")
    return fin(c,sf,im,ST[k+1]-ST[k]-t,t,k==0,P1,base)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,rise,pop
    S.start(TOTAL); S.beat(TOTAL,.46,CH[2],lambda t:t<PRE-.02 or PRE+RACE-.6<t<PRE+RACE-.01); f="f"
    for j in range(3): put(f,ding(523,.3,12),j,.4); put(f,boom(.3),j,.4)
    put(f,ding(1047,.7,6),PRE,.4); put(f,boom(),PRE,.7)
    for w in WECHSEL: put(f,whoosh(.18),PRE+w/60-.05,.22); put(f,pop(700),PRE+w/60,.25)
    [put(f,click(1500+80*j),PRE+j*.23,.18) for j in range(60)]; put(f,rise(3),PRE+RACE-3,.18); win(S,PRE+RACE); put(f,S.flt(S.ns(1.5),1500,6000)*np.exp(-S.tm(1.5)*2),PRE+RACE,.12); sfx_end(S,ST[1]); S.save("rennen.wav",[PRE+RACE])
