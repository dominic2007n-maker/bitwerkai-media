from st import *; import st
def t1(c,t,o):
    fl=1195; floor(c,fl); q=.5+.5*math.sin(t*8); c.save(); c.translate(540,fl-4); c.scale(1,.2); disc(c,0,0,250,(255,190,50)); disc(c,0,0,222,(30,34,54)); c.restore(); c.save(); c.translate(540,fl-4); c.scale(1,.3); text(c,"H",0,60,170,"Black",(255,190,50)); c.restore()
    h=430*cl(-o/3)**1.15 if o<=0 else 0; x=540+90*math.sin(t*2.1)*cl(-o/2.4); y=fl-14-h; an=.14*math.cos(t*2.1)*cl(-o/2.4); 
    if o<0: c.set_source(grad(0,y,0,fl,(0,(120,220,255,.30)),(1,(120,220,255,.05)))); c.new_path(); [c.line_to(*p) for p in ((x-20,y-60),(x+20,y-60),(x+150,fl),(x-150,fl))]; c.close_path(); c.fill()
    b=.08*math.exp(-max(o,0)*7)*math.cos(o*24) if o>0 else 0; sp=1 if o<.0 else max(0,1-o*1.4)
    c.save(); c.translate(x,y); c.rotate(an); c.scale(1.25*(1+b),1.25*(1-b)); [line(c,((s*60,-60),(s*100,0)),(200,206,226),10) for s in (-1,1)]; line(c,((-215,-112),(215,-112)),(90,96,126),20); box(c,-92,-142,184,90,38,(250,251,255),(165,170,196)); disc(c,0,-74,24,(20,24,40)); disc(c,-6,-80,8,(120,210,255))
    for s in (-1,1): box(c,s*215-16,-150,32,46,8,(90,96,126),(50,54,76)); w=130*(abs(math.cos(t*47*sp+s))*.35+.65 if sp>0 else 1); oval(c,s*215,-154,w,9); col(c,WH,.55); c.fill(); disc(c,s*215,-122,7,(80,255,150) if s>0 else (255,70,80))
    c.restore(); win(c,o,540,fl-20,(120,225,255),50,900,200)
def t2(c,t,o):
    v=42+(o*17 if o<=0 else o*30); k=(90,255,160) if abs(o)<=.0175 or o>0 else (255,205,80); box(c,130,500,820,720,60,(98,106,140),(46,50,74)); box(c,170,540,740,640,40,(70,76,106),(38,42,62)); [disc(c,x,y,15,(150,158,190)) for x in (205,875) for y in (575,1145)]; cx,cy=540,900; disc(c,cx,cy,262,(24,26,42)); ball(c,cx,cy,238,(210,215,235),(96,102,132)); a0=-v/100*TAU
    for i in range(100): a=a0+i/100*TAU-TAU/4; big=i%10==0; r1=196 if big else 214; line(c,((cx+r1*math.cos(a),cy+r1*math.sin(a)),(cx+230*math.cos(a),cy+230*math.sin(a))),(24,26,42),6 if big else 3)
    for i in range(0,100,10): a=a0+i/100*TAU; c.save(); c.translate(cx,cy); c.rotate(a); text(c,str(i),0,-152,36,"Black",(24,26,42)); c.restore()
    c.save(); c.translate(cx,cy); c.rotate(a0); ball(c,0,0,104,(120,128,164),(40,44,66)); [ (c.rotate(TAU/3),box(c,-14,-132,28,80,12,(235,238,250),(140,146,172))) for _ in range(3)]; c.restore(); poly(c,((cx-24,618),(cx+24,618),(cx,664)),(255,70,80)); rr(c,cx-110,520-6,220,92,20); col(c,(8,12,16)); c.fill(); text(c,f"{int(v+.5)}",cx,588,80,"Black",k)
    for i in range(3): y=780+i*120; e=back((o-.05-i*.06)/.15) if o>.05 else 0; box(c,905+(-60*0)-70*e*0,y-20,70+0,40,10,(225,230,245),(130,136,160)) if o<.05 else box(c,945-60*e,y-20,70,40,10,(225,230,245),(130,136,160))
    win(c,o,cx,cy,k,60)
_PIC=None
def pic():
    global _PIC
    if _PIC is None:
        s=C.ImageSurface(C.FORMAT_RGB24,720,640); c=C.Context(s); c.set_source(grad(0,0,0,640,(0,(90,60,190)),(.5,(255,110,130)),(1,(255,200,120)))); c.paint(); glow(c,500,230,200,(255,240,170),.8); disc(c,500,230,66,(255,248,205))
        for q,h,k in ((0,310,(130,70,160)),(1,230,(86,44,124)),(2,150,(44,24,80))): poly(c,[(0,640)]+[(i*90,640-h-((80,10,120,30,60,140,20,90,40)[(i*(q+2)+q)%9])) for i in range(9)]+[(720,640)],k)
        # Ballon
        for x,y,s2,k in ((210,220,1.,(255,80,90)),(380,130,.55,(90,220,255))): c.save(); c.translate(x,y); c.scale(s2,s2); ball(c,0,0,92,tuple(min(255,v+40) for v in k),tuple(int(v*.7) for v in k)); poly(c,((-66,62),(66,62),(18,128),(-18,128)),tuple(int(v*.75) for v in k)); [ (c.new_path(),oval(c,0,0,w,92),col(c,WH,.35),c.set_line_width(.05),0) for w in (30,60)]; box(c,-20,138,40,32,6,(190,120,60),(130,76,36)); c.restore()
        _PIC=s
    return _PIC
def t3(c,t,o):
    e=cl(abs(o)/(3 if o<0 else 2.2))**.85; b=max(1.,1+118*e); w,h=720,640; s=pic(); nw,nh=max(2,round(w/b)),max(2,round(h/b)); m=C.ImageSurface(C.FORMAT_RGB24,nw,nh); q=C.Context(m); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(h,s.get_stride()//4,4)[:,:w]; r=np.ascontiguousarray(cv2.resize(a,(nw,nh),interpolation=cv2.INTER_AREA)); big=np.ascontiguousarray(cv2.resize(r,(w,h),interpolation=cv2.INTER_NEAREST if b>1.5 else cv2.INTER_LINEAR)); sf=C.ImageSurface(C.FORMAT_RGB24,w,h,data=big,stride=w*4)
    x,y=180,540; box(c,x-24,y-24,w+48,h+48,34,WH,(205,210,228)); c.save(); rr(c,x,y,w,h,18); c.clip(); c.set_source_surface(sf,x,y); c.paint(); c.restore(); g=(90,255,160) if abs(o)<=.03 else WH
    for sx in (0,1):
        for sy in (0,1): X,Y=x+30+sx*(w-60),y+30+sy*(h-60); d1_,d2_=(1-2*sx)*70,(1-2*sy)*70; line(c,((X+d1_,Y),(X,Y),(X,Y+d2_)),g,9)
    win(c,o,540,860,(255,210,130),50)
def t4(c,t,o):
    fl=1205; floor(c,fl); box(c,310,fl-130,460,130,10,(70,150,255),(30,80,180)); box(c,310,fl-262,460,130,10,(255,180,60),(200,110,20)); [line(c,((334+i*36,fl-120-dy),(334+i*36,fl-12-dy)),(0,0,0),6,.2) for i in range(12) for dy in (0,132)]; top=fl-264
    h=330*cl(-o/3)**1.05 if o<=0 else 0; sw=46*math.sin(t*2.4)*cl(-o/2.5); x=540+sw; y=top-h; box(c,-60,470,1200,30,4,(255,200,60),(200,130,20)); box(c,x-90-sw*.4,462,180,54,12,(90,96,126),(46,50,72)); up=0 if o<.25 else (o-.25)*260
    [line(c,((x+s*60-sw*.4,510),(x+s*150,y-166-up)),(210,215,235),6) for s in (-1,1)]; box(c,x-180,y-172-up,360,30,8,(90,96,126),(46,50,72)); box(c,x-230,y-132,460,130,10,(255,90,110),(180,30,60)); [line(c,((x-206+i*36,y-120),(x-206+i*36,y-14)),(0,0,0),6,.2) for i in range(12)]; [line(c,((x+s*170,y-142-up),(x+s*170,y-132)),(210,215,235),10) for s in (-1,1) if up==0]
    if o>0: [disc(c,540+s*(240+o*160+i*20),top-6-i*8,26*(1-cl(o/.7)),WH,.4) for s in (-1,1) for i in range(3)]
    win(c,o,540,top,(255,205,90),50)
def t5(c,t,o):
    y=865; u=cl(1+o/3); d=330*(1-u**3.2) if o<=0 else 0; sh=6*cl((u-.6)/.4)*math.sin(t*80) if o<0 else 0; glow(c,540,y,500,(140,120,255),.2+.3*u)
    for i in range(6): R=70+i*46; [ (c.new_path(),oval(c,540,y,d/2+60+R*.55,R),col(c,WH,.16*u*(1-i/7)),c.set_line_width(5),c.stroke()) for _ in (0,)]
    for s,a,b,l in ((-1,(255,100,110),(190,20,50),"N"),(1,(110,170,255),(30,60,200),"S")):
        X=540+s*(d/2+130)+sh; box(c,X-130,y-105,260,210,24,a,b); xx=X+s*78; box(c,xx-52,y-105,104,210,24,(240,243,255),(160,166,190)); text(c,l,X-s*44,y+48,130,"Black")
    if o<0 and u>.5: r=random.Random(int(t*20)); [line(c,[(540-d/2+i*d/6+sh,yy+(r.uniform(-24,24) if 0<i<6 else 0)) for i in range(7)],(190,220,255),5,cl((u-.5)*2)) for yy in (y-60,y+50)]
    win(c,o,540,y,(200,190,255),80)
make([("STOPP, wenn die","Drohne LANDET",5,(130,220,255),t1),("STOPP, wenn der Tresor","auf der 42 steht",1,(255,210,90),t2),("STOPP, wenn das","Bild SCHARF ist",4,(255,170,200),t3),("STOPP, wenn der","Container SITZT",2,(255,200,90),t4),("STOPP, wenn die Magnete","ZUSAMMENKNALLEN",0,(200,185,255),t5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("technik",0)
