from lib2 import *
QD,PD=3.0,2.0; D=[QD+PD]*4+[3.8]; ST=cum(D); TOTAL=ST[-1]; N=round(TOTAL*FPS); PA=[P5,P3,((20,20,26),((40,40,50),)*3,(255,212,40)),P4,P1]
QU=[("Welche Linie","IST LÄNGER?","GLEICH LANG!"),("Welcher Kreis","IST GRÖSSER?","GLEICH GROSS!"),("Welches Quadrat","IST HELLER?","GLEICH HELL!"),("Sind die Linien","SCHIEF?","ALLE GERADE!")]
def i1(c,t,p):
    q=io(p/.5)
    for j,(y,s) in enumerate(((720,1),(1010,-1))):
        x0,x1=290,790; col(c,(255,255,255)); c.set_line_width(16); c.set_line_cap(1); c.move_to(x0,y); c.line_to(x1,y); c.stroke(); col(c,(80,215,255),1-q*.8)
        for x,d in ((x0,1),(x1,-1)): dx=d*s*78; c.move_to(x+dx,y-70); c.line_to(x,y); c.line_to(x+dx,y+70); c.stroke()
        text(c,"AB"[j],130,y+22,62,"Black",(255,212,40))
    if p>0: col(c,(80,255,150)); c.set_line_width(7); c.set_dash([22,16]); [ (c.move_to(x,600),c.line_to(x,600+530*q),c.stroke()) for x in (290,790) ]; c.set_dash([])
def i2(c,t,p):
    q=io(p/.5); m=io((p-.5)/.6)
    for j,(x,R2,n,r2) in enumerate(((345,188,6,84),(815,104,8,30))):
        X=lerp(x,540,m); a=1-q
        if a>.01:
            for i in range(n): an=i*TAU/n; c.new_path(); c.arc(x+math.cos(an)*R2,880+math.sin(an)*R2,r2,0,TAU); col(c,(130,150,215),a); c.fill()
        c.new_path(); c.arc(X,880,66,0,TAU); col(c,(255,130,40) if j==0 or m<.99 else (255,130,40)); c.fill()
        if p<.5: text(c,"AB"[j],x,1215,62,"Black",(255,212,40))
    if m>.9: c.new_path(); c.arc(540,880,66,0,TAU); col(c,(80,255,150)); c.set_line_width(9); c.stroke()
def i3(c,t,p):
    q=io(p/.6); x0,x1=110,970
    if q<1: c.push_group(); c.rectangle(x0,620,x1-x0,520); c.set_source(grad(x0,0,x1,0,(0,(8,8,10)),(1,(250,250,250)))); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(1-q)
    for x in (230,690): c.rectangle(x,800,160,160); col(c,(118,118,118)); c.fill()
    if p>.5: c.rectangle(230,800,620*io((p-.5)/.5),160); col(c,(118,118,118)); c.fill()
    if p<=0: text(c,"A",310,1090,62,"Black",(255,212,40)); text(c,"B",770,1090,62,"Black",(20,20,30))
def i4(c,t,p):
    q=io(p/.6); s=96; n=7
    for j in range(n):
        y=560+j*(s+8); sh=(0,28,56,28)[j%4]
        c.save(); c.rectangle(90,y,900,s); c.clip(); col(c,(240,240,245),1-q*.85); c.paint()
        for i in range(-1,7): c.rectangle(90+sh+i*2*s,y,s,s); col(c,(14,12,20),1-q*.85); c.fill()
        c.restore()
    for j in range(n+1): y=560+j*(s+8)-8; c.rectangle(90,y,900,8); col(c,(80,255,150) if q>.5 else (128,128,132)); c.fill()
DRW=[i1,i2,i3,i4]
def frame(g):
    T=g/FPS; k,t=segm(ST,T); base,bl,acc=PA[k]; c,sf,im=begin(T,base,bl,acc,"" if k<4 else "?",0)
    if k<4:
        p=t-QD; a,b,z=QU[k]
        if p<0: pop_text(c,a,540,310,84,9 if k==0 else t*1.5,(255,255,255),"ExtraBold"); pop_text(c,b,540,440,130,9 if k==0 else t*1.5-.08,acc,maxw=920)
        else: pop_text(c,"Reingelegt!",540,310,84,p*2,(255,255,255),"ExtraBold"); pop_text(c,z,540,440,130,p*2-.05,(80,255,150),maxw=930)
        DRW[k](c,t,max(0,p)); v=max(0,-p/QD); rr(c,140,1330,800,30,15); col(c,(255,255,255),.15); c.fill()
        if v>.03: rr(c,140,1330,max(30,800*v),30,15); col(c,acc if v>.3 else (255,70,90)); c.fill()
        text(c,f"TÄUSCHUNG {k+1} von 4",540,1420,46,"Black"); m=(("Dein Auge lügt dich an!","Warte auf Nr. 4!"),("A oder B?","Glaubst du nicht? Pausier!"),("A oder B?","Die letzte ist die fieseste!"),("Schau genau hin!","Lineal dranhalten!"))[k][p>0]; pill(c,m,1512,T,1 if p<0 else spring(p*1.7),p>0 or k in(0,3))
    else: endcard(c,t,"WIE OFT BIST DU","REINGEFALLEN?",(("0×","Glaub ich dir nicht!"),("1–2×","Starke Augen"),("3×","Ganz normal"),("4×","Willkommen im Club")),"Schreib's in die Kommentare!")
    return fin(c,sf,im,D[k]-t,t,k==0,PA[(k+1)%5],base,bloom=k!=2)
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise
    S.start(TOTAL); f="f"; H_=[ST[k]+QD for k in range(4)]; S.beat(TOTAL,.5,CH[1],lambda t:any(h-.5<t<h-.01 for h in H_),1)
    for k in range(4):
        if k: put(f,whoosh(.34),ST[k]-.26,.5); put(f,boom(.7),ST[k],.35)
        [put(f,click(1700),ST[k]+j*.5,.6) for j in range(6)]; put(f,rise(1),H_[k]-1,.17); win(S,H_[k],k*2); put(f,whoosh(.5),H_[k]+.1,.35)
    sfx_end(S,ST[4]); S.save("illus.wav",H_)
