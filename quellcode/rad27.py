import core as K; from core import *; from shell import cta,finish
Q=[("Dein HANDY","im Jahr 2027",["fällt ins Klo","hält den ganzen Tag","hat immer 1 %","überlebt jeden Sturz","braucht ein Display","kriegt einen neuen Akku","lädt nur im Winkel","ist ständig weg","macht die besten Fotos","hat 9.999 Fotos"],(14,8,46),((112,40,255),(255,46,140),(40,90,255)),(255,90,170)),
 ("Dein","GLÜCKSMONAT",["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"],(4,30,28),((0,210,130),(0,130,255),(180,255,70)),(90,255,160)),
 ("Davon hast du","2027 MEHR",["Geld","Schlaf","Urlaub","Energie","Zeit","Glück","offene Tabs","Ladekabel","gute Ideen","Mut"],(44,18,4),((255,140,20),(255,60,60),(255,210,50)),(255,200,60)),
 ("Dein","MOTTO 2027",["Einfach machen!","Erst mal Kaffee.","Neustart hilft immer.","Handy weg, raus!","Ich fang morgen an.","Läuft bei mir.","Weniger scrollen.","Flugmodus an."],(6,16,52),((0,160,255),(90,60,255),(0,230,240)),(80,210,255))]
PAL=[q[3:6] for q in Q]+[((14,10,40),((112,40,255),(0,190,255),(255,70,150)),(255,212,40))]
DU=[4.0,3.5,3.5,3.5,4.0]; ST=np.cumsum([0]+DU); TOTAL=float(ST[-1]); N=round(TOTAL*FPS); HUE=[(255,90,120),(255,170,50),(255,225,70),(100,240,130),(70,220,255),(120,140,255),(210,110,255)]
def frame(g):
    T=g/FPS; k=int(np.searchsorted(ST,T+1e-6,side="right")-1); k=min(k,4); t=T-ST[k]; base,bl,acc=PAL[k]; im=np.zeros((H,W,4),np.uint8); im[...,:3]=bg(base,bl,T,.06)[...,::-1]; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf); dots(c,T,acc,"27")
    if k<4:
        a,b,items=Q[k][:3]; tt=9 if k==0 else t*1.3; pop_text(c,a,540,320,84,tt,(255,255,255),"ExtraBold"); pop_text(c,b,540,440,124,tt-.08,acc,maxw=900)
        f=round(t*FPS); st=f//4; n=len(items); idx=lambda j:(j*7+k*3)%n if math.gcd(7,n)==1 else (j*3+k)%n   # alle 4 Bilder neuer Eintrag, immer lesbar
        cy=840; e=1 if k==0 else spring(t*1.6); c.save(); c.translate(540,cy); c.scale(max(e,.02),max(e,.02))
        # Strahlen
        for i in range(18): aa=i*TAU/18+T*.5; c.new_path(); c.move_to(0,0); c.arc(0,0,640,aa,aa+TAU/36); c.close_path(); col(c,acc,.06); c.fill()
        for d in (-2,2,-1,1,0):
            j=st+d; s=items[idx(j)]; kk=acc; z=(1,.80,.62)[abs(d)]; y=d*205*(1-.10*abs(d)); al=(1,.42,.18)[abs(d)]
            c.save(); c.translate(0,y); c.scale(z,z); rr(c,-450,-112,900,224,64)
            if d==0: glow(c,0,0,560,kk,.35); rr(c,-450,-112,900,224,64); c.set_source(grad(0,-112,0,112,(0,tuple(min(255,int(v*1.1)) for v in kk)),(1,tuple(int(v*.72) for v in kk)))); c.fill_preserve(); col(c,(255,255,255)); c.set_line_width(9); c.stroke(); text(c,s,0,36,104,"Black",(18,10,34),maxw=800)
            else: col(c,(255,255,255),al*.35); c.fill(); text(c,s,0,34,92,"Black",(255,255,255),al,maxw=800)
            c.restore()
        pu=1+.12*math.sin(T*18)
        for s in (-1,1): c.save(); c.translate(s*500,0); c.scale(s*pu,pu); c.new_path(); c.move_to(-52,0); c.line_to(18,-42); c.line_to(18,42); c.close_path(); col(c,(255,255,255)); c.set_line_join(1); c.fill(); c.restore()
        c.restore(); z=1+.04*math.sin(T*10); c.save(); c.translate(540,1370); c.scale(z,z); rr(c,-390,-66,780,132,66); col(c,(255,255,255)); c.fill(); rr(c,-346,-32,20,64,6); col(c,(18,10,34)); c.fill(); rr(c,-314,-32,20,64,6); c.fill(); text(c,"Tippen zum Stoppen!",34,20,58,"Black",(18,10,34),maxw=620); c.restore()
        text(c,f"{k+1} von 4",540,1490,40,"ExtraBold",(255,255,255),.8)
    else:
        pop_text(c,"UND?",540,420,170,t*1.2,(255,255,255)); pop_text(c,"Wie wird dein 2027?",540,560,92,t*1.2-.15,(255,212,40),maxw=900)
        for i,(p,kc) in enumerate(((Q[0][0]+" 2027",PAL[0][2]),("Dein GLÜCKSMONAT",PAL[1][2]),("Davon hast du MEHR",PAL[2][2]),("Dein MOTTO",PAL[3][2]))):
            e=spring((t-.4-i*.18)*1.3); y=650+i*142
            if e>.01: c.save(); c.translate((1-e)*(-900 if i%2 else 900),0); rr(c,130,y,820,118,36); col(c,(255,255,255),.11); c.fill_preserve(); col(c,kc,.9); c.set_line_width(4); c.stroke(); c.new_path(); c.arc(200,y+59,36,0,TAU); col(c,kc); c.fill(); text(c,str(i+1),200,y+76,48,"Black",(14,10,30)); text(c,p,270,y+77,50,"ExtraBold",anchor="l"); c.restore()
        cta(c,t-1.2,"Schreib deine 4 Ergebnisse!")
    return finish(c,sf,im,DU[k]-t,t,k,PAL,5)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,rise,pop
    S.start(TOTAL); f="f"; S.beat(TOTAL,.5,[(36,(60,64,67,72)),(33,(57,60,64,69)),(29,(57,60,65,69)),(31,(55,59,62,67))],lambda t:False,2)
    for k in range(4):
        n=int(DU[k]*15); [put(f,click(1500+500*((j+k)%4)),ST[k]+j/15,.34,.3*(-1)**j) for j in range(n)]; put(f,rise(1.2),ST[k+1]-1.2,.14); put(f,whoosh(.32),ST[k+1]-.26,.5); put(f,boom(.7),ST[k+1],.4); put(f,ding((784,880,988,1175,1568)[k+1],.8,5),ST[k+1],.24)
    a=ST[4]; [put(f,pop(330*2**(j*3/12)),a+.4+j*.18,.4) for j in range(4)]; [put(f,ding(x,1.2,3.5),a+1.22+j*.08,.2) for j,x in enumerate((1047,1319,1568,2093))]; [put(f,click(2500),a+1.5+j*.05,.2) for j in range(20)]; S.save("rad27.wav")
