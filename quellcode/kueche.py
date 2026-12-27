from st import *
def k1(c,t,o):
    py=1130; q=(o+1.6)/1.6; h=4*q*(1-q)*470 if 0<q<1 else 0; a=q*TAU*1.0 if 0<q<1 else 0; tilt=-.10*math.sin(cl((o+1.75)/.3)*math.pi); sq=.35*math.exp(-o*9)*abs(math.cos(o*22)) if o>0 else 0
    glow(c,540,py+40,430,(255,120,30),.45)
    for i in range(9): x=330+i*52; L=30+14*math.sin(t*13+i*2); poly(c,((x-14,py+92),(x,py+92-L),(x+14,py+92)),(90,170,255),.8); poly(c,((x-7,py+92),(x,py+92-L*.55),(x+7,py+92)),WH,.7)
    c.save(); c.translate(540,py); c.rotate(tilt); box(c,240,-26,300,34,17,(70,74,96),(30,32,48)); c.new_path(); c.move_to(-262,-44); c.curve_to(-250,50,-200,56,-150,56); c.line_to(150,56); c.curve_to(200,56,250,50,262,-44); c.close_path(); c.set_source(grad(0,-44,0,56,(0,(96,102,130)),(1,(34,36,54)))); c.fill(); line(c,((-262,-44),(262,-44)),(170,176,205),9); c.restore()
    c.save(); c.translate(540,py-24-h); c.rotate(a); c.scale(1+sq,1-sq); box(c,-190,-30,380,58,28,(255,214,120),(196,118,44)); rr(c,-176,-30,352,18,9); col(c,(255,236,170),.7); c.fill(); r=random.Random(3); [disc(c,r.uniform(-150,150),r.uniform(-8,14),r.uniform(5,11),(170,90,30),.5) for _ in range(9)]; c.restore(); steam(c,540,py-90,t,5,.2,110); win(c,o,540,py-40,(255,200,90),40,1500,500)
def k2(c,t,o):
    cx,cy,R=540,865,305; x=cx+o*128; glow(c,cx,cy,480,(255,130,40),.35); ball(c,cx,cy,R,(235,170,85),(180,100,40)); ball(c,cx,cy,R-34,(255,205,90),(250,165,50)); r=random.Random(12); disc(c,cx,cy,R-34,(230,60,30),.18)
    for i in range(11): a=i*2.4; d=62+17.5*i; X,Y=cx+math.cos(a)*d,cy+math.sin(a)*d; ball(c,X,Y,34,(240,90,70),(180,30,30)); [disc(c,X+r.uniform(-18,18),Y+r.uniform(-18,18),4,(255,190,150),.8) for _ in range(4)]
    for i in range(16): a,d=r.uniform(0,TAU),r.uniform(30,235); c.save(); c.translate(cx+math.cos(a)*d,cy+math.sin(a)*d); c.rotate(a*3); rr(c,-16,-6,32,12,6); col(c,(60,150,60)); c.fill(); c.restore()
    x0=cx-R-60; line(c,((max(x0,cx-R),cy),(min(x,cx+R),cy)),(110,40,15),12)
    for s in (-1,1): poly(c,((cx-12,cy+s*(R+16)),(cx+12,cy+s*(R+16)),(cx,cy+s*(R-8))),(90,255,160))
    c.save(); c.translate(x,cy); box(c,-15,-330,30,210,15,(255,90,80),(170,30,40)); box(c,-11,-140,22,80,6,(210,215,230),(140,146,170)); ball(c,0,-46,66,(250,252,255),(150,156,180)); c.rotate(o*2); disc(c,0,0,1,WH,0); c.restore(); disc(c,x,cy-46,12,(70,74,96)); win(c,o,cx,cy,(255,220,90),30)
LAY=((-2.45,"p"),(-1.95,"k"),(-1.45,"s"),(-.95,"t"),(0.,"b"))
def k3(c,t,o):
    fl=1200; floor(c,fl); glow(c,540,980,480,(255,160,50),.3); sq=.12*math.exp(-o*8)*math.cos(o*26) if o>0 else 0; c.save(); c.translate(540,fl); c.scale(1+sq,1-sq); box(c,-330,-22,660,22,11,(240,243,255),(170,176,200)); box(c,-225,-104,450,82,34,(240,175,90),(190,115,45)); y=-104
    hh=dict(p=70,k=20,s=34,t=40,b=150)
    for s,n in LAY:
        u=(o-s+.42)/.42; dy=0 if u>=1 else -(1-u*u)*640
        if u>0:
            Y=y+dy
            if n=="p": box(c,-235,Y-70,470,72,32,(140,75,45),(85,40,25))
            if n=="k": rr(c,-230,Y-20,460,24,6); col(c,(255,200,50)); c.fill(); poly(c,((-190,Y),(-90,Y),(-140,Y+46)),(255,200,50)); poly(c,((60,Y),(180,Y),(120,Y+52)),(255,200,50))
            if n=="s":
                c.new_path(); c.move_to(-250,Y-26); [c.line_to(-250+i*10,Y-4+13*math.sin(i*.8)) for i in range(51)]; c.line_to(250,Y-26); c.curve_to(150,Y-44,-150,Y-44,-250,Y-26); c.close_path(); c.set_source(grad(0,Y-40,0,Y+10,(0,(150,235,80)),(1,(60,165,50)))); c.fill()
            if n=="t": [box(c,X,Y-38,200,38,16,(255,95,70),(205,40,40)) for X in (-212,12)]
            if n=="b":
                c.new_path(); c.move_to(-235,Y); c.curve_to(-250,Y-190,250,Y-190,235,Y); c.close_path(); c.set_source(grad(0,Y-150,0,Y,(0,(255,200,110)),(1,(205,125,50)))); c.fill(); r=random.Random(2)
                for i in range(18): X=r.uniform(-165,165); c.save(); c.translate(X,Y-120+abs(X)*.33+r.uniform(0,34)); c.rotate(r.uniform(-1,1)); oval(c,0,0,11,6); col(c,(255,240,200)); c.fill(); c.restore()
        y-=hh[n]
    c.restore(); win(c,o,540,900,(255,210,90),60)
def k4(c,t,o):
    top=960; glow(c,540,1000,460,(200,130,70),.4); dy=0; g=cl((o+3)/2.3); y0=560; u=(o+.62)/.62; y=y0+30*g if u<0 else lerp(y0+30,top,u*u); box(c,470,470,140,60,24,(225,230,245),(130,136,160)); box(c,516,524,48,34,10,(200,205,225),(110,116,140))
    def shp(i=0): c.new_path(); c.move_to(290+i,850); c.curve_to(300+i,1210-i,400,1210-i,540,1210-i); c.curve_to(680,1210-i,780-i,1210-i,790-i,850)
    c.set_line_width(38); c.new_path(); c.arc(800,985,82,-1.3,1.5); col(c,(235,240,255)); c.stroke(); shp(); c.close_path(); col(c,WH,.14); c.fill(); c.save(); shp(16); c.close_path(); c.clip(); c.new_path(); c.move_to(200,1260)
    for x in range(260,821,8): d=abs(x-540); w=30*math.exp(-o*4)*math.cos(d*.05-o*24)*math.exp(-d/170) if o>0 else 2*math.sin(x*.03+t*3); c.line_to(x,top-w)
    c.line_to(860,1260); c.close_path(); c.set_source(grad(0,top,0,1210,(0,(165,95,50)),(1,(70,32,16)))); c.fill(); c.restore(); shp(); col(c,(240,244,255)); c.set_line_width(16); c.set_line_cap(1); c.stroke()
    if o<=0: s=lerp(.35,1,g); c.save(); c.translate(540,y); c.scale(s,s*(1+.25*cl(u))); c.new_path(); c.move_to(0,-76); c.curve_to(14,-36,34,-26,34,-2); c.curve_to(34,44,-34,44,-34,-2); c.curve_to(-34,-26,-14,-36,0,-76); c.set_source(grad(0,-70,0,34,(0,(255,250,240)),(1,(235,215,190)))); c.fill(); c.restore()
    else: parts(c,540,top,o,26,520,[(255,245,230),(210,150,100)],5,1500,.8,False,500)
    steam(c,540,840,t,5,.16,130); win(c,o,540,top,(255,205,140),0)
def k5(c,t,o):
    glow(c,540,900,480,(255,120,190),.3); sq=0; top=930
    poly(c,((420,top),(660,top),(540,1235)),(225,160,80)); c.save(); c.new_path(); [c.line_to(*p) for p in ((420,top),(660,top),(540,1235))]; c.close_path(); c.clip(); [line(c,((x,top-20),(x+190,1240)),(170,105,40),6) for x in range(200,700,42)]; [line(c,((x,top-20),(x-190,1240)),(170,105,40),6) for x in range(400,900,42)]; c.restore(); box(c,404,top-26,272,44,20,(245,190,105),(200,130,55))
    for i,(h,a,b) in enumerate(((-2.,(255,240,190),(245,205,120)),(-1.,(255,150,190),(230,70,130)),(0.,(150,110,80),(80,45,30)))):
        u=(o-h+.5)/.5; Y=top-62-i*118
        if u<=0: continue
        d=o-h; s=.16*math.exp(-d*8)*math.cos(d*26) if d>0 else 0; yy=Y if u>=1 else lerp(400,Y,u*u); c.save(); c.translate(540,yy+70); c.scale(1+s,1-s); ball(c,0,-70,112-6*i,a,b); r=random.Random(i); [disc(c,(j-3)*32,-2-abs(j-3)*7,19,b) for j in range(7)]; c.restore()
    if o>0: q=back((o-.15)/.2); disc(c,540,top-62-236-118,34*q,(230,30,60)); 
    win(c,o,540,top-300,(255,150,200),60)
make([("STOPP, wenn der","Pfannkuchen LANDET",2,(255,195,80),k1),("STOPP genau in der","MITTE der Pizza",3,(150,255,120),k2),("STOPP, wenn der","Burger FERTIG ist",5,(255,205,80),k3),("STOPP, wenn der","Tropfen EINTAUCHT",0,(255,200,150),k4),("STOPP bei der","DRITTEN Eiskugel",4,(255,160,205),k5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): globals()["_s"]("kueche",1)
import st; _s=st.sound
