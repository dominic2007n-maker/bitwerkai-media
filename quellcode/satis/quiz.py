from fuss import *
GR_=(70,235,150)
# gemeinfreie Melodien (Komponisten lange tot), Beats in Vierteln
ODE=sq("64:1 64:1 65:1 67:1 67:1 65:1 64:1 62:1 60:1 60:1 62:1 64:1 64:1.5 62:.5 62:2")
JB=sq("64:1 64:1 64:2 64:1 64:1 64:2 64:1 67:1 60:1.5 62:.5 64:4")
ELI=sq("76:.5 75:.5 76:.5 75:.5 76:.5 71:.5 74:.5 72:.5 69:1.5 60:.5 64:.5 69:.5 71:1.5 64:.5 68:.5 71:.5 72:1.5 64:.5 76:.5 75:.5 76:.5 75:.5 76:.5 71:.5 74:.5 72:.5 69:2")
WED=sq("60:1 65:1.5 65:.5 65:2 60:1 67:1.5 64:.5 65:2 60:1 65:1.5 69:.5 72:1 69:1 65:1.5 65:.5 64:1 65:.5 67:2.5")
SONGS=[(JB,("Jingle Bells","Jingle Bells"),168,0,lambda b:48),(ODE,("Freude schöner Götterfunken","Ode to Joy"),142,0,lambda b:48 if int(b)%4<2 else 43),(ELI,("Für Elise","Für Elise"),138,0,lambda b:45 if int(b)%4<2 else 40),(WED,("Hochzeitsmarsch","Here Comes the Bride"),128,0,lambda b:41 if int(b)%4<2 else 48)]
PH=6.3; AW=1.25; LV=(("LEICHT","EASY"),("MITTEL","MEDIUM"),("SCHWER","HARD"),("PROFI","PRO")); LCOL=(GR_,BL,GE,PK); ST=[.35+k*(PH+AW) for k in range(4)]; TEND=ST[3]+PH+AW+.15
def quiz():
    bg=[grund(hsv(h,.62,.30),hsv(h+.06,.7,.06),540,900) for h in (.40,.58,.11,.92)]; EV=[]
    for k,(L,n,bpm,tr,ba) in enumerate(SONGS):
        # Stufe 1: nur Rhythmus (0-35%), Stufe 2: dumpf, Stufe 3: voll
        for b,d,m in L:
            t=b*60/bpm
            if t<PH-.1: EV.append((ST[k]+t,min(d*60/bpm,PH-t),m+tr,k,t/PH))
    BAR=27
    def z(t):
        k=max(0,min(3,int((t-ST[0])/(PH+AW)))); q=(t-ST[k]); ans=q>=PH; O=bg[k]; im,sf,c=leer(); u=cl(q/PH); R=250
        en=0; lv=[0]*72
        for T,d,m,kk,p in EV:
            if kk==k and 0<=t-T<.55: e=math.exp(-(t-T)*6); en=max(en,e); i0=int((m-58)/20*72)%72; [lv.__setitem__((i0+j)%72,max(lv[(i0+j)%72],e*math.exp(-j*j/14))) for j in range(-8,9)]
        for i in range(72):
            a=-math.pi/2+i*TAU/72; h=18+150*lv[i]+10*math.sin(t*5+i*.7)**2; kk=hsv((.40,.58,.11,.92)[k]+.10*math.sin(i*TAU/72),.65,1); c.new_path(); c.move_to(540+math.cos(a)*(R+22),880+math.sin(a)*(R+22)); c.line_to(540+math.cos(a)*(R+22+h),880+math.sin(a)*(R+22+h)); c.set_line_cap(1); c.set_line_width(13); col(c,kk,.95); c.stroke()
        # Schallplatte
        kreis(c,540,880,R*(1+.02*en),(24,24,34)); 
        for r in range(110,245,14): c.new_path(); c.arc(540,880,r,0,TAU); col(c,WI,.07); c.set_line_width(2.5); c.stroke()
        for o in (0,math.pi): c.new_path(); c.move_to(540,880); c.arc(540,880,238,t*3.2+o,t*3.2+o+.42); c.close_path(); col(c,WI,.06); c.fill()
        kreis(c,540,880,104,LCOL[k]); sf.flush(); O=glow(O,im,.5)
        if ans and q<PH+.25: O=cv2.add(O,np.full_like(O,int(70*(1-(q-PH)/.25))))
        def f(c):
            L,n,bpm,_,_=SONGS[k]; w=T2(*n)
            otext(c,T2("Erkennst du","Can you name"),540,290,86,WI,20); otext(c,T2("DEN SONG?","THE SONG?"),540,408,122,LCOL[k],24)
            rr(c,390,470,300,70,34); col(c,LCOL[k]); c.fill(); text(c,f"{k+1}/4  {T2(*LV[k])}",540,519,40,"Black",BK,maxw=270)
            if not ans:
                r=max(0,PH-q); text(c,"?" if r>3 else str(max(1,math.ceil(r))),540,880+(44 if r>3 else 44),130*(1+.10*en),"Black",BK)
                s=0 if u<.33 else 1 if u<.66 else 2; tx=(T2("Nur der Rhythmus …","Just the rhythm …"),T2("Jetzt mit Tönen!","Now with notes!"),T2("Letzte Chance!","Last chance!"))[s]; otext(c,tx,540,1305,58,WI,14)
                X,Y,wd=110,1352,860; g=(wd-40)/3
                for j,p in enumerate((3,2,1)):
                    x=X+j*(g+20); rr(c,x,Y,g,96,28); col(c,BK,.75); c.fill(); fu=cl((u-j/3)*3); c.save(); rr(c,x,Y,g,96,28); c.clip(); c.rectangle(x,Y,g*fu,96); col(c,LCOL[k],.85); c.fill(); c.restore(); rr(c,x,Y,g,96,28); col(c,WI,.85 if j==s else .4); c.set_line_width(5); c.stroke(); text(c,T2(f"{p} Punkt{'e' if p>1 else ''}",f"{p} point{'s' if p>1 else ''}"),x+g/2,Y+63,42,"Black",WI)
            else:
                e=spring((q-PH)*1.7); text(c,"♪" if 0 else "!",540,926,130,"Black",BK); c.save(); c.translate(540,1365); c.scale(max(.05,e),max(.05,e)); font(c,"Black",76); ww=min(960,adv(c,w)+90); rr(c,-ww/2,-70,ww,138,46); col(c,GR_); c.fill_preserve(); col(c,BK); c.set_line_width(11); c.stroke(); text(c,w,0,26,76,"Black",(6,40,24),maxw=ww-60); c.restore(); parts(c,540,880,q-PH,46,1000,[LCOL[k],WI,GR_],k+5,1100,1.1,up=350)
        return kopf(O,f)
    def ton(S):
        from slib import put,tm,ns,flt,hz
        def note(m,d,st):
            x=tm(d+.25); f=hz(m)
            if st==0: y=tm(.10); return flt(ns(.10),500,2600)*np.exp(-y*42)*1.1+np.sin(2*np.pi*210*y)*np.exp(-y*40)*.8
            w=sum(np.sin(2*np.pi*f*n*x)*a*np.exp(-x*(1.6+.9*n)) for n,a in ((1,1),(2,.5),(3,.28),(4,.15),(5,.08)))*np.minimum(1,x/.004)*np.minimum(1,(d+.25-x)/.08)
            if st==1: return flt(w,60,max(700,f*1.3))*.95
            return w+.22*flt(np.sign(np.sin(2*np.pi*f*x)),80,3800)*np.exp(-x*3)*np.minimum(1,(d+.25-x)/.08)
        for T,d,m,k,p in EV: st=0 if p<.33 else 1 if p<.66 else 2; put("m",note(m,d,st),T,(.42,.34,.34)[st])
        for k,(L,n,bpm,tr,ba) in enumerate(SONGS):
            s=60/bpm
            for b in range(int(PH/s)+1):
                T=b*s
                if T>PH-.12: break
                x=tm(.26); put("f",np.sin(2*np.pi*(46*x+7*(1-np.exp(-x*32))))*np.exp(-x*12),ST[k]+T,.55 if b%2==0 else .25); put("f",flt(ns(.04),7000,15000)*np.exp(-tm(.04)*80),ST[k]+T+s/2,.11)
                if T/PH>.60: y=tm(s*.8); put("m",np.sin(2*np.pi*hz(ba(b)-12+12)*y)*np.exp(-y*3),ST[k]+T,.22)
            A=ST[k]+PH; [put("f",S.ding(q,1.0,4),A+j*.05,.24) for j,q in enumerate((659,784,1047,1319))]; put("f",S.boom(.5),A,.35); [put("f",S.pop(880),A-3+j,.16) for j in range(3)]; put("f",S.whoosh(.3),A+AW-.22,.35)
    return bau(TEND,z,(T2("WIE VIELE PUNKTE","HOW MANY POINTS"),T2("HAST DU?","DID YOU GET?"),(("12",T2("Musikgenie","Music genius")),("8–11",T2("Richtig stark","Really strong")),("4–7",T2("Nicht schlecht","Not bad")),("0–3",T2("Mehr Musik hören!","Listen more!"))),T2("Schreib deine Punkte!","Comment your points!")),ton,[ST[k]+PH for k in range(4)])
