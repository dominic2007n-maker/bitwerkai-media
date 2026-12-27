from toon import *
OR,BL,PI_,GN=(255,140,60),(80,150,255),(255,110,170),(80,205,140)
@Bild
def nacht(c): c.set_source(grad(0,0,0,H,(0,(36,22,74)),(.6,(110,50,120)),(1,(180,80,120)))); c.paint(); sterne(c,80,1000); O(c,860,640,72,72,(255,240,190)); F(c,835,620,14,14,(235,210,150)); F(c,880,665,20,20,(235,210,150)); stadt(c,1400,(74,40,98),(255,215,110),4,(120,330)); stadt(c,1560,(48,28,72),(255,190,90),9,(150,330)); c.rectangle(0,1540,W,400); col(c,(34,20,54)); c.fill()
def glas(c):
    c.new_path(); c.move_to(-72,-190); c.curve_to(-92,40,-60,90,0,92); c.curve_to(60,90,92,40,72,-190); c.close_path(); c.save(); c.clip_preserve(); col(c,(205,235,245)); c.paint(); c.new_path(); c.rectangle(-120,-110,240,240); col(c,(255,200,60)); c.fill(); c.rectangle(-120,-120,240,22); col(c,(255,240,190)); c.fill(); [F(c,x,y,8,8,(255,240,180)) for x,y in ((-40,-50),(20,-20),(-10,30),(38,-70),(-46,10))]; L_(c,((-52,-160),(-52,10)),WI,10,.6); c.restore()
    c.move_to(-72,-190); c.curve_to(-92,40,-60,90,0,92); c.curve_to(60,90,92,40,72,-190); c.close_path(); st(c)
def gl_voll(c): L_(c,((0,92),(0,210)),BK,26); L_(c,((0,92),(0,210)),(205,235,245),12); O(c,0,216,70,15,(205,235,245)); glas(c)
def gp(s,o): d=abs(o)*105 if o<0 else 95*math.sin(min(o,.8)*2.4)*1.0; return (540+s*(98+d),800+d*.25,-s*.26*1+s*.0-(s*d*.0010))
def a1(c,im,t,o):
    nacht(im); m="happy" if o>0 else "worry" if o>-.5 else "ok"
    for s,k in ((-1,OR),(1,PI_)): bot(c,540+s*270,1190,.92,k,(-s*.7,-.9),m,t+s)
    for s,k in ((-1,OR),(1,PI_)): p=gp(s,o); setz(c,gl_voll,p); arm(c,540+s*350,1330,p[0]-math.sin(p[2])*165,p[1]+math.cos(p[2])*165,k,s*.22)
    fx(c,o,540,640,(255,200,60),50); knall(c,o,"KLING!",540,560)
def hut(c): Pf(c,((-105,80),(105,80),(0,-170)),(255,90,110)); c.save(); c.new_path(); [c.line_to(*p) for p in ((-105,80),(105,80),(0,-170))]; c.close_path(); c.clip(); [L_(c,((-140,60-i*76),(140,-10-i*76)),(255,215,80),26) for i in range(4)]; c.restore(); c.new_path(); [c.line_to(*p) for p in ((-105,80),(105,80),(0,-170))]; c.close_path(); st(c); O(c,0,-178,30,30,(120,220,255))
HY=890
def hp(o): 
    if o<=0: q=-o; return (540+150*math.sin(q*2.6),HY-250*q,.25*math.sin(q*2.6+.0))
    return (540,HY+min(o/.35,1)**.8*150,0)
def a2(c,im,t,o): nacht(im); bot(c,540,1130,1.25,BL,((hp(o)[0]-540)/160,-1 if o<0 else .2),"worry" if o<-.6 else "ok" if o<.12 else "shock",t); setz(c,hut,hp(o)); fx(c,o,540,HY+60,(255,110,130),24); knall(c,o-.3,"UPS!",830,820)
def rak(c): Pf(c,((-44,60),(-92,130),(-44,130)),(255,215,80)); Pf(c,((44,60),(92,130),(44,130)),(255,215,80)); R(c,-46,-110,92,240,30,(255,90,120)); Pf(c,((-52,-96),(52,-96),(0,-210)),(120,220,255)); O(c,0,-20,24,24,(255,245,220),7)
def rp(o): u=max(0,(3+o)/3); return (540+10*math.sin(o*30)*(o<0),1190-540*(u**2.6),0)
def a3(c,im,t,o):
    nacht(im); bot(c,215,1170,.85,GN,(.8,-1),"worry" if o<0 else "shock" if o<.3 else "happy",t); arm(c,290,1290,400,1190,GN,-.2)
    p=rp(o); 
    if o<.34:
        for i in range(12): F(c,p[0]+math.sin(t*40+i)*6,p[1]+150+i*22,(30-i*2.2),(30-i*2.2),((255,240,160),(255,160,60),(230,80,90))[min(2,i//4)],1-i/13)
        setz(c,rak,p)
    e=o-.34
    if e>0:
        for n,Rr,k in ((20,430,(255,90,160)),(14,290,(255,215,90)),(9,160,(110,230,255))): x=expo(e*1.1); [F(c,540+math.cos(i*TAU/n)*Rr*(x-.05*q),470+math.sin(i*TAU/n)*Rr*(x-.05*q)+100*e*e,17-1.6*q,17-1.6*q,k,1-q/9) for i in range(n) for q in range(8) if x>.05*q]
def zif(s,k):
    def f(c): c.new_path(); font(c,"Black",330); w=adv(c,s); c.move_to(-w/2,118); c.text_path(s); st(c,k,16); c.move_to(-w/2,118); c.text_path(s); col(c,k); c.fill()
    return f
Z7=zif("7",(255,215,80)); AX=(838,-200)
def p7(o): a=-o*.50 if o<0 else -.62*math.sin(min(o,1)*2.2); r=1060; return (838+r*math.sin(a),AX[1]+r*math.cos(a),-a)
def a4(c,im,t,o):
    nacht(im); strahlen(c,540,860,WI,18,.05,t); [setz(c,zif(q,WI),(x,860)) for q,x in (("2",190),("0",410),("2",625))]; p=p7(o); q=-p[2]; L_(c,((AX[0],AX[1]),(p[0]-math.sin(q)*150,p[1]-math.cos(q)*150)),BK,16); L_(c,((AX[0],AX[1]),(p[0]-math.sin(q)*150,p[1]-math.cos(q)*150)),(230,200,150),7); setz(c,Z7,p); R(c,60,1000,960,40,14,(120,70,150)); bot(c,300,1230,.8,OR,((p[0]-300)/500,-.8),"worry" if o<0 else "shock",t); bot(c,700,1230,.8,BL,((p[0]-700)/300,-.8),"ok" if o<0 else "happy",t+1); fx(c,o,838,860,(255,215,80),50)
SZ=[Sc("wenn die Gläser anstoßen",a1,ziel((glas,gp(-1,0)),(glas,gp(1,0))),1.1,(110,50,120)),Sc("wenn der Hut sitzt",a2,ziel((hut,hp(0))),1.1,(255,90,110)),Sc("wenn die Rakete passt",a3,ziel((rak,rp(0))),1.3,(80,205,140)),Sc("wenn es 2027 ist",a4,ziel((Z7,p7(0))),1.1,(255,215,80))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("cartoon_silvester",3,2)
