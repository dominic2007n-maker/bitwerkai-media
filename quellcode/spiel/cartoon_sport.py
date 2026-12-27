from toon import *
OR,BL,PI_,GN,VI=(255,140,60),(80,150,255),(255,110,170),(80,205,140),(165,120,255)
def wolke(c,x,y,s): 
    for d in (1,0): [ (F(c,x+a*s,y+b*s,r*s+(9 if d else 0),r*s+(9 if d else 0),BK if d else WI)) for a,b,r in ((-70,10,46),(0,-20,64),(70,8,50),(0,20,56))]
def park(k,g):
    def f(c): c.set_source(grad(0,0,0,1300,(0,k),(1,lt(k,.7)))); c.paint(); wolke(c,190,600,1); wolke(c,880,720,.8); wolke(c,620,520,.6); [ (O(c,x,1130,r,r*.9,dk(g,.8))) for x,r in ((60,170),(330,120),(760,150),(1040,190))]; R(c,-30,1180,1140,900,0,g); [L_(c,((x,1260+y),(x+14,1235+y)),dk(g,.8),8) for x,y in ((120,40),(400,10),(700,60),(960,20))]
    return Bild(f)
P1,P2,P3,P4=park((90,180,255),(120,210,120)),park((255,170,140),(150,140,190)),park((120,215,235),(140,220,110)),park((150,160,255),(100,200,130))
def bb(c): O(c,0,0,96,96,(255,150,60)); c.save(); c.new_path(); c.arc(0,0,96,0,TAU); c.clip(); L_(c,((-100,0),(100,0)),BK,8); L_(c,((0,-100),(0,100)),BK,8); [ (c.new_path(),c.arc(s*120,0,86,0,TAU),col(c,BK),c.set_line_width(8),c.stroke()) for s in (-1,1)]; c.restore(); F(c,-38,-48,18,13,WI,.6)
TU=1.25
def b1(o):
    u=o+TU; 
    if u<0: return (235,1010-0,0)
    if o<=0: q=u/TU; return (lerp(235,730,q),lerp(1010,740,q)-4*q*(1-q)*420,o*5)
    return (730,740+560*o+1500*o*o if o<.42 else 1240-90*abs(math.sin((o-.42)*7)),o*3)
def a1(c,im,t,o):
    P1(im); R(c,900,560,30,640,8,(110,116,150)); R(c,850,470,60,270,14,WI); R(c,846,560,20,110,6,(255,90,100)); p=b1(o); bot(c,235,1210,.85,PI_,(.7,-.8),"ok" if o<-TU else "worry" if o<0 else "happy",t)
    if o<-TU: arm(c,310,1330,300,1060,PI_,.3); arm(c,160,1330,175,1060,PI_,-.3)
    else: arm(c,310,1330,380,1010,PI_,.2); arm(c,160,1330,240,980,PI_,-.2)
    L_(c,((600,740),(860,740)),BK,30); setz(c,bb,p); sw=16*math.sin(o*22)*math.exp(-o*5) if o>0 else 0
    for i in range(7): a=-118+i*39.3; L_(c,((730+a,750),(730+a*.6+sw,930)),WI,7)
    for j in range(1,4): L_(c,((730-118*(1-.13*j)+sw*j/4,750+j*45),(730+118*(1-.13*j)+sw*j/4,750+j*45)),WI,6)
    L_(c,((600,744),(860,744)),BK,30); L_(c,((600,744),(860,744)),(255,90,80),16); fx(c,o,730,760,(255,160,70),40); knall(c,o,"SWISH!",400,600)
def skater(k):
    def f(c): R(c,-130,52,260,30,15,(255,215,80)); [O(c,x,96,22,22,(60,54,80)) for x in (-80,80)]; c.save(); c.translate(0,-140); c.scale(.62,.62); R(c,-80,60,160,250,50,k); R(c,-134,-124,268,200,66,k); R(c,-104,-88,208,136,44,(24,22,48),7); [F(c,q*48+14,-26,19,27,(110,240,255)) for q in (-1,1)]; L_(c,((0,-118),(0,-168)),BK,18); O(c,0,-182,22,22,(255,215,80)); L_(c,((-84,120),(-190,40)),BK,46); L_(c,((-84,120),(-190,40)),k,28); L_(c,((84,120),(190,50)),BK,46); L_(c,((84,120),(190,50)),k,28); c.restore()
    return f
SK=skater(GN)
def s2(o):
    if o<-1.2: x=560-300*1.2+(o+1.2)*300; return (x,1090,0)
    if o<=0: q=(o+1.2)/1.2; return (200+360*q,lerp(1090,830,q)-4*q*(1-q)*230,-.35*math.sin(q*math.pi*2))
    x=560+360*o; return (x,830,0) if x<800 else (x,830+1300*((x-800)/360)**2,(x-800)/360*2.4)
def a2(c,im,t,o): P2(im); Pf(c,((-20,1190),(215,1190),(215,1190),(260,1150),(120,1190)),(190,180,230)); R(c,360,930,440,270,16,(255,120,130)); [R(c,376+i*106,960,92,40,8,(255,150,155),6) for i in range(4)]; setz(c,SK,s2(o)); bot(c,920,1330,.7,BL,(-.8,-.8),"worry" if o<0 else "shock" if o>.6 else "happy",t); fx(c,o,560,940,(255,215,80),30); knall(c,o-.75,"AUTSCH!",620,640) if o>.75 else None
def fris(c): O(c,0,0,120,34,(255,90,110)); O(c,0,-10,74,17,(255,140,150),6)
def f3(o): return (600+(-420*o if o<0 else -520*o),800-150*math.sin(-o*1.3)*(o<0)+(0 if o<0 else 120*o),.16*math.sin(o*6))
def hund(c,x,y,o,t):
    k=(200,205,225); c.save(); c.translate(x,y); c.rotate(-.35); L_(c,((-200,-20),(-265,-90-20*math.sin(t*16))),BK,40); L_(c,((-200,-20),(-265,-90-20*math.sin(t*16))),k,22); [ (L_(c,((q,40),(q-46,150)),BK,52),L_(c,((q,40),(q-46,150)),k,34)) for q in (-160,-110)]; R(c,-215,-70,290,140,64,k); R(c,-60,-70,46,140,10,(255,90,110),7); [ (L_(c,((q,40),(q+70,110)),BK,52),L_(c,((q,40),(q+70,110)),k,34)) for q in (10,54)]; R(c,20,-215,220,180,56,k); Pf(c,((40,-200),(20,-290),(100,-215)),(120,126,160)); Pf(c,((150,-215),(215,-290),(220,-200)),(120,126,160)); R(c,56,-190,150,86,30,(24,22,48),7); [F(c,q,-148,14,20,(110,240,255)) for q in (104,162)]; Pf(c,((190,-120),(300,-104),(290,-70),(200,-70)),lt(k,.4)); Pf(c,((200,-58),(284,-50),(270,-20),(196,-30)),lt(k,.4)); c.restore()
def a3(c,im,t,o):
    P3(im); j=0 if o<-.8 else math.sin(min(1,(o+.8)/1.6)*math.pi); hund(c,300,1260-330*j,o,t); p=f3(o); setz(c,fris,p); bot(c,900,1260,.7,OR,(-.9,-.6),"ok" if o<0 else "shock",t); fx(c,o,600,800,(255,110,130),30); knall(c,o-.1,"DANEBEN!",560,600) if o>.1 else None
def fb(c): O(c,0,0,110,110,WI); Pf(c,[(44*math.cos(i*TAU/5-TAU/4),44*math.sin(i*TAU/5-TAU/4)) for i in range(5)],BK); [ (L_(c,((44*math.cos(a),44*math.sin(a)),(82*math.cos(a),82*math.sin(a))),BK,8),F(c,96*math.cos(a),96*math.sin(a),17,17,BK)) for a in [i*TAU/5-TAU/4 for i in range(5)]]
def b4(o): s=1/(1+max(-o,0)*1.5) if o<0 else 1+o*3.4; return (540+130*math.sin(-o*2.1)*(o<0),790+(-60*math.sin(-o*2.4) if o<0 else 130*o)+ (1-min(s,1))*250,o*5,s)
def a4(c,im,t,o):
    P4(im); L_(c,((110,1240),(110,560),(970,560),(970,1240)),BK,40); L_(c,((110,1240),(110,560),(970,560),(970,1240)),WI,24); [L_(c,((110+i*61,570),(110+i*61,1180)),WI,4,.4) for i in range(15)]; [L_(c,((110,570+i*61),(970,570+i*61)),WI,4,.4) for i in range(11)]
    p=b4(o); bot(c,540,1230,.95,VI,((p[0]-540)/90,-.8),"worry" if o<0 else "shock",t); 
    if o<=0 : arm(c,450,1370,430,800,VI,-.12); arm(c,630,1370,650,800,VI,.12); setz(c,fb,p)
    else: arm(c,450,1370,430-90*o,800,VI,-.12); arm(c,630,1370,650+90*o,800,VI,.12); (setz(c,fb,p) if p[3]<4.4 else None)
    fx(c,o,540,790,WI,30); knall(c,o-.25,"FLUTSCH!",540,620) if o>.25 else None
SZ=[Sc("wenn der Ball im Korb ist",a1,ziel((bb,b1(0))),1.1,PI_),Sc("wenn der Skater landet",a2,ziel((SK,s2(0))),1.3,GN),Sc("wenn die Scheibe passt",a3,ziel((fris,f3(0))),1.1,OR),Sc("wenn du den Ball hältst",a4,ziel((fb,b4(0))),1.1,VI)]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("cartoon_sport",2,1,.46)
