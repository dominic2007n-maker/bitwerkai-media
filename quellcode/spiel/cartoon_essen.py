from toon import *
OR,BL,PI_,GN,VI=(255,140,60),(80,150,255),(255,110,170),(80,205,140),(165,120,255)
def cafe(k,k2):
    def f(c):
        c.set_source(grad(0,0,0,H,(0,k),(1,lt(k,.35)))); c.paint(); [ (c.rectangle(i*180,0,90,1240),col(c,WI,.13),c.fill()) for i in range(6)]
        for i in range(7): c.new_path(); c.arc(-20+i*180+0,470,92,0,math.pi); c.line_to(-112+i*180,380); c.line_to(72+i*180,380); c.close_path(); st(c,k2 if i%2 else WI)
        R(c,-30,1230,1140,60,14,(255,240,220)); R(c,-30,1286,1140,800,0,k2); [L_(c,((60+i*160,1330),(60+i*160,1900)),BK,6,.2) for i in range(7)]
    return Bild(f)
C1,C2,C3,C4=cafe((255,190,120),(230,90,90)),cafe((190,220,255),(255,130,180)),cafe((160,230,210),(255,170,90)),cafe((255,215,150),(100,170,230))
PX,PY,PR=540,820,260; AW=TAU/8
def slice_(c,full=True):
    """Spitze im Ursprung, zeigt nach rechts"""
    c.new_path(); c.move_to(0,0); c.arc(0,0,PR,-AW/2,AW/2); c.close_path(); st(c,(235,165,85)); c.new_path(); c.move_to(14,0); c.arc(14,0,PR-48,-AW/2,AW/2); c.close_path(); col(c,(255,205,90)); c.fill(); O(c,150,-18,28,28,(235,80,70),6); O(c,96,14,18,18,(235,80,70),6); L_(c,((180,34),(200,26)),(80,170,80),12)
def p1(o): d=-o*250 if o<0 else 0; return ((PX+18+d,PY+(70*math.sin(d*.012)),.5*math.sin(-o*2.)) if o<0 else (PX+18-560*o,PY-300*o+900*o*o,-o*5))
def a1(c,im,t,o):
    C1(im); O(c,PX,PY,PR+50,PR+50,(210,140,85)); 
    for i in range(1,8): setz(c,slice_,(PX+6*math.cos(i*AW),PY+6*math.sin(i*AW),i*AW))
    setz(c,slice_,p1(o)); m="worry" if o<0 else "shock"; bot(c,250,1310,.75,OR,(.5,-.9),m,t); bot(c,830,1310,.75,BL,(-.4,-.9),"ok" if o<0 else "shock",t+2); fx(c,o,PX+130,PY,(255,205,90),30)
def kir(c): c.new_path(); c.move_to(4,-50); c.curve_to(10,-120,50,-150,80,-160); col(c,BK); c.set_line_width(22); c.stroke(); c.new_path(); c.move_to(4,-50); c.curve_to(10,-120,50,-150,80,-160); col(c,(90,170,80)); c.set_line_width(9); c.stroke(); O(c,0,0,70,66,(235,50,80)); F(c,-24,-24,16,12,WI,.7)
def k2(o): return (540+(90*math.sin(o*2.8) if o<0 else 520*o),700+(430*o*(1-.0) if o<0 else (-900*o+2300*o*o)),(.3*math.sin(o*2.8) if o<0 else o*7))
def a2(c,im,t,o):
    C2(im); bot(c,850,1010,.85,VI,((k2(o)[0]-850)/330,-.8),"ok" if o<-.8 else "worry" if o<0 else "shock",t); R(c,-30,1230,1140,60,14,(255,240,220)); R(c,-30,1286,1140,800,0,(255,130,180)); O(c,540,1222,330,30,WI); R(c,300,1030,480,190,30,(255,220,170)); R(c,300,1010,480,80,34,(255,150,185)); [O(c,330+i*70,1092,30,34,(255,150,185),0.1) for i in range(7)]; R(c,380,850,320,170,30,(255,220,170)); R(c,380,830,320,74,34,(255,150,185)); [O(c,408+i*66,900,28,30,(255,150,185),.1) for i in range(5)]; O(c,540,800,110,46,WI); O(c,540,768,70,34,WI); setz(c,kir,k2(o)); fx(c,o,540,740,(235,70,100),26); knall(c,o-.1,"PLOPP!",290,640) if o>.1 else None
def kug(k):
    def f(c): c.new_path(); c.arc(0,-10,104,math.pi*.96,math.pi*2.04); [c.arc(84-i*42,22,24,0,math.pi) for i in range(5)]; c.close_path(); st(c,k); F(c,-40,-60,22,15,WI,.6); [L_(c,((x,y),(x+14,y+8)),q,9) for x,y,q in ((20,-60,(255,90,110)),(50,-20,(90,180,255)),(-20,-20,(255,215,80)),(-60,-10,(90,210,140)))]
    return f
E3=kug((255,170,200))
def e3(o): 
    if o<0: return (540,640+390*o,0)
    a=min(1,max(0,o-.12)/.7)**1.6; return (540+230*a,640+(620*a*a),a*2.4)
def waf(c,x,y): Pf(c,((x-100,y),(x+100,y),(x,y+330)),(235,170,90)); c.save(); c.new_path(); [c.line_to(*p) for p in ((x-96,y+4),(x+96,y+4),(x,y+322))]; c.close_path(); c.clip(); [L_(c,((x-200+i*46,y),(x-20+i*46,y+330)),(195,120,55),7) for i in range(9)]; [L_(c,((x+200-i*46,y),(x+20-i*46,y+330)),(195,120,55),7) for i in range(9)]; c.restore(); R(c,x-112,y-18,224,40,18,(245,190,110))
def a3(c,im,t,o): C3(im); bot(c,230,1090,.9,GN,(.8,-.8),"ok" if o<-.7 else "worry" if o<.15 else "shock",t); waf(c,540,890); setz(c,kug((150,100,75)),(540,850)); setz(c,kug((255,240,190)),(540,745)); setz(c,E3,e3(o)); arm(c,310,1220,500,1090,GN,.2); fx(c,o,540,640,(255,170,200),26); knall(c,o-.3,"PLATSCH!",760,640) if o>.3 else None
def ei(c): c.new_path(); pts=[(150*(1+.13*math.sin(3*a+1)+.06*math.sin(5*a))*math.cos(a),52*(1+.12*math.sin(3*a))*math.sin(a)) for a in [i*TAU/60 for i in range(60)]]; [c.line_to(*p) for p in pts]; c.close_path(); st(c,WI); O(c,0,-14,52,36,(255,200,60)); F(c,-16,-26,14,8,WI,.7)
def g4(o):
    if o<-1.3: return (250,1075,0)
    if o<=0: q=(o+1.3)/1.3; return (lerp(250,730,q),lerp(1075,1050,q)-4*q*(1-q)*480,(q-1)*TAU)
    return (730+420*o,1050+(0 if o<.42 else 1500*(o-.42)**2),o*.3)
def a4(c,im,t,o):
    C4(im); bot(c,520,960,.8,PI_,((g4(o)[0]-520)/260,(g4(o)[1]-900)/400),"ok" if o<-1.3 else "worry" if o<0 else "shock" if o>.4 else "happy",t); R(c,-30,1230,1140,60,14,(255,240,220)); R(c,-30,1286,1140,800,0,(100,170,230)); O(c,730,1215,240,26,WI); R(c,570,1090,320,120,40,(235,170,95)); rr(c,592,1100,276,30,14); col(c,(255,215,140)); c.fill(); ti=-.25*math.sin(cl((o+1.45)/.35)*math.pi); c.save(); c.translate(250,1130); c.rotate(ti); R(c,-330,-14,190,30,14,(90,70,60)); c.new_path(); c.move_to(-180,-30); c.line_to(180,-30); c.curve_to(170,60,130,64,90,64); c.line_to(-90,64); c.curve_to(-130,64,-170,60,-180,-30); c.close_path(); st(c,(80,86,118)); c.restore(); setz(c,ei,g4(o)); fx(c,o,730,1050,(255,215,80),26); knall(c,o-.55,"OH NEIN!",560,640) if o>.55 else None
SZ=[Sc("wenn das Stück passt",a1,ziel((slice_,p1(0))),1.1,OR),Sc("wenn die Kirsche sitzt",a2,ziel((kir,k2(0))),1.1,VI),Sc("wenn die Kugel sitzt",a3,ziel((E3,e3(0))),1.2,GN),Sc("wenn das Ei auf dem Brot liegt",a4,ziel((ei,g4(0))),1.2,PI_)]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("cartoon_essen",3,0)
