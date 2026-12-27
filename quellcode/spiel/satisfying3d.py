from drei import *; from kueche3d import fall,huepf
def e2(c,b,t,o):
    b[...,:3]=lade('e2'); q=-o; h=(.9*min(1,q*1.2) if o<0 else 0); x,y=(q*1.9,q*1.4*math.sin(q*1.1+.4)) if o<0 else (-3.2*max(0,o-.1),-1.0*max(0,o-.1)); h=h if o<0 else 1.2*math.sin(min(1,max(0,o-.1)/.8)*math.pi); r=.35*math.sin(q*1.4) if o<0 else -1.2*max(0,o-.1); geg(b,'teil',x,y,h+.002,.5,rot=r,gz=0 if (abs(x)<.2) else .42,hsch=.7); X,Y=proj(0,0,.4); funk(c,o,X,Y,(255,170,80),40); ruf(c,o-.25,"VORBEI!",760,560)
def e3(c,b,t,o):
    b[...,:3]=lade('e3'); v=4.6; 
    for i in range(7,0,-1): x,y,a=pfad.E3.pos((o-.022*i)*v); disc_(c,*proj(x,y,.7),58-i*4,(255,90,110),.07)
    x,y,a=pfad.E3.pos(o*v); geg(b,'kugel',x,y,.16,.66,gz=.16-1.0+1.0,hsch=1); s=(o*v)%1.6
    X,Y=proj(0,0,.6); funk(c,o,X,Y,(255,200,60),40); ruf(c,o-.2,"ZACK!",770,640)
LO=[proj(-.98,-.98,1.9),proj(.98,-.98,1.9),proj(.98,.98,1.9)]
def e4(c,b,t,o):
    b[...,:3]=lade('e4'); zz=1.9-o*1.9 if o<0 else 1.9-1.9*o-6*o*o; w=.55*math.sin(o*2.9)*(cl(-o/1.1)) if o<0 else 0; y=w*.7
    if o<0 and zz-1.7>1.9: geg(b,'wuerfel',w,y,zz,.35,gz=1.9,hsch=.0)
    elif zz>.0:
        a=np.zeros((H,W,4),np.uint8); s=lade('wuerfel'); px,py=proj(0,0,zz); blit(a,s,px,py,None,s.shape[0]*.35); m=np.zeros((H,W),np.uint8); L,F_,R_=[(int(p[0]),int(p[1])) for p in LO]; cv2.fillPoly(m,[np.array([(L[0],0),L,F_,R_,(R_[0],0)],np.int32)],255,cv2.LINE_AA); b0=b[...,:3].copy(); 
        blit(b,s,px,py,None,s.shape[0]*.35); mm=cv2.merge([m]*3); b[...,:3]=cv2.add(cv2.multiply(b[...,:3],mm,scale=1/255),cv2.multiply(b0,255-mm,scale=1/255))
    X,Y=proj(0,0,1.9); funk(c,o,X,Y,(255,215,80),40); ruf(c,o-.2,"PLUMPS!",600,620)
TOPW=[proj(x,y,1.9) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))]
def tkont():
    P=TOPW+TOPW[:1]; O_=[]
    for a,b_ in zip(P,P[1:]): n=max(2,round(math.dist(a,b_)/33)); O_+=[(a[0]+(b_[0]-a[0])*i/n,a[1]+(b_[1]-a[1])*i/n) for i in range(n)]
    return [np.array(O_)]
SZ=[Sc("wenn der Turm fertig ist",fall('e1','stein',2.85,.5,1.8,.6,2.6,huepf(-1.8,2.4,3.0,12,-2),"UPS!",330,560),gziel('stein',0,0,2.85,.5),1.2,(205,190,255)),
 Sc("wenn das Puzzle passt",e2,gziel('teil',0,0,0,.5),1.2,(120,205,215)),Sc("wenn die Kugel im Ring ist",e3,gziel('kugel',0,0,.16,.66),1.1,(255,205,190)),Sc("wenn der Würfel bündig ist",e4,tkont(),1.2,(150,225,195))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("satisfying3d",1,2)
