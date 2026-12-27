from toon import *
OR,BL,PI_,GN,VI=(255,140,60),(80,150,255),(255,110,170),(80,205,140),(165,120,255)
def kueche(k1,k2,th=1230):
    def f(c):
        c.set_source(grad(0,0,0,H,(0,k1),(1,lt(k1,.25)))); c.paint()
        for i in range(10):
            for j in range(11): rr(c,i*120-50,j*120-20,112,112,10); col(c,WI,.10); c.fill()
        R(c,0-20,470,250,300,18,k2); L_(c,((190,600),(190,650)),BK,12); R(c,850,470,260,300,18,k2); L_(c,((890,600),(890,650)),BK,12); R(c,-30,th,1140,60,14,(255,235,205)); R(c,-30,th+56,1140,800,0,dk(k2,.9)); [R(c,40+i*350,th+110,310,420,20,k2) for i in range(3)]
    return Bild(f)
K1,K2,K3,K4=kueche((120,210,215),(255,170,110)),kueche((255,205,140),(120,170,230)),kueche((190,170,250),(255,215,120)),kueche((255,170,170),(110,200,170))
def brot(c): c.new_path(); c.move_to(-85,100); c.line_to(-85,-15); c.curve_to(-140,-45,-110,-115,-40,-108); c.line_to(40,-108); c.curve_to(110,-115,140,-45,85,-15); c.line_to(85,100); c.close_path(); st(c,(235,165,85)); c.save(); c.scale(.8,.8); c.new_path(); c.move_to(-85,100); c.line_to(-85,-15); c.curve_to(-140,-45,-110,-115,-40,-108); c.line_to(40,-108); c.curve_to(110,-115,140,-45,85,-15); c.line_to(85,100); c.close_path(); col(c,(255,220,150)); c.fill(); c.restore(); R(c,-28,-34,56,50,10,(255,240,130),7)
def bp(o): 
    u=o+.55; y=1140-1290*u+1000*u*u if u>0 else 1140; 
    return (400,min(y,1140),0 if u<0 or y>=1140 else o*2.2)
def a1(c,im,t,o):
    K1(im); p=bp(o); bot(c,760,1010,.95,OR,((p[0]-760)/380,(p[1]-1000)/420),"worry" if o<-.5 else "shock" if o<.3 else "happy",t); R(c,-30,1230,1140,60,14,(255,235,205)); R(c,-30,1286,1140,800,0,(230,153,99)); sh=5*math.sin(t*70) if -1.4<o<-.55 else 0
    setz(c,brot,p); R(c,225+sh,1050,350,190,54,(255,90,100)); rr(c,260+sh,1080,190,18,9); col(c,WI,.4); c.fill(); lev=1090 if o<-.55 else 1070; R(c,572+sh,lev,44,28,10,(255,215,80)); F(c,520+sh,1170,20,20,(255,215,80)); L_(c,((250,1052),(550,1052)),BK,14); fx(c,o,400,p[1],(255,190,100),24,1500,200)
    if o<-.55: steam_(c,400,1040,t)
def steam_(c,x,y,t): [L_(c,[(x+(i-1)*70+12*math.sin(j*.9+t*6+i),y-20-j*14) for j in range(7)],WI,9,.6) for i in range(3)]
def stecker(c): L_(c,((-150,0),(-420,20)),BK,36); L_(c,((-150,0),(-420,20)),(70,76,110),20); stk(c)
def stk(c): R(c,-160,-70,130,140,34,(250,250,255)); R(c,-36,-52,40,104,12,(225,228,240)); [R(c,0,s*28-9,78,18,6,(200,205,220),7) for s in (-1,1)]
def sp_(o): d=(-o)*150+(26*abs(math.sin(o*5))) if o<0 else 330*min(1,max(0,(o-.12))/.35)**.7; j=0 if o>0 else 34*math.sin(o*4.2); return (690-d,800+j,(.10*math.sin(o*4.2) if o<0 else -.5*min(1,max(0,o-.12)/.35)))
def a2(c,im,t,o):
    K2(im); R(c,748,660,220,280,40,(250,250,255)); O(c,858,800,82,82,(232,236,246)); [F(c,858-30,800+s*28,13,13,BK) for s in (-1,1)]; p=sp_(o); on=0<=o<.18; bot(c,240,1130,.95,GN,((p[0]-240)/450,-.7),"worry" if o<0 else "shock",t); setz(c,stecker,p); arm(c,320,1270,p[0]-110,p[1]+66,GN,.12)
    if on or (o>.18 and int(o*30)%3==0 and o<.6): [Pf(c,[(858+math.cos(a)*(90+30*(i%2)),800+math.sin(a)*(90+30*(i%2))) for i,a in ()] or ((900,600),(870,690),(905,690),(880,760),(960,660),(920,660),(940,600)),(255,225,70))]
    fx(c,o,770,800,(255,225,70),44,900,100); knall(c,o-.12,"BZZT!",560,600)
def handy(c): R(c,-70,-135,140,270,28,(60,64,92)); rr(c,-56,-116,112,232,16); c.set_source(grad(0,-116,0,116,(0,(255,110,170)),(1,(110,130,255)))); c.fill(); rr(c,-22,-108,44,12,6); col(c,BK); c.fill(); F(c,0,20,30,30,WI,.35)
def hp(o): return (560,860+(620*(o+0)+330*o*o if o>-1.05 else -290),-.12+o*2.0 if o>-1.05 else -2.22)
def a3(c,im,t,o):
    K3(im); p=hp(o); hx=560; bot(c,250,1090,1.0,VI,((p[0]-250)/330,(p[1]-1060)/330),"shock" if -1.05<o else "ok",t); arm(c,330,1240,470+(20 if o>0 else 0),985 if o<0 else 930,VI,.2)
    if p[1]<1190: setz(c,handy,p)
    else: setz(c,handy,(560,1185,1.5)); [L_(c,((560,1185),(560+math.cos(a)*60,1185+math.sin(a)*36)),WI,6) for a in (.2,1.4,2.5,3.6,5)]
    if p[1]>=1190: knall(c,o-.36,"KNACK!",700,1010); fx(c,o-.36,560,1190,(150,220,255),30)
def tasse(c): R(c,60,-60,74,92,34,None,30); L_(c,((0,0),(0,0)),BK,1); rr(c,60,-60,74,92,34); col(c,(255,110,120)); c.set_line_width(14); c.stroke(); R(c,-84,-88,168,176,34,(255,110,120)); O(c,0,-86,84,20,(120,70,45)); rr(c,-62,-50,18,100,9); col(c,WI,.5); c.fill()
def tp(o):
    x=560+430*o-(40*o*abs(o) if o<0 else 0); 
    if x<1000: return (x,1142,0)
    e=(x-1000)/430; return (x,1142+1500*e*e,e*4)
def a4(c,im,t,o):
    K4(im); p=tp(o); bot(c,250,960,.95,PI_,((p[0]-250)/350,.4),"ok" if o<-.4 else "worry" if o<.5 else "shock",t); R(c,-30,1230,1080,60,14,(255,235,205)); R(c,-30,1286,1050,800,0,(110,200,170)); F(c,560,1232,120,13,(200,150,100)); [L_(c,((p[0]-130-i*26,1090+i*40),(p[0]-220-i*40,1090+i*40)),WI,8,.7) for i in range(3) if p[1]<1200]; setz(c,tasse,p); steam_(c,p[0],p[1]-90,t) if p[1]<1200 else None; fx(c,o,560,1140,(255,120,130),20)
    if o>1.0: knall(c,o-1.0,"NEIN!",620,700)
SZ=[Sc("wenn der Toast passt",a1,ziel((brot,bp(0))),1.1,OR),Sc("wenn der Stecker drin ist",a2,ziel((stk,sp_(0))),1.1,GN),Sc("wenn du das Handy fängst",a3,ziel((handy,hp(0))),1.1,VI),Sc("wenn die Tasse richtig steht",a4,ziel((tasse,tp(0))),1.4,PI_)]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("cartoon_alltag",1,1)
