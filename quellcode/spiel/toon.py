from spiel import *
LW=9
def st(c,k=None,lw=LW,a=1):
    """fuellen + dicke Kontur"""
    c.set_line_join(1); c.set_line_cap(1)
    if k is not None: col(c,k,a); c.fill_preserve()
    col(c,BK); c.set_line_width(lw); c.stroke()
def R(c,x,y,w,h,r,k,lw=LW): rr(c,x,y,w,h,r); st(c,k,lw)
def O(c,x,y,a,b,k,lw=LW): c.save(); c.translate(x,y); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,TAU); c.restore(); st(c,k,lw)
def Pf(c,P,k,lw=LW): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); st(c,k,lw)
def F(c,x,y,a,b,k,al=1): c.save(); c.translate(x,y); c.scale(a,b); c.new_path(); c.arc(0,0,1,0,TAU); c.restore(); col(c,k,al); c.fill()
def L_(c,P,k,w,al=1): c.new_path(); [c.line_to(*p) for p in P]; c.set_line_cap(1); c.set_line_join(1); col(c,k,al); c.set_line_width(w); c.stroke()
def dk(k,f=.72): return tuple(int(v*f) for v in k)
def lt(k,f=.4): return tuple(int(v+(255-v)*f) for v in k)
def arm(c,x0,y0,x1,y1,k,b=.25,hand=True,w=34):
    mx,my=(x0+x1)/2-(y1-y0)*b,(y0+y1)/2+(x1-x0)*b
    for kk,ww in ((BK,w+16),(k,w)): c.new_path(); c.move_to(x0,y0); c.curve_to(mx,my,mx,my,x1,y1); c.set_line_cap(1); col(c,kk); c.set_line_width(ww); c.stroke()
    if hand: O(c,x1,y1,30,30,lt(k,.55)); L_(c,((x1-10,y1-14),(x1-8,y1+4)),BK,5); L_(c,((x1+9,y1-14),(x1+9,y1+4)),BK,5)
def bot(c,x,y,s,k,look=(0,0),mood="ok",t=0,body=True):
    c.save(); c.translate(x,y+4*math.sin(t*4)); c.scale(s,s)
    if body: R(c,-100,70,200,1100,58,k); rr(c,-60,130,120,84,22); st(c,dk(k),7); F(c,-24,172,13,13,(255,90,100)); F(c,16,172,13,13,(255,215,80)); R(c,-34,56,68,34,10,dk(k,.6),7)
    L_(c,((0,-118),(0,-168)),BK,18); O(c,0,-182,22,22,(255,215,80) if mood!="shock" else (255,70,90)); [R(c,q*140-20,-56,40,76,14,dk(k),8) for q in (-1,1)]; R(c,-134,-124,268,200,66,k); rr(c,-104,-112,170,18,9); col(c,WI,.35); c.fill(); R(c,-104,-88,208,136,44,(24,22,48),7)
    e=(110,240,255); dx,dy=look[0]*18,look[1]*14
    if mood=="happy": [ (c.new_path(),c.arc(q*48,-14,24,TAU*.54,TAU*.96),col(c,e),c.set_line_width(13),c.set_line_cap(1),c.stroke()) for q in (-1,1)]; c.new_path(); c.arc(0,4,24,.1,math.pi-.1); c.close_path(); col(c,e); c.fill()
    elif mood=="shock": [F(c,q*48,-26,27,31,e) for q in (-1,1)]; [F(c,q*48+dx*.6,-26+dy*.6,9,10,(24,22,48)) for q in (-1,1)]; F(c,0,25,13,16,e)
    else:
        [F(c,q*48+dx,-26+dy,19,27,e) for q in (-1,1)]; [F(c,q*48+dx+6,-35+dy,6,7,WI) for q in (-1,1)]
        if mood=="worry": L_(c,[(-34+i*8.5,24+(6 if i%2 else -4)) for i in range(9)],e,8); [L_(c,((q*74,-66),(q*32,-76)),e,8) for q in (-1,1)]
        else: c.new_path(); c.arc(0,12,18,.3,math.pi-.3); col(c,e); c.set_line_width(8); c.stroke()
    c.restore()
class Bild:
    """statischer Hintergrund, einmal gemalt"""
    def __init__(s,f): s.f=f; s.a=None
    def __call__(s,im):
        if s.a is None: s.a=np.zeros((H,W,4),np.uint8); s.a[...,3]=255; q=C.ImageSurface(C.FORMAT_RGB24,W,H,data=s.a,stride=W*4); s.f(C.Context(q)); q.flush()
        im[...]=s.a
def ziel(*M):
    """[(zeichenfunktion,pose)] -> Konturen"""
    O_=[]
    for d,p in M: s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); setz(c,d,p); s.flush(); a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[...,3]; O_+=kontur(a)
    return O_
def setz(c,d,p): c.save(); c.translate(p[0],p[1]); c.rotate(p[2] if len(p)>2 else 0); s=p[3] if len(p)>3 else 1; c.scale(s,s); d(c); c.restore()
def sterne(c,n=60,y1=1000,s=3):
    r=random.Random(s); [F(c,r.uniform(0,W),r.uniform(180,y1),(q:=r.uniform(2,5)),q,(255,245,220),r.uniform(.4,.9)) for _ in range(n)]
def stadt(c,y,k1,k2,seed=4,h=(160,420),lw=8):
    r=random.Random(seed); x=-40
    while x<W+40:
        w=r.randint(130,210); hh=r.randint(*h); R(c,x,y-hh,w,hh+60,14,k1,lw)
        for i in range(int((w-40)/44)):
            for j in range(int(hh/64)):
                if r.random()<.55: rr(c,x+26+i*44,y-hh+30+j*60,22,32,4); col(c,k2 if r.random()<.7 else (150,220,255)); c.fill()
        x+=w-4
def strahlen(c,x,y,k,n=16,a=.10,t=0):
    for i in range(n): q=i*TAU/n+t*.15; c.new_path(); c.move_to(x,y); c.line_to(x+1700*math.cos(q-.09),y+1700*math.sin(q-.09)); c.line_to(x+1700*math.cos(q+.09),y+1700*math.sin(q+.09)); c.close_path(); col(c,k,a); c.fill()
def fx(c,o,x,y,k,n=36,g=1400,up=300):
    if o>0: ring(c,x,y,o/.5,300,WI,18); parts(c,x,y,o,n,800,[k,WI,(255,215,80)],7,g,.9,up=up)
def knall(c,o,s,x,y,k=(255,225,70),size=110):
    if o>0: q=back(o/.15); c.save(); c.translate(x,y); c.rotate(-.1); c.scale(q,q); otext(c,s,0,30,size,k,18); c.restore()
