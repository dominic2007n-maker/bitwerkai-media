import stopp2 as Z; from st import *; import st
def tcar(c,a,b,L=300,Wd=136):
    """Draufsicht, Mitte 0,0, faehrt nach rechts"""
    for X in (-L*.3,L*.3): [box(c,X-32,s*Wd*.5-9,64,18,6,(20,20,28),(10,10,16)) for s in (-1,1)]
    box(c,-L/2,-Wd/2,L,Wd,46,a,b); rr(c,-L*.30,-Wd*.38,L*.56,Wd*.76,28); col(c,(22,28,48)); c.fill(); rr(c,-L*.20,-Wd*.34,L*.32,Wd*.68,20); c.set_source(grad(0,-Wd/2,0,Wd/2,(0,a),(1,b))); c.fill(); [ (rr(c,L*.5-20,s*Wd*.33-13,18,26,8),col(c,(255,250,210)),c.fill(),rr(c,-L*.5+2,s*Wd*.33-13,14,26,6),col(c,(255,50,60)),c.fill()) for s in (-1,1)]
def d1(c,t,o):
    box(c,70,520,940,690,40,(54,58,80),(36,39,58)); 
    for i in range(4): line(c,((160+i*0,0),(160,0)),WH,1,0)
    for x in (330,750): line(c,((x,740),(x,990)),WH,10)
    for y in (740,990): [line(c,((x,y),(x+34,y)),WH,10,.9) for x in range(350,740,62)]
    text(c,"P",540,935,200,"Black",(90,170,255),.35)
    for y,a,b in ((615,(140,150,180),(80,88,116)),(1112,(150,235,170),(40,140,90))):
        c.save(); c.translate(540,y); tcar(c,a,b); c.restore()
    x=540+(o*165 if o<=0 else o*430); x=min(x,872) ; soft(c,x,880,190,90,.4); c.save(); c.translate(x,865); tcar(c,(255,110,70),(200,40,40)); c.restore(); box(c,1020,740,40,250,10,(255,200,60),(200,130,20))
    if o>.62: q=back((o-.62)/.12); c.save(); c.translate(860,700); c.scale(q,q); text(c,"RUMMS!",-60,0,90,"Black",(255,225,70),shadow=.5); c.restore()
    win(c,o,540,865,(120,200,255),30)
def d2(c,t,o):
    glow(c,540,850,480,(80,255,130) if o>=0 else (255,60,60),.3); box(c,505,1080,70,160,8,(110,116,144),(60,64,86)); box(c,370,520,340,600,80,(48,52,74),(22,24,38)); s=0 if o<-.95 else 1 if o<-1e-6 else 2
    for i,k in enumerate(((255,60,60),(255,205,50),(70,255,130))):
        on=(i==0 and s<2) or (i==1 and s==1) or (i==2 and s==2); y=625+i*195; 
        if on: glow(c,540,y,170,k,.75)
        ball(c,540,y,78,tuple(min(255,v+70) for v in k) if on else tuple(int(v*.28) for v in k),k if on else tuple(int(v*.16) for v in k)); c.new_path(); c.arc(540,y-8,92,TAU*.52,TAU*.98); col(c,(14,15,26)); c.set_line_width(16); c.stroke()
    n=max(0,-o); r=1-n/3; c.set_line_width(20); c.set_line_cap(1); [ (c.new_path(),c.arc(x,820,86,0,TAU),col(c,WH,.14),c.stroke(),c.new_path(),c.arc(x,820,86,-TAU/4,-TAU/4+TAU*max(.001,min(1,r))),col(c,(80,255,150) if o>=0 else (255,205,70)),c.stroke()) for x in (205,) ]; text(c,f"{n:.1f}".replace(".",","),205,842,62,"Black")
    if o>=0: q=back(o/.2); c.save(); c.translate(880,820); c.scale(max(.01,q),max(.01,q)); text(c,"LOS!",0,24,96,"Black",(80,255,150),shadow=.4); c.restore()
    win(c,o,540,1015,(80,255,150),50)
def d3(c,t,o):
    fl=1205; floor(c,fl)
    for y in (1130,): 
        box(c,-60,y,1200,12,4,(200,205,225),(120,126,150)); box(c,-60,y+42,1200,14,4,(220,225,240),(130,136,160)); [box(c,x,y+10,30,54,4,(110,80,60),(70,50,40)) for x in range(-40,1140,66)]
    if o>.12:
        X=1100-(o-.12)*2600
        for i in range(5): x=X+i*640; box(c,x,850,620,270,50 if i==0 else 20,(250,251,255),(170,176,200)); box(c,x,985,620,34,4,(240,50,60),(200,30,44)); [box(c,x+70+j*106,890,82,74,12,(40,60,110),(20,30,64)) for j in range(5)]
    an=-1.25*(cl(-o/2.2)**1.1) if o<=0 else -.05*math.exp(-o*6)*abs(math.sin(o*18)); bl=int(t*4)%2
    for x in (170,): box(c,x-26,820,52,390,12,(225,230,245),(130,136,160))
    c.save(); c.translate(170,960); c.rotate(an); box(c,-110,-30,80,60,10,(80,86,112),(44,48,66)); 
    for i in range(9): c.rectangle(i*88,-18,88,36); col(c,(240,50,60) if i%2 else WH); c.fill()
    c.restore(); disc(c,170,960,30,(60,64,88)); box(c,905,985,34,225,10,(225,230,245),(130,136,160))
    c.save(); c.translate(170,700); [ (c.save(),c.rotate(s*.62),box(c,-120,-16,240,32,8,WH,(210,214,230)),box(c,-120,-16,60,32,8,(240,50,60),(200,30,40)),box(c,60,-16,60,32,8,(240,50,60),(200,30,40)),c.restore()) for s in (-1,1)]; c.restore()
    for i,x in enumerate((110,230)): on=(bl==i) or o>=0; k=(255,50,50); glow(c,x,830,90,k,.8 if on else 0); disc(c,x,830,30,k if on else (90,20,30))
    if o>=0 or True: soft(c,922,978,60,12,.3)
    win(c,o,922,960,(255,215,90),40)
def d4(c,t,o):
    v=100000+(o*1.05 if o<=0 else o*1.6); done=0<=o<.03 or abs(o)<=.0175; k=(90,255,160) if done else WH; glow(c,540,860,520,(120,200,255),.25); box(c,90,620,900,480,70,(46,50,74),(18,20,34)); c.new_path(); c.arc(540,1130,470,TAU*.58,TAU*.92); col(c,WH,.12); c.set_line_width(18); c.stroke(); text(c,"KILOMETERSTAND",540,712,42,"ExtraBold",(170,180,210))
    w=126; x0=540-3*w
    for i in range(6):
        p=10**(5-i); f=max(0.,(v+1e-7)%p-(p-1)) if p>1 else (v+1e-7)%1; d=int((v+1e-7)//p)%10; X=x0+i*w; rr(c,X+4,770,w-8,190,16); c.set_source(grad(0,770,0,960,(0,(8,9,16)),(.5,(40,44,62)),(1,(8,9,16)))); c.fill(); c.save(); rr(c,X+4,770,w-8,190,16); c.clip()
        for j in (0,1): text(c,str((d+j)%10),X+w/2,770+148+(j-f)*180,150,"Black",k)
        c.set_source(grad(0,770,0,960,(0,(0,0,0,.65)),(.35,(0,0,0,0)),(.65,(0,0,0,0)),(1,(0,0,0,.65)))); c.paint(); c.restore()
    text(c,"km",540,1050,52,"Black",(170,180,210)); win(c,o,540,860,(120,220,255),60)
def d5(c,t,o):
    wy=1130; c.rectangle(-60,wy,1200,150); c.set_source(grad(0,wy,0,1280,(0,(40,130,230)),(1,(10,40,110)))); c.fill()
    for j in range(3): line(c,[(x,wy+18+j*36+7*math.sin(x*.02+t*3+j)) for x in range(-40,1121,20)],WH,4,.25)
    dk=930; a=.95*cl(-o/3)**.9 if o<=0 else 0; 
    for s in (-1,1): X=540+s*330; box(c,X-60 if s<0 else X-60,dk-150,120,430,14,(210,214,235),(110,116,146)); poly(c,((X-76,dk-150),(X+76,dk-150),(X,dk-260)),(240,70,80))
    [box(c,x,dk,260,40,6,(90,96,124),(50,54,76)) for x in (-60,880)]
    cx=-1e9 if o<=0 else -200+o*1500
    c.save(); c.translate(0,dk-20); 
    if o<=0: c.translate(110-20*cl(-o),0)
    else: c.translate(110+max(0,o-.1)*1250,0)
    c.scale(.44,.44); c.scale(-1,1); Z.car(c,t,brake=o<0,spin=-max(0,o-.1)*20); c.restore()
    for s in (-1,1):
        c.save(); c.translate(540+s*330,dk); c.scale(-s,1); c.rotate(-a); box(c,0,-2,330,42,6,(120,128,164),(64,70,98)); [line(c,((20+i*62,40),(51+i*62,6)),(170,178,210),5) for i in range(5)]; [line(c,((x,-2),(x,-44)),(235,238,250),5) for x in range(20,331,62)]; line(c,((20,-44),(328,-44)),(235,238,250),6); c.restore()
    win(c,o,540,dk,(255,215,90),50)
make([("STOPP genau","IN der Parklücke",1,(130,210,255),d1),("STOPP, wenn die","Ampel GRÜN wird",3,(130,255,150),d2),("STOPP, wenn die","Schranke ZU ist",4,(255,150,170),d3),("STOPP bei genau","100.000 km",5,(130,205,255),d4),("STOPP, wenn die","Brücke UNTEN ist",0,(255,205,100),d5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("strasse",3,1)
