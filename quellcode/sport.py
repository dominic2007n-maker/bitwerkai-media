from st import *; import st
def s1(c,t,o):
    fl=1215; floor(c,fl); hx,hy=720,770; box(c,860,560,26,300,10,WH,(190,196,220)); line(c,((886,760),(950,800),(950,fl)),(130,136,165),18); u=(o+1.15)/1.15; r=62
    if u<0: x=210; q=((o+1.15)/.62)%1; y=fl-r-abs(math.sin(q*math.pi))*250
    elif o<=0: x=lerp(210,hx,u); y=lerp(fl-r,hy,u)-4*u*(1-u)*430
    else: x=hx+20*o; y=min(fl-r,hy+170*o+900*o*o); y=y if y<fl-r-1 else fl-r-abs(math.sin((o-.62)*7))*70*math.exp(-(o-.62)*3)
    col(c,(255,90,40)); c.save(); oval(c,hx,hy,112,24); c.restore(); c.set_line_width(12); c.stroke()
    if 0<u<1: [disc(c,lerp(210,hx,v),lerp(fl-r,hy,v)-4*v*(1-v)*430,7,WH,.45) for v in [i/16 for i in range(int(u*16))]]
    c.save(); c.translate(x,y); c.rotate(t*5); ball(c,0,0,r,(255,170,70),(215,85,20)); col(c,(70,25,10)); c.set_line_width(5); c.new_path(); c.arc(0,0,r-2,0,TAU); c.stroke(); line(c,((-r,0),(r,0)),(70,25,10),5); line(c,((0,-r),(0,r)),(70,25,10),5); [ (c.new_path(),c.arc(s*r*1.25,0,r*.85,(2.2 if s>0 else -.94),(4.08 if s>0 else .94)),c.stroke()) for s in (-1,1) ]; c.restore()
    sw=14*math.sin(o*22)*math.exp(-o*5) if o>0 else 0
    for i in range(8): a=-104+i*208/7; line(c,((hx+a,hy+14),(hx+a*.62+sw,hy+150)),WH,4,.8)
    for j in range(1,4): q=j/3.6; line(c,((hx-104*(1-.38*q)+sw*q,hy+14+136*q),(hx+104*(1-.38*q)+sw*q,hy+14+136*q)),WH,3,.6)
    c.save(); c.rectangle(hx-130,hy,260,40); c.clip(); oval(c,hx,hy,112,24); c.restore(); col(c,(255,110,50)); c.set_line_width(12); c.stroke(); win(c,o,hx,hy,(255,150,60),60)
def s2(c,t,o):
    gx0,gx1,gy,fl=110,970,560,1080; c.set_source(grad(0,fl,0,1290,(0,(50,190,90)),(1,(16,90,50)))); c.rectangle(-60,fl,1200,210); c.fill(); b=30*math.exp(-o*5)*math.sin(o*20) if o>0 else 0
    def net(x,y): d=math.exp(-((x-860)**2+(y-640)**2)/16000); return x+b*d,y+b*d
    for i in range(23): line(c,[net(gx0+i*(gx1-gx0)/22,gy+j*26) for j in range(21)],WH,2.5,.35)
    for j in range(21): line(c,[net(gx0+i*(gx1-gx0)/22,gy+j*26) for i in range(23)],WH,2.5,.35)
    line(c,((gx0,fl),(gx0,gy),(gx1,gy),(gx1,fl)),WH,22); u=cl((o+.75)/.75); j=u*u*(3-2*u) if o<0 else 1; kx=540-190*j+(18*math.sin(t*7) if u==0 else 0); ky=fl-150-110*math.sin(j*2.2); c.save(); c.translate(kx,ky); c.rotate(-1.05*j); box(c,-48,-60,96,140,30,(255,210,50),(240,140,20)); box(c,-42,76,34,80,14,(40,44,70),(24,26,44)); box(c,8,76,34,80,14,(40,44,70),(24,26,44)); disc(c,0,-100,40,(240,190,150)); [ (line(c,((s*44,-40),(s*96,-90-60*j)),(255,190,40),28),disc(c,s*100,-96-62*j,24,WH)) for s in (-1,1)]; c.restore()
    if o<=0: x,y,r=lerp(540,860,u),lerp(1190,640,u)-70*math.sin(u*math.pi),lerp(70,36,u)
    else: x,y,r=860+b*.6,min(640+900*o*o,fl-30),36
    soft(c,x,lerp(1258,fl+10,u),r*1.2,14,.5); c.save(); c.translate(x,y); c.rotate(u*9 if o<=0 else 9); ball(c,0,0,r,WH,(190,196,215)); c.new_path(); [c.line_to(r*.36*math.cos(i*TAU/5),r*.36*math.sin(i*TAU/5)) for i in range(5)]; c.close_path(); col(c,(24,26,40)); c.fill(); [line(c,((r*.36*math.cos(i*TAU/5),r*.36*math.sin(i*TAU/5)),(r*.86*math.cos(i*TAU/5),r*.86*math.sin(i*TAU/5))),(24,26,40),max(2,r*.08)) for i in range(5)]; c.restore(); win(c,o,860,640,(90,255,150),70)
def s3(c,t,o):
    cx,cy=540,865; R=315; glow(c,cx,cy,500,(255,70,70),.25); disc(c,cx,cy,R+26,(18,18,28))
    for i in range(20):
        a=(i-.5)*TAU/20; a2=a+TAU/20
        for r1,r2,k in ((0,R,((236,224,196),(26,26,36))[i%2]),(R-24,R,((60,190,90),(230,50,60))[i%2]),(R*.55,R*.55+22,((60,190,90),(230,50,60))[i%2])): c.new_path(); c.arc(cx,cy,r2,a,a2); c.arc_negative(cx,cy,r1,a2,a); c.close_path(); col(c,k); c.fill()
    disc(c,cx,cy,46,(60,190,90)); disc(c,cx,cy,22,(235,45,60)); u=cl((o+.9)/.9); w=(1-u); s=lerp(2.7,1,u**.6); x=cx+w*(230+46*math.sin(t*3.1)); y=cy+w*(210+34*math.cos(t*2.3))-120*math.sin(u*math.pi); v=9*math.exp(-o*9)*math.sin(o*80) if o>0 else 0
    c.save(); c.translate(x+v,y); c.scale(s,s); c.rotate(.5); line(c,((0,0),(46,46)),(200,206,226),9); line(c,((46,46),(92,92)),(255,190,40),20); 
    for a in (0,1.57): c.save(); c.translate(104,104); c.rotate(a+.78); poly(c,((-34,-9),(34,-9),(44,9),(-44,9)),(90,200,255) if a else (255,90,160)); c.restore()
    c.restore(); win(c,o,cx,cy,(255,220,80),60)
def s4(c,t,o):
    def P(z): return 1/(1+z*1.35)  # z 0 vorn .. 2.2 hinten
    def y(z): return 520+720*P(z)
    def x(q,z): return 540+q*400*P(z)
    zt=2.0; c.new_path(); [c.line_to(*p) for p in ((x(-1,0),y(0)),(x(1,0),y(0)),(x(1,3.2),y(3.2)),(x(-1,3.2),y(3.2)))]; c.close_path(); c.set_source(grad(0,y(3.2),0,y(0),(0,(120,70,40)),(1,(235,170,100)))); c.fill()
    for i in range(-4,5): line(c,((x(i/4.5,0),y(0)),(x(i/4.5,3.2),y(3.2))),(140,85,45),3,.5)
    for s in (-1,1): poly(c,((x(s,0),y(0)),(x(s*1.25,0),y(0)),(x(s*1.25,3.2),y(3.2)),(x(s,3.2),y(3.2))),(20,14,30)); line(c,((x(s*1.27,0),y(0)),(x(s*1.27,3.2),y(3.2))),(255,80,190),7)
    z=zt*(1+o/3)**1.0 if o<=0 else zt+o*.9; r=112*P(z); bx=540+60*math.sin(t*1.4)*(1-cl(z/zt)); pins=[(q,2.15+row*.16) for row in range(3,-1,-1) for q in [(-row/2+i)*.42 for i in range(row+1)]]
    def pin(q,zz,i):
        S=P(zz)*1.5; X,Y=x(q,zz),y(zz); c.save()
        if o>0: rr_=random.Random(i); X+=o*rr_.uniform(-460,460); Y+=-o*rr_.uniform(250,700)+900*o*o; c.translate(X,Y-70*S); c.rotate(o*rr_.uniform(-12,12))
        else: c.translate(X,Y-70*S)
        c.scale(S,S); c.new_path(); c.move_to(-26,70); c.curve_to(-50,10,-14,-20,-16,-52); c.curve_to(-20,-100,20,-100,16,-52); c.curve_to(14,-20,50,10,26,70); c.close_path(); c.set_source(grad(-34,0,34,0,(0,WH),(1,(190,196,220)))); c.fill(); c.rectangle(-17,-44,34,9); col(c,(230,40,60)); c.fill(); c.restore()
    if o>0: [pin(q,zz,i) for i,(q,zz) in enumerate(pins)]
    else: [pin(q,zz,i) for i,(q,zz) in enumerate(pins)]
    soft(c,bx,y(z)+4,r*1.2,r*.25,.5); c.save(); c.translate(bx,y(z)-r*.92); ball(c,0,0,r,(120,130,255),(50,20,140)); [disc(c,r*.45*math.cos(t*8+a),r*.45*math.sin(t*8+a),r*.12,(16,8,40)) for a in (0,.7,1.3)]; c.restore(); win(c,o,540,y(zt)-60,(255,210,80),50)
def rcar(c,k1,k2):
    for X in (-250,-70): [box(c,X-34,s*78-17,68,34,8,(24,24,34),(10,10,18)) for s in (-1,1)]
    box(c,-330,-74,34,148,8,k2,k1); poly(c,((-310,-40),(-200,-56),(-90,-34),(-30,-24),(0,-9),(0,9),(-30,24),(-90,34),(-200,56),(-310,40)),k1); box(c,-40,-80,26,160,8,k2,k1); oval(c,-170,0,44,24); col(c,(20,24,40)); c.fill(); disc(c,-172,0,19,(255,230,90)); poly(c,((-120,-5),(-10,-4),(-10,4),(-120,5)),WH,.8)
def s5(c,t,o):
    c.rectangle(-80,560,1240,640); c.set_source(grad(0,560,0,1200,(0,(58,62,84)),(.5,(44,47,66)),(1,(58,62,84)))); c.fill(); off=(t*900)%160
    for Y in (548,1190):
        for i in range(-1,16): c.rectangle(-80+i*80,Y,40,22); col(c,WH); c.fill(); c.rectangle(-40+i*80,Y,40,22); col(c,(235,40,50)); c.fill()
    for i in range(16):
        for j in range(3): c.rectangle(540+j*40,570+i*38.75,40,38.75); col(c,WH if (i+j)%2 else (16,16,24)); c.fill()
    line(c,((-80,880),(520,880)),WH,5,.25)
    for Y,d,a,b in ((1035,-120+40*math.sin(t*1.3),(60,150,255),(20,60,180)),(725,0,(255,80,50),(170,20,40))):
        X=540+d+(o*430 if o<=0 else o*900)-(0 if d==0 else 0); [line(c,((X-350-i*60,Y-50+i*25),(X-520-i*70,Y-50+i*25)),WH,5,.35) for i in range(5)]; soft(c,X-160,Y+14,210,80,.35); c.save(); c.translate(X,Y); rcar(c,a,b); c.restore()
    win(c,o,560,725,(255,225,90),80)
make([("STOPP, wenn der","Ball im KORB ist",2,(255,175,80),s1),("STOPP beim","TOR!",3,(140,255,130),s2),("STOPP, wenn der","Dart TRIFFT",4,(255,150,190),s3),("STOPP beim","STRIKE!",0,(190,165,255),s4),("STOPP genau auf","der ZIELLINIE",5,(120,205,255),s5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("sport",0,1,.46)
