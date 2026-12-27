from st import *; import st
GO=(255,215,90)
def v1(c,t,o):
    fl=1215; floor(c,fl); u=cl(1+o/3); sh=(1+5*u)*math.sin(t*(40+30*u))*u if o<0 else 0; c.save(); c.translate(540+sh,fl); glow(c,0,-330,420,GO,.3)
    c.new_path(); c.move_to(-105,0); c.line_to(-105,-290); c.curve_to(-105,-400,-44,-410,-42,-520); c.line_to(42,-520); c.curve_to(44,-410,105,-400,105,-290); c.line_to(105,0); c.close_path(); c.set_source(grad(-105,0,105,0,(0,(16,70,44)),(.3,(60,160,100)),(1,(8,40,26)))); c.fill(); c.new_path(); c.move_to(-43,-430); c.line_to(-43,-524); c.line_to(43,-524); c.line_to(43,-430); c.close_path(); c.set_source(grad(-43,0,43,0,(0,(190,130,30)),(.35,(255,235,150)),(1,(170,110,20)))); c.fill(); box(c,-105,-260,210,160,4,(255,250,235),(225,215,190)); text(c,"2027",0,-155,78,"Black",(180,120,30))
    if o<=0: y=-524-34*u**2; box(c,-32,y-52,64,84,14,(235,190,130),(170,115,60)); box(c,-46,y-78,92,38,18,(245,205,150),(185,130,70)); c.rectangle(-46,-530,92,14); col(c,(255,225,120)); c.fill()
    c.restore()
    if o>0:
        y=fl-524-2300*o; c.save(); c.translate(540+260*o,y-30); c.rotate(o*22); box(c,-32,-40,64,84,14,(235,190,130),(170,115,60)); c.restore(); parts(c,540,fl-530,o,120,900,[(255,250,225),WH,(255,235,170)],5,1700,1.,False,900); q=back(o/.14); c.save(); c.translate(270,700); c.rotate(-.14); c.scale(q,q); text(c,"PLOPP!",0,30,120,"Black",(255,225,70),shadow=.5); c.restore()
    else: line(c,((250,1150),(250,620)),WH,26,.15); line(c,((250,1150),(250,1150-520*u)),(255,int(220-170*u),70),26); text(c,"DRUCK",250,1206,34,"ExtraBold",(230,220,240))
    win(c,o,540,fl-540,GO,0)
def city(c):
    r=random.Random(4); x=-60
    while x<W+60: w=r.randint(60,130); h=r.randint(50,190); c.rectangle(x,1225-h,w,h+30); col(c,(20,12,44)); c.fill(); [ (c.rectangle(x+12+i*24,1240-h+j*30,11,15),col(c,(255,215,120),.75),c.fill()) for i in range(int(w/26)) for j in range(int(h/36)) if r.random()<.5]; x+=w+4
def v2(c,t,o):
    stars(c,t,50); city(c); u=cl(1+o/3); y=lerp(1090,690,1-(1-u)**1.7); x=540+22*math.sin(t*6)*(1-u)
    if o<=0: [disc(c,x+math.sin(t*40+i)*4*i*.3,y+34+i*13,(13-i*.5),((255,240,160),(255,160,60),(220,80,60))[min(2,i//6)],1-i/19) for i in range(18)]; box(c,x-13,y-34,26,66,8,(255,90,130),(180,30,80)); poly(c,((x-19,y-30),(x+19,y-30),(x,y-66)),GO)
    else:
        for j,(n,R,k) in enumerate(((22,430,(255,90,160)),(16,300,(255,215,90)),(10,170,(110,230,255)))):
            e=expo(o*.75); [ [disc(c,540+math.cos(i*TAU/n+j*.2)*R*(e-.05*q),690+math.sin(i*TAU/n+j*.2)*R*(e-.05*q)+130*o*o,(13-q)*(1-o*.55),k,(1-q/9)*(1-o*.5)) for q in range(9) if e-.05*q>0] for i in range(n)]
        glow(c,540,690,480,(255,200,170),.8*math.exp(-o*5))
def v3(c,t,o):
    v=7+(o*1.75 if o<=0 else o*2.2); ok=abs(o)<=.0175; glow(c,540,870,520,GO,.3); w=212; 
    for i in range(4):
        X=540-2*w+i*w; box(c,X+8,690,w-16,340,36,(80,44,120) if not ok else (255,235,170),(34,18,66) if not ok else (255,180,60)); k=(70,20,60) if ok else WH; c.save(); rr(c,X+8,690,w-16,340,36); c.clip()
        if i<3: text(c,"202"[i],X+w/2,945,240,"Black",k)
        else:
            vv=v%10; d=int(vv+1e-7); f=vv+1e-7-d; [text(c,str((d+j)%10),X+w/2,945+(j-f)*330,240,"Black",k) for j in (0,1)]
        c.set_source(grad(0,690,0,1030,(0,(0,0,0,.55)),(.25,(0,0,0,0)),(.75,(0,0,0,0)),(1,(0,0,0,.55)))); (c.paint() if not ok else None); c.restore(); rr(c,X+8,690,w-16,340,36); col(c,GO,.8); c.set_line_width(5); c.stroke()
    poly(c,((76,832),(76,888),(108,860)),GO); poly(c,((1004,832),(1004,888),(972,860)),GO); win(c,o,840,860,GO,100,700,250)
def glas(c,t,o,s):
    c.new_path(); c.move_to(-62,-330); c.curve_to(-78,-120,-50,-70,-8,-52); c.line_to(8,-52); c.curve_to(50,-70,78,-120,62,-330); c.close_path(); col(c,WH,.14); c.fill_preserve(); c.save(); c.clip(); c.rectangle(-90,-262+6*math.sin(t*7),180,260); c.set_source(grad(0,-262,0,-50,(0,(255,236,150)),(1,(240,180,60)))); c.fill(); r=random.Random(s+3); [disc(c,r.uniform(-44,44),-60-((r.random()+t*r.uniform(.4,.9))%1)*200,r.uniform(3,6),WH,.7) for _ in range(16)]; c.restore(); c.new_path(); c.move_to(-62,-330); c.curve_to(-78,-120,-50,-70,-8,-52); c.move_to(62,-330); c.curve_to(78,-120,50,-70,8,-52); col(c,WH,.9); c.set_line_width(7); c.stroke(); line(c,((0,-52),(0,120)),WH,11,.9); oval(c,0,124,74,13); col(c,WH,.9); c.fill()
def v4(c,t,o):
    u=cl(1+o/3); d=300*(1-u)**1.0 if o<=0 else 60*math.sin(cl(o/.5)*math.pi/2)*.8; an=.16; glow(c,540,740,420,GO,.25+.3*u)
    for s in (-1,1): c.save(); c.translate(540+s*(d+0),1070); c.rotate(-s*-an*-1 if False else -s*an); c.translate(s*96,0); glas(c,t,o,s); c.restore()
    if o>0: parts(c,540,770,o,60,700,[(255,236,150),WH,GO],3,1300,.95,False,420); q=back(o/.16); c.save(); c.translate(540,600); c.scale(q,q); text(c,"KLING!",0,0,120,"Black",(255,235,140),shadow=.5); c.restore()
    win(c,o,540,770,GO,0)
def v5(c,t,o):
    cx,cy=540,868; ok=o>=-.0175; glow(c,cx,cy,500,GO,.3 if not ok else .6); ball(c,cx,cy,340,(120,80,30),(60,36,10)); disc(c,cx,cy,318,GO); disc(c,cx,cy,298,(24,14,50)); 
    for i in range(60): a=i*TAU/60; big=i%5==0; line(c,((cx+(248 if big else 272)*math.cos(a),cy+(248 if big else 272)*math.sin(a)),(cx+284*math.cos(a),cy+284*math.sin(a))),GO if big else WH,9 if big else 3,.9)
    [text(c,str(n),cx+206*math.sin(n*TAU/12),cy-206*math.cos(n*TAU/12)+18,50,"Black") for n in (3,6,9)]; text(c,"12",cx,cy-188,58,"Black",GO)
    m=o*.62; h=o*.16; s_=o*2.1
    for a,L,w,k in ((h,150,20,WH),(m,232,13,WH),(s_,250,5,(255,80,110))): c.save(); c.translate(cx,cy); c.rotate(a); line(c,((0,34),(0,-L)),k,w); c.restore()
    disc(c,cx,cy,20,GO); 
    if o>0: [ (parts(c,x,y,o-dd,60,650,[k,WH],9+i,250,.95,False),ring(c,x,y,(o-dd)/.6,280,k,12)) for i,(x,y,dd,k) in enumerate(((180,560,0,(255,90,160)),(900,600,.12,(100,220,255)),(200,1120,.25,GO)))]
    win(c,o,cx,cy,GO,40)
make([("STOPP, wenn der","Korken KNALLT",3,(255,220,110),v1),("STOPP, wenn die","Rakete EXPLODIERT",4,(255,150,210),v2),("STOPP bei","genau 2027",0,GO,v3),("STOPP beim","ANSTOSSEN",2,(255,225,130),v4),("STOPP um","Punkt ZWÖLF",5,(190,205,255),v5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("silvester",3,2,.46)
