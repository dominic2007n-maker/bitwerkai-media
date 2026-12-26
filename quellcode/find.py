from core import *; from shell import cta,finish
# Spalten, Reihen, Suchzeit, Aufloesung
LV=[(4,3,2.6,"Akku fast leer!"),(5,4,3.0,"Kamera falsch rum!"),(6,5,3.4,"Ein Bogen fehlt!"),(7,6,3.8,"Gespiegelt!"),(9,7,4.4,"Uhr geht anders!")]; RV=1.1
DIFF=["LEICHT","MITTEL","SCHWER","SEHR SCHWER","EXTREM"]
TEASE=[("Es wird immer schwerer!","Gleich wird's schwerer!"),("Schaffst du Level 5?","Das nächste ist fieser!"),("Bleib dran!","Jetzt wird's richtig schwer!"),("Nur noch eins danach!","Letztes Level: EXTREM!"),("Letztes Level! Richtig fies!","Respekt, wenn ja!")]
ODD=[6,13,8,30,41]
PAL=[((6,26,30),((0,210,140),(0,120,255),(120,255,100)),(80,255,160)),((14,8,48),((90,60,255),(0,170,255),(255,70,170)),(120,190,255)),((40,6,32),((255,40,130),(130,50,255),(255,110,60)),(255,110,170)),((42,18,4),((255,140,20),(255,60,60),(255,210,50)),(255,195,60)),((6,14,50),((0,150,255),(0,230,220),(110,60,255)),(80,225,255)),((14,10,40),((112,40,255),(0,190,255),(255,70,150)),(255,212,40))]
END=3.9; ST=[0]; [ST.append(ST[-1]+l[2]+RV) for l in LV]; TOTAL=ST[-1]+END; N=round(TOTAL*FPS); DU=[l[2]+RV for l in LV]+[END]
def icon(c,k,odd):
    """Zelle 1x1, Mitte 0/0"""
    if k==0:
        g=(255,70,80) if odd else (80,255,150); rr(c,-.10,-.42,.20,.09,.03); col(c,(240,245,255)); c.fill(); rr(c,-.23,-.35,.46,.74,.10); col(c,(6,16,22)); c.fill_preserve(); col(c,(240,245,255)); c.set_line_width(.045); c.stroke(); h=.15 if odd else .60; rr(c,-.165,.325-h,.33,h,.045); col(c,g); c.fill()
    elif k==1:
        rr(c,-.22,-.42,.44,.84,.09); c.set_source(grad(-.22,-.42,.22,.42,(0,(150,170,255)),(1,(86,84,220)))); c.fill(); s=1 if odd else -1; rr(c,s*.09-.085,-.36,.17,.25,.05); col(c,(30,26,90)); c.fill()
        for y in (-.29,-.18): c.new_path(); c.arc(s*.09,y,.05,0,TAU); col(c,(225,235,255)); c.fill(); c.arc(s*.09,y,.026,0,TAU); col(c,(16,14,50)); c.fill()
        c.new_path(); c.arc(0,.12,.05,0,TAU); col(c,(220,225,255),.8); c.fill()
    elif k==2:
        col(c,(255,255,255)); c.set_line_width(.075); c.set_line_cap(1)
        for i,r in enumerate((.17,.33,.49)):
            if odd and i==1: continue
            c.new_path(); c.arc(0,.28,r,-TAU*.25-.78,-TAU*.25+.78); c.stroke()
        c.new_path(); c.arc(0,.27,.062,0,TAU); c.fill()
    elif k==3:
        if odd: c.scale(-1,1)
        col(c,(255,255,255)); c.set_line_width(.055); c.set_line_cap(1); c.set_line_join(1); c.new_path(); c.arc(0,.33,.075,0,TAU); c.fill(); c.move_to(0,.33); c.line_to(0,-.30); c.move_to(0,.18); c.line_to(-.20,.02); c.line_to(-.20,-.10); c.move_to(0,.06); c.line_to(.20,-.10); c.line_to(.20,-.18); c.stroke(); c.new_path(); c.arc(-.20,-.12,.062,0,TAU); c.fill(); c.rectangle(.142,-.29,.116,.116); c.fill(); c.move_to(-.09,-.28); c.line_to(.09,-.28); c.line_to(0,-.43); c.close_path(); c.fill()
    else:
        c.new_path(); c.arc(0,0,.38,0,TAU); col(c,(240,248,255)); c.fill(); col(c,(20,40,90)); c.set_line_cap(1); m=TAU*(20/60 if odd else 10/60)-TAU/4; h=TAU*10.17/12-TAU/4; c.set_line_width(.06); c.move_to(0,0); c.line_to(.17*math.cos(h),.17*math.sin(h)); c.stroke(); c.set_line_width(.045); c.move_to(0,0); c.line_to(.27*math.cos(m),.27*math.sin(m)); c.stroke(); c.new_path(); c.arc(0,0,.045,0,TAU); col(c,(255,80,90)); c.fill()
X0,X1,Y0,Y1=90,990,530,1240
def frame(g):
    T=g/FPS; k=sum(T+1e-6>=s for s in ST[1:]); t=T-ST[k]; base,bl,acc=PAL[k]; im=np.zeros((H,W,4),np.uint8); im[...,:3]=bg(base,bl,T,.03)[...,::-1]; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf)
    if k<5:
        dots(c,T,acc,""); co,ro,S,ans=LV[k]; tr=t-S
        if tr<0: pop_text(c,"Finde den",540,310,84,9 if k==0 else t*1.4,(255,255,255),"ExtraBold"); pop_text(c,"FEHLER!",540,440,150,9 if k==0 else t*1.4-.08,acc)
        else: pop_text(c,"Gefunden?",540,310,84,tr*1.8,(255,255,255),"ExtraBold"); pop_text(c,ans,540,435,112,tr*1.8-.05,(80,255,150),maxw=930)
        cs=min((X1-X0)/co,(Y1-Y0)/ro); ox=540-cs*(co-1)/2; oy=(Y0+Y1)/2-cs*(ro-1)/2; rr(c,ox-cs/2-22,oy-cs/2-22,cs*co+44,cs*ro+44,54); col(c,(255,255,255),.07); c.fill_preserve(); col(c,(255,255,255),.20); c.set_line_width(3); c.stroke()
        for q in [i for i in range(co*ro) if i!=ODD[k]]+[ODD[k]]:
            i,j=q%co,q//co; x,y=ox+i*cs,oy+j*cs; o=q==ODD[k]; e=1 if k==0 else spring((t-.02-(i+j)*.018)*2.2)
            if e<.01: continue
            z=cs*(1.02,1.02,.92,.98,1.16)[k]*e*(1+.035*math.sin(T*7-(i+j)*.55)); al=1
            if tr>0: z*=(1+.30*back(tr/.22)*(1+.08*math.sin(tr*16))) if o else 1; al=1 if o else 1-.82*io(tr/.18)
            if o and tr>0: glow(c,x,y,cs*1.7,acc,.75); c.save(); c.translate(x,y); rr(c,-cs*.68,-cs*.68,cs*1.36,cs*1.36,cs*.3); col(c,base); c.fill_preserve(); col(c,(80,255,150)); c.set_line_width(9); c.stroke(); c.restore()
            c.save(); c.translate(x,y)
            if al<1: c.push_group()
            c.scale(z,z); icon(c,k,o)
            if al<1: c.pop_group_to_source(); c.paint_with_alpha(al)
            c.restore()
            if o and tr>0: ring(c,x,y,tr/.7,520,(80,255,150),22); parts(c,x,y,tr,44,820,[(80,255,150),(255,255,255),acc],k+2,1300,.95,up=250)
        y=1318; v=1-t/S if tr<0 else 0; w=.05*math.sin(t*40)*(v<.3)*(v>0); rr(c,140,y,800,34,17); col(c,(255,255,255),.15); c.fill()
        if v>.03: rr(c,140,y,max(34,800*v),34,17); col(c,acc if v>.3 else (255,70,90)); c.fill()
        text(c,f"LEVEL {k+1}:",140,y+92,46,"Black",(255,255,255),anchor="l"); wd=adv(c,f"LEVEL {k+1}: "); text(c,DIFF[k],140+wd+8,y+92,46,"Black",acc,anchor="l")
        m=TEASE[k][0 if tr<0 else 1]; q=1 if (k==0 and tr<0) else spring(((t if tr<0 else tr)-.05)*1.7)
        if q>.01:
            z=q*(1+.025*math.sin(T*9)); c.save(); c.translate(540,1496); c.scale(z,z); font(c,"Black",48); w_=min(900,adv(c,m)+90); rr(c,-w_/2,-50,w_,100,50); col(c,(255,212,40) if tr>=0 or k in(0,4) else (255,255,255),1 if tr>=0 or k in(0,4) else .16); c.fill(); text(c,m,0,17,48,"Black",(24,12,40) if tr>=0 or k in(0,4) else (255,255,255),maxw=w_-70); c.restore()
        for i in range(5): L=54 if i==k else 18; X=940-sum(68 if m==k else 32 for m in range(i,5))+14; rr(c,X,y+66,L,18,9); col(c,acc if i<=k else (255,255,255),1 if i<=k else .25); c.fill()
    else:
        dots(c,T,acc,"?"); pop_text(c,"WIE WEIT",540,370,118,t*1.3,(255,255,255)); pop_text(c,"KAMST DU?",540,500,138,t*1.3-.1,(80,255,150))
        for i,(p,q,kc) in enumerate((("Level 5","Falkenblick",(80,255,150)),("Level 4","Richtig stark",(60,200,255)),("Level 2–3","Solide",(255,190,50)),("Level 1","Brille putzen!",(255,70,110)))):
            e=spring((t-.4-i*.18)*1.35); y=585+i*152
            if e>.01: c.save(); c.translate((1-e)*(-900 if i%2 else 900),0); rr(c,110,y,860,128,36); col(c,(255,255,255),.11); c.fill_preserve(); col(c,kc,.9); c.set_line_width(4); c.stroke(); rr(c,128,y+16,300,96,26); col(c,kc); c.fill(); text(c,p,278,y+82,52,"Black",(14,10,30),maxw=270); text(c,q,466,y+83,54,"ExtraBold",anchor="l"); c.restore()
        cta(c,t-1.25,"Schreib dein Level!")
    return finish(c,sf,im,DU[k]-t,t,k,PAL,6)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,rise,pop,tm
    S.start(TOTAL); f="f"; R_=[(ST[i]+LV[i][2]) for i in range(5)]; S.beat(TOTAL,.48,[(28,(59,64,67,71)),(36,(60,64,67,72)),(31,(59,62,67,71)),(33,(57,60,64,69))],lambda t:any(r-.42<t<r-.01 for r in R_))
    for k in range(5):
        a,L=ST[k],LV[k][2]
        if k: put(f,whoosh(.34),a-.26,.5); put(f,boom(.7),a,.35); n=LV[k][0]+LV[k][1]; [put(f,pop(300+45*j),a+.03+j*.026,.14) for j in range(n)]
        t=0
        while t<L-.05: p=t/L; put(f,click(1500 if p<.7 else 2300),a+t,.5 if p<.7 else .8); put(f,ding(620 if p<.7 else 930,.10,40),a+t,.12); t+=.5 if p<.45 else .25 if p<.8 else .125
        put(f,rise(.8),a+L-.8,.17); [put(f,ding(x*2**(k/12),1.0,4.5),a+L+j*.065,.24) for j,x in enumerate((784,988,1175,1568))]; put(f,boom(.9),a+L,.65)
    a=ST[5]; put(f,whoosh(.34),a-.26,.5); put(f,boom(.7),a,.35); [put(f,pop(330*2**(j*3/12)),a+.4+j*.18,.42) for j in range(4)]; put(f,ding(1047,.9,5),a+1.27,.26); put(f,ding(1568,.9,5),a+1.35,.2); S.save("find.wav",R_)
