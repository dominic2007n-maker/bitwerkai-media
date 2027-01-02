from duell import *
def zeig(P,hk,rows,far):
    """P: Liste (Emoji, Zeile1, Zeile2)"""
    HK_=1.9; L=4.25; n=len(P); ST=[HK_+i*L for i in range(n)]; GO=[s+2.75 for s in ST]; TEND=ST[-1]+L; bg=[grund(hsv(far+.11*i,.78,.72),hsv(far+.11*i+.05,.85,.22),540,800) for i in range(n)]
    def z(t):
        i=-1 if t<HK_ else min(n-1,int((t-HK_)/L)); O=bg[max(0,i)].copy(); q=t-ST[i] if i>=0 else 0
        if i>=0 and 0<=t-GO[i]<.22: O=cv2.add(O,np.full_like(O,int(90*(1-(t-GO[i])/.22))))
        def finger(c,r,sp,s,a0=0):
            for j in range(8): a=j*TAU/8+a0+t*sp; c.save(); c.translate(540+math.cos(a)*r,850+math.sin(a)*r); c.rotate(a); emo(c,"👉",0,0,s); c.restore()
        def f(c):
            if i<0:
                otext(c,T2("SPIEL DAS MIT","PLAY THIS WITH"),540,330,84,WI,18); otext(c,hk,540,440,104,GE,22); finger(c,330+14*math.sin(t*10),.8,150); emo(c,"🫵",540,850,270+14*math.sin(t*8)); otext(c,T2("Bei 0 zeigen ALLE","At 0 EVERYONE points"),540,1340,74,WI,16); otext(c,T2("gleichzeitig!","at the same time!"),540,1430,80,GE,18); return
            e,a,b=P[i]; u=spring(q*1.6); otext(c,T2("ZEIG AUF DIE PERSON, DIE …","POINT AT THE ONE WHO …"),540,300,60,WI,14,920); c.save(); c.translate(540,420); c.scale(.7+.3*u,.7+.3*u); otext(c,a,0,0,90,GE,20,960); otext(c,b,0,106,90,GE,20,960); c.restore(); g=t-GO[i]
            if g<0:
                emo(c,e,540,850,330*(.6+.4*u)); r=max(0,min(1,-g/2.4)); X,Y,R=540,1290,104; kreis(c,X,Y,R+16,BK,.8); c.new_path(); c.arc(X,Y,R,-math.pi/2,-math.pi/2+TAU*r); c.set_line_width(18); c.set_line_cap(1); col(c,GE); c.stroke(); v=math.ceil(min(-g,2.4)/.8); p=(min(-g,2.4)/.8)%1; text(c,str(max(1,v)),X,Y+46,128*(1+.18*max(0,p-.75)*4),"Black",WI)
            else:
                y=spring(g*1.8); finger(c,292+20*math.exp(-g*5),.25,128*y); emo(c,e,540,850,250+40*math.exp(-g*6)); c.save(); c.translate(540,1330); c.scale(max(.05,y),max(.05,y)); otext(c,T2("JETZT!","NOW!"),0,0,170,WI,28); c.restore(); parts(c,540,850,g,60,1200,[GE,WI,PK,MI],i+5,1100,1.1,up=300)
            for j in range(n): kreis(c,540+(j-(n-1)/2)*58,1500,13,WI,1 if j<=i else .3)
        return kopf(O,f)
    def ton(S):
        from slib import put,tm,ns,flt,hz,ding,boom,pop,whoosh,rise
        b=.53125; seq=(45,45,48,45,50,48,45,43)
        for k in range(int(TEND/b)):
            x=tm(.3); put("m",np.sin(2*np.pi*(48*x+7*(1-np.exp(-x*32))))*np.exp(-x*11),k*b,.5); put("m",flt(ns(.05),7000,15000)*np.exp(-tm(.05)*70),k*b+b/2,.12); y=tm(.3); m=seq[k%8]; [put("m",flt(np.sign(np.sin(2*np.pi*hz(m-12+a_)*y)),60,700)*np.exp(-y*8),k*b+o*b,.15) for o,a_ in ((0,0),(.5,12),(.75,0))]
            if k%2: put("m",flt(ns(.14),1200,7000)*np.exp(-tm(.14)*24),k*b,.17)
            put("m",mar(S,(69,72,76,74,72,76,79,76)[k%8]),k*b+b/2,.10)
        put("f",boom(.7),.02,.5)
        for i in range(n):
            put("f",whoosh(.3),ST[i]-.15,.45); [put("f",pop(360+90*j),GO[i]-2.4+.8*j,.42) for j in range(3)]; put("f",rise(.8),GO[i]-.8,.16); put("f",boom(.7),GO[i],.6); [put("f",ding(v,1.,4),GO[i]+j*.04,.2) for j,v in enumerate((784,988,1175,1568))]
    return bau(TEND,z,rows,ton,GO)
