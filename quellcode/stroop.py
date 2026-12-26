from lib2 import *
W_=[("ROT",(255,70,85)),("BLAU",(70,150,255)),("GRÜN",(70,235,120)),("GELB",(255,215,50)),("PINK",(255,110,205))]
LV=[(6,1.15),(9,.80),(13,.55)]; NMS=["LANGSAM","SCHNELLER","TURBO"]; CARD=.95; D=[CARD*(i>0)+n*d for i,(n,d) in enumerate(LV)]+[3.8]; ST=cum(D); TOTAL=ST[-1]; N=round(TOTAL*FPS)
rn=random.Random(8); SEQ=[]
for n,_ in LV:
    L=[]
    while len(L)<n:
        a,b=rn.randrange(5),rn.randrange(5)
        if a!=b and (not L or (L[-1][1]!=b and L[-1][0]!=a)): L.append((a,b))
    SEQ.append(L)
SEQ[0][0]=(0,1); PA=[((12,12,30),((60,50,140),(40,70,150),(90,50,130)),(255,255,255))]*3+[P1]
def frame(g):
    T=g/FPS; k,t=segm(ST,T); base,bl,acc=PA[k]; c,sf,im=begin(T,base,bl,acc,"" if k<3 else "?",0)
    if k<3:
        t0=CARD*(k>0); n,d=LV[k]; pop_text(c,"Sag laut die FARBE,",540,300,82,9,(255,255,255),"ExtraBold",maxw=920); pop_text(c,"NICHT das Wort!",540,410,104,9,(255,212,40))
        if t<t0: q=spring(t*2); c.save(); c.translate(540,840); c.scale(max(q,.02),max(q,.02)); text(c,f"LEVEL {k+1}",0,-30,90,"ExtraBold"); text(c,NMS[k],0,120,170,"Black",(255,212,40),maxw=720); c.restore()
        else:
            i=min(int((t-t0)/d+1e-6),n-1); q=(t-t0)-i*d; a,b=SEQ[k][i]; z=1 if (k==0 and i==0) else .6+.4*back(q/.14); s,kc=W_[a][0],W_[b][1]; rr(c,90,600,900,480,70); col(c,(255,255,255),.06); c.fill_preserve(); col(c,(255,255,255),.2); c.set_line_width(4); c.stroke()
            c.save(); c.translate(540,840); c.scale(z,z); c.rotate(.05*math.sin(i*2.3)); font(c,"Black",300); text(c,s,0,100,300,"Black",kc,maxw=800); c.restore(); w=1-q/d; rr(c,240,1010,600,22,11); col(c,(255,255,255),.15); c.fill()
            if w>.04: rr(c,240,1010,600*w,22,11); col(c,(255,255,255),.8); c.fill()
            for j in range(n): col(c,(255,255,255),1 if j<=i else .22); c.new_path(); c.arc(540+(j-(n-1)/2)*44,1160,13 if j==i else 9,0,TAU); c.fill()
        text(c,f"LEVEL {k+1} von 3",540,1290,54,"Black",(255,255,255),.9); pill(c,("Klingt leicht? Warte auf Level 3!","Jetzt wird's schneller!","TURBO! Schaffst du das?")[k],1410,T,1,k!=1)
    else: endcard(c,t,"WIE VIELE","FEHLER?",(("0","Supergehirn"),("1–3","Richtig stark"),("4–8","Ganz normal"),("9+","Neustart, bitte")),"Schreib deine Fehlerzahl!")
    return fin(c,sf,im,D[k]-t,t,k==0,PA[(k+1)%4],base)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise
    S.start(TOTAL); f="f"
    for k,(n,d) in enumerate(LV):
        a=ST[k]+CARD*(k>0)
        if k: put(f,whoosh(.34),ST[k]-.26,.5); put(f,boom(.8),ST[k],.5); put(f,rise(.8),ST[k]+.1,.2)
        for i in range(n):
            put("m",S.kick(),a+i*d,.7); put(f,pop(380+60*(i%4)),a+i*d,.35); put("m",S.flt(S.ns(.15),1100,7000)*np.exp(-S.tm(.15)*24),a+(i+.5)*d,.2); [put("m",S.flt(S.ns(.045),8000,t="high")*np.exp(-S.tm(.045)*80),a+(i+j/4)*d,.08,.3*(-1)**j) for j in range(4)]
            r=(33,29,36,31)[(i//2)%4]; [put("m",S.flt(np.sign(np.sin(2*np.pi*S.hz(r)*S.tm(.12))),600)*np.exp(-S.tm(.12)*9),a+(i+j/4)*d,.17) for j in (1,2,3)]; put("m",ding(S.hz((69,72,76,79)[i%4]),.25,12),a+(i+.5)*d,.12)
    sfx_end(S,ST[3]); S.save("stroop.wav")
