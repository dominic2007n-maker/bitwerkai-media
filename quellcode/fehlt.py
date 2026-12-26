from lib2 import *; import find as F
LV=[(4,2,2.4,2.4),(6,3,2.8,2.8),(9,3,3.2,3.4)]; HID,RV=.7,1.35; D=[a+HID+b+RV for _,_,a,b in LV]+[3.8]; ST=cum(D); TOTAL=ST[-1]; N=round(TOTAL*FPS); PA=[P5,P4,P3,P1]
NAM=["AKKU","HANDY","WLAN","USB","UHR","BLITZ","LAMPE","SCHLOSS","KOPFHÖRER"]; TC=[(20,60,50),(40,36,120),(120,30,80),(120,70,10),(20,80,120),(110,90,0),(90,40,130),(130,40,40),(20,90,70)]
def ic(c,i):
    if i<5: F.icon(c,i,False); return
    w=(255,255,255); col(c,w); c.set_line_cap(1); c.set_line_join(1)
    if i==5: bolt(c,0,0,.85,(255,225,60))
    elif i==6: c.new_path(); c.arc(0,-.10,.27,0,TAU); col(c,(255,225,90)); c.fill(); rr(c,-.12,.17,.24,.09,.03); col(c,w); c.fill(); rr(c,-.10,.28,.20,.08,.03); c.fill()
    elif i==7: c.set_line_width(.08); c.new_path(); c.arc(0,-.08,.17,TAU/2,TAU); c.stroke(); rr(c,-.28,-.08,.56,.44,.08); col(c,(255,190,60)); c.fill(); col(c,(60,30,10)); c.new_path(); c.arc(0,.10,.06,0,TAU); c.fill(); c.rectangle(-.025,.12,.05,.13); c.fill()
    else: c.set_line_width(.08); c.new_path(); c.arc(0,.05,.31,TAU/2,TAU); c.stroke(); [ (rr(c,x,.02,.16,.32,.06),col(c,(90,220,255)),c.fill()) for x in (-.40,.24) ]
R_=random.Random(4); SET=[[0,2,5,7],[1,3,4,6,8,0],[0,1,2,3,4,5,6,7,8]]; MIS=[5,6,3]; ORD=[]
for k in range(3): o=SET[k][:]; R_.shuffle(o); ORD.append(o)
def frame(g):
    T=g/FPS; k,t=segm(ST,T); base,bl,acc=PA[k]; c,sf,im=begin(T,base,bl,acc,"" if k<3 else "?")
    if k<3:
        n,co,a,b=LV[k]; ro=-(-n//co); t2=t-a-HID; tr=t2-b
        if t<a: pop_text(c,"Merk dir",540,310,90,9 if k==0 else t*1.5,(255,255,255),"ExtraBold"); pop_text(c,"ALLE SYMBOLE!",540,436,118,9 if k==0 else t*1.5-.08,acc)
        elif tr<0: pop_text(c,"Eins ist weg:",540,310,84,(t-a)*1.5,(255,255,255),"ExtraBold"); pop_text(c,"WAS FEHLT?",540,436,134,(t-a)*1.5-.08,acc)
        else: pop_text(c,"Es war:",540,310,84,tr*2,(255,255,255),"ExtraBold"); pop_text(c,NAM[MIS[k]]+"!",540,440,140,tr*2-.05,(80,255,150),maxw=900)
        cs=(330,290,250)[k]; ox=540-cs*(co-1)/2; oy=880-cs*(ro-1)/2; cur=SET[k] if t<a+HID/2 else ORD[k]; fl=1 if t<a else abs(math.cos(math.pi*io((t-a)/HID))) if t2<0 else 1; back_=a<t<a+HID and .0<(t-a)/HID and False
        for j,s in enumerate(cur):
            x,y=ox+(j%co)*cs,oy+(j//co)*cs; mis=t>=a+HID/2 and s==MIS[k]; e=1 if k==0 or t>1 else spring((t-.03*j)*2); c.save(); c.translate(x,y); c.scale(max(.02,e*fl),max(.02,e)); w=cs*.86
            if mis and tr>0: glow(c,0,0,cs,(80,255,150),.6)
            rr(c,-w/2,-w/2,w,w,w*.2); col(c,TC[s] if not mis or tr>0 else (255,255,255),1 if not mis or tr>0 else .08); c.fill_preserve(); col(c,(80,255,150) if mis and tr>0 else (255,255,255),.9 if mis else .35); c.set_line_width(10 if mis and tr>0 else 5)
            if mis and tr<=0: c.set_dash([20,16])
            c.stroke(); c.set_dash([])
            if mis and tr<=0: text(c,"?",0,w*.18,w*.52,"Black",(255,255,255),.6+.4*math.sin(T*10))
            else: z=w*.78*(1+.25*(1-expo(tr/.4)) if mis else 1); c.scale(z,z); ic(c,s)
            c.restore()
            if mis and tr>0: ring(c,x,y,tr/.7,520,(80,255,150),22); parts(c,x,y,tr,50,850,[(80,255,150),(255,255,255),acc],k+3,1300,1.,up=250)
        v=1-t/a if t<a else 1-t2/b if 0<=t2<b else 0; rr(c,140,1318,800,32,16); col(c,(255,255,255),.15); c.fill()
        if v>.03: rr(c,140,1318,max(32,800*v),32,16); col(c,acc if v>.3 else (255,70,90)); c.fill()
        text(c,f"LEVEL {k+1}: {('4','6','9')[k]} SYMBOLE",540,1406,46,"Black"); m=(("Level 3 hat 9 Symbole!","Gleich werden's mehr!"),("Bleib dran!","Jetzt kommen 9 Symbole!"),("Letztes Level!","Respekt, wenn ja!"))[k][tr>0]; pill(c,m,1500,T,1 if tr<0 else spring(tr*1.7),tr>0 or k!=1)
    else: endcard(c,t,"WIE GUT IST","DEIN GEDÄCHTNIS?",(("3/3","Elefant"),("2/3","Richtig stark"),("1/3","Geht so"),("0/3","Speicher voll")),"Schreib dein Ergebnis!")
    return fin(c,sf,im,D[k]-t,t,k==0,PA[(k+1)%4],base)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise
    S.start(TOTAL); f="f"; H_=[ST[k]+LV[k][2]+HID+LV[k][3] for k in range(3)]; S.beat(TOTAL,.5,CH[3],lambda t:any(h-.5<t<h-.01 for h in H_),2)
    for k,(n,co,a,b) in enumerate(LV):
        s=ST[k]
        if k: put(f,whoosh(.34),s-.26,.5); put(f,boom(.7),s,.35)
        [put(f,pop(320+45*j),s+.03*j+.02,.25) for j in range(n)]; put(f,whoosh(.35),s+a,.5); put(f,boom(.3),s+a+HID*.5,.4); q=s+a+HID; [put(f,click(1700),q+j*.35,.6) for j in range(int(b/.35))]; put(f,rise(1),q+b-1,.16); win(S,q+b,k)
    sfx_end(S,ST[3]); S.save("fehlt.wav",H_)
