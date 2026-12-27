from toon import *
OR,BL,PI_,GN,VI=(255,140,60),(80,150,255),(255,110,170),(80,205,140),(165,120,255)
def werk(k,k2):
    def f(c):
        c.set_source(grad(0,0,0,H,(0,dk(k,.75)),(1,k))); c.paint(); R(c,70,480,940,30,8,(200,140,90)); [R(c,120+i*150,480-h,86,h,14,q) for i,(h,q) in enumerate(((90,(255,110,110)),(130,(120,200,255)),(70,(255,215,90)),(110,(140,220,150)),(150,(190,150,255)),(80,(255,160,90))))]
        for i in range(24): F(c,90+(i%12)*82,560+(i//12)*70,7,7,BK,.25)
        R(c,-30,1230,1140,64,12,(215,150,95)); R(c,-30,1290,1140,800,0,(150,95,62)); [L_(c,((0,1400+i*150),(W,1400+i*150)),BK,5,.25) for i in range(4)]
    return Bild(f)
W1,W2,W3,W4=werk((110,170,180),0),werk((230,150,120),0),werk((140,130,200),0),werk((120,185,140),0)
def rad(n,r,k):
    def f(c):
        c.new_path()
        for i in range(n):
            a=i*TAU/n; s=TAU/n
            for q,rr_ in ((-.30,r),(-.18,r+34),(.18,r+34),(.30,r)): c.line_to(rr_*math.cos(a+q*s),rr_*math.sin(a+q*s))
        c.close_path(); st(c,k); O(c,0,0,r*.62,r*.62,lt(k,.3),7); O(c,0,0,r*.2,r*.2,(60,54,80),7); [O(c,r*.41*math.cos(j*TAU/5),r*.41*math.sin(j*TAU/5),r*.10,r*.10,dk(k),6) for j in range(5)]
    return f
G1,G2,G3=rad(12,132,(255,200,80)),rad(12,132,(255,120,110)),rad(12,132,(110,200,255))
def g3(o): return (540+(330*o if o<0 else 260*o),700+ (-150*abs(o)**1.2 if o<0 else 520*o*o),o*1.6)
def a1(c,im,t,o):
    W1(im); f=1 if o<0 else 1; w=t*.9*(1 if o<0 else 0)+(o*3 if o>0 else 0); setz(c,G1,(300,890,w)); setz(c,G2,(780,890,-w+.1)); p=g3(o); bot(c,540,1190,.72,BL,((p[0]-540)/300,-.9),"worry" if o<0 else "shock",t); setz(c,G3,p); fx(c,o,540,740,(255,215,90),40); knall(c,o-.15,"KLONK!",760,560)
def hamm(c): R(c,-22,-20,44,380,18,(200,130,75)); R(c,-120,-90,240,120,26,(150,158,185)); rr(c,-100,-74,200,20,10); col(c,WI,.45); c.fill()
def hm(o): a=-1.5*abs(o)**.9 if o<0 else -.9*math.sin(min(o,.7)*2.2); return a
PV=(850,1010)
def hpo(o): a=hm(o)-math.pi/2; r=340; return (PV[0]+r*math.sin(a),PV[1]-r*math.cos(a)+0,a)
def ham_k(c): c.save(); c.rotate(0); hamm(c); c.restore()
def hd(o): a=-1.25*min(1,(-o)/1.1)**.8 if o<0 else -.75*math.sin(min(o,.8)*2.0); w=-math.pi/2-a*1.0; return a
def hp2(o):
    a=1.25*min(1.,(-o)/1.0)**1.6 if o<0 else .7*math.sin(min(o,.8)*2.); th=-math.pi/2+a; r=340; return (PV[0]+r*math.sin(th),PV[1]-r*math.cos(th),th)
def a2(c,im,t,o):
    W2(im); p=hp2(o); nail=1110 if o<0 else 1150; bx=PV[0]-340; R(c,bx-170,1160,340,76,12,(235,180,110)); R(c,bx-9,nail-30,18,90,4,(210,214,230)); R(c,bx-32,nail-40,64,20,6,(210,214,230)); R(c,bx-170,1166,340,70,12,(235,180,110)); bot(c,880,1060,.8,OR,(-.9,.3),"ok" if o<-.5 else "worry" if o<0 else "happy",t); setz(c,ham_k,p); arm(c,930,1190,PV[0]-10,PV[1]+0,OR,-.3); fx(c,o,bx,1080,(255,215,90),34); knall(c,o,"BÄM!",330,760)
def schl(c): O(c,-190,0,82,82,(255,205,80)); O(c,-190,0,34,34,(110,100,160)); R(c,-118,-22,260,44,10,(255,205,80)); [R(c,x,14,28,h,6,(255,205,80)) for x,h in ((40,50),(86,64))]; rr(c,-108,-16,240,14,6); col(c,WI,.45); c.fill()
def kp(o): return (560+(260*o if o<0 else 0),800+(40*math.sin(o*3.4) if o<0 else 0),.10*math.sin(o*3.4) if o<0 else 0)
def a3(c,im,t,o):
    W3(im); op=io((o-.35)/.5); R(c,600,560,460,670,20,(70,60,100)); c.save(); c.translate(1060,0); c.scale(1-.45*op,1); c.translate(-1060,0); R(c,600,560,460,670,20,(255,150,110)); R(c,650,620,360,250,18,(255,175,135)); R(c,650,920,360,250,18,(255,175,135)); R(c,610,730,120,150,30,(235,238,250)); R(c,646,782,60,36,8,(60,54,80)); c.restore()
    p=kp(o); bot(c,215,1090,.95,PI_,((p[0]-215)/400,-.6),"worry" if o<0 else "happy",t)
    if o<.35: q=min(1,max(0,o)/.3); c.save(); c.translate(p[0],p[1]); c.rotate(p[2]); c.scale(1,1-1.7*q if q<1 else -.7); schl(c); c.restore()
    arm(c,300,1220,p[0]-190,p[1]+70,PI_,.15); fx(c,o,650,800,(255,215,90),30); knall(c,o-.35,"KLICK!",400,560,GR)
def akku(c): R(c,-66,-150,132,290,26,(80,215,130)); R(c,-30,-182,60,36,10,(235,238,250)); R(c,-66,60,132,80,20,(50,54,80)); Pf(c,((14,-120),(-34,-28),(-4,-28),(-14,36),(34,-56),(4,-56)),(255,230,90),7)
def ap(o): return (540+(60*math.sin(o*3.2) if o<0 else 0),850+(300*o-40*o*o if o<0 else 0) if o<.12 else 850-1500*(o-.12)+2100*(o-.12)**2,(.18*math.sin(o*3.2) if o<0 else max(0,o-.12)*5))
def a4(c,im,t,o):
    W4(im); p=ap(o); ch=0<=o<.12; bot(c,235,1150,.85,GN,(.7,-.5),"worry" if o<0 else "shock",t); R(c,390,820,300,412,44,(255,150,80)); R(c,440,700,200,340,24,(50,44,70)); R(c,425,1090,230,100,20,(24,22,48)); [ (rr(c,440+i*42,1108,34,64,6),col(c,GR if (o>=0) else (255,80,90) if i==0 else (60,56,90)),c.fill()) for i in range(5)]; setz(c,akku,p); R(c,390,1010,300,60,10,(255,150,80)); fx(c,o,540,860,(120,255,170),40); knall(c,o-.12,"BOING!",790,640)
SZ=[Sc("wenn das Zahnrad passt",a1,ziel((G3,g3(0))),1.1,BL),Sc("wenn der Hammer trifft",a2,ziel((ham_k,hp2(0))),1.1,OR),Sc("wenn der Schlüssel steckt",a3,ziel((schl,kp(0))),1.3,PI_),Sc("wenn der Akku sitzt",a4,ziel((akku,ap(0))),1.2,GN)]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("cartoon_werkstatt",0,0)
