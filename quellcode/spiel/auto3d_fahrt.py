from drei import *
def enten(c,b,t,o,ph):
    if ph: return
    s=lade('ente')
    for i in range(4): f=max(0,o-.1); x=-2.6+t*.62-i*.85+(f*f*6 if f else 0)*(1 if i%2 else -1); h=abs(math.sin(t*7+i))*.12+(math.sin(min(1,f/.7)*math.pi)*1.6 if f else 0); px,py=proj(x,2.75+(f*1.5),h); blit(b,s,px,py,85,190*.68)
def b3(c,b,t,o):
    v=3.9; b[...,:3]=lade('b3'); ds=o*v; x,y,a=pfad.B3.pos(min(ds,4)); w=.0 if o<0 else .05*math.sin(o*9)*math.exp(-o*2); 
    if ds<3.4: auto(b,'blau',x,y,a,.17)
    else: e=(ds-3.4)/v; (auto(b,'blau',0,.6+ds,a,.17-14*e*e,max(0,1-e/.16)) if e<.16 else None)
    e=o-(3.4/v)-.08
    if e>0: X,Y=proj(0,4.6); [disc_(c,X+(i-9.5)*22*(1+e*2),Y-(520*e-1100*e*e)*(1-abs(i-9.5)/11),max(0,24-22*e),(225,245,255),.95) for i in range(20)]; ring(c,X,Y,e/.7,300,(225,245,255),18); ruf(c,e,"PLATSCH!",620,640,(150,225,255))
def b2x(c,b,t,o,ph):
    if ph and -.9<o<.35: r=random.Random(int(t*30)); [disc_(c,*proj(r.uniform(-2,2),r.uniform(-1.3,1.3),r.uniform(.2,2.6)),r.uniform(6,24),(235,250,255),.6) for _ in range(26)]
def b4x(c,b,t,o,ph):
    if ph and o>.45: ruf(c,o-.45,"ZIEL!",420,640,GR); [parts(c,*proj(1.2,s*1.8,2.6),o-.45,34,700,[(255,90,120),(255,215,80),(90,200,255)],9+s,900,.9,up=200) for s in (-1,1)]
SZ=[Sc("genau vor der Haltelinie",fahr(pfad.B1,'b1','blau',4.0,2.5,enten,kn=("QUAAAK!",620,650)),autoziel('blau',36,0,-1.2),1.4,(130,215,170)),
 Sc("mitten in der Waschanlage",fahr(pfad.B2,'b2','blau',4.0,7,b2x,'b2_f'),autoziel('blau',0,0,0),1.1,(255,214,150)),
 Sc("mitten auf der Fähre",b3,autoziel('blau',36,0,.6,.17),1.5,(40,150,225)),
 Sc("genau an der Ziellinie",fahr(pfad.B4,'b4','blau',5.0,5.6,b4x,'b4_f',kn=("",0,0)),autoziel('blau',0,1.2,0),1.2,(255,170,140))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("auto3d_fahrt",1,1,.46)
