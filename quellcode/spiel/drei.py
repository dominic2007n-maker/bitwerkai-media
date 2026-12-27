from spiel import *; import pfad
def mk3(s): return s
SD=None
def sonne():
    """Schattenversatz je Hoehe (Sonne 48,8,-20 Grad)"""
    ax,ay,az=[math.radians(v) for v in (48,8,-20)]; cx,sx,cy_,sy,cz,sz=math.cos(ax),math.sin(ax),math.cos(ay),math.sin(ay),math.cos(az),math.sin(az)
    # R=Rz*Ry*Rx auf (0,0,-1)
    v=np.array([0,sx,-cx]); v=np.array([cy_*v[0]+sy*v[2],v[1],-sy*v[0]+cy_*v[2]]); v=np.array([cz*v[0]-sz*v[1],sz*v[0]+cz*v[1],v[2]]); return v[0]/-v[2],v[1]/-v[2]
SHX,SHY=sonne()
def geg(b,fn,x,y,z,cy=.5,sh=True,al=1,rot=0,sc=1,gz=0,hsch=1):
    """Gegenstand-Sprite an Weltpunkt; Schatten am Boden gz"""
    s=lade(fn)
    if sh: q=lade(fn+'_s'); h=max(0,z-gz)-1.0; px,py=proj(x+SHX*h,y+SHY*h,gz); blit(b,q,px,py,None,q.shape[0]*cy,al=al*hsch*max(.35,1-max(0,z-gz)*.09))
    px,py=proj(x,y,z); blit(b,s,px,py,None,s.shape[0]*cy,sc,rot,al)
def auto(b,k,x,y,yaw,z=0,al=1):
    i=round(math.degrees(yaw)/2.5)%144
    s=None
    for d in (0,1,-1,2,-2):
        try: s=lade(f'{k}_{(i+d)%144:03d}'); break
        except AssertionError: pass
    px,py=proj(x,y,z); blit(b,s,px,py,300,280,al=al)
def zmask(fn,px,py,ax,ay): m=lade(fn)[...,3]; a=np.zeros((H,W),np.uint8); s=cv2.merge([m,m,m,m]); q=np.zeros((H,W,4),np.uint8); blit(q,s,px,py,ax,ay); return kontur(q[...,0])
def autoziel(k,yi,x,y,z=0): px,py=proj(x,y,z); return zmask(f'{k}_m{yi:03d}',px,py,300,280)
def gziel(fn,x,y,z,cy): px,py=proj(x,y,z); a=lade(fn); return zmask(fn,px,py,a.shape[1]/2,a.shape[0]*cy)
def rauch(c,o,x,y,n=12,sp=1,k=(255,255,255)):
    if o<=0 or o>1.1: return
    r=random.Random(5); [disc_(c,x+math.cos(a:=r.uniform(0,TAU))*170*sp*expo(o)*r.uniform(.4,1),y+math.sin(a)*90*sp*expo(o)-60*o,r.uniform(26,58)*(.5+o)*max(0,1-o/1.1)**.5,k,.75*max(0,1-o/1.1)) for _ in range(n)]
def disc_(c,x,y,r,k,a=1): c.new_path(); c.arc(x,y,max(.1,r),0,TAU); col(c,k,a); c.fill()
def funk(c,o,x,y,k=(255,215,80),n=40): 
    if o>0: ring(c,x,y,o/.5,320,WI,20); parts(c,x,y,o,n,850,[k,WI,(255,110,130)],7,1300,.95,up=330)
def ruf(c,o,s,x,y,k=(255,225,70),size=112):
    if o>0: q=back(o/.15); c.save(); c.translate(x,y); c.rotate(-.08); c.scale(q,q); otext(c,s,0,30,size,k,18); c.restore()
def spur(c,W_,ds0,ds1,off=.62):
    """Reifenspuren entlang des Wegs"""
    for s in (-1,1):
        c.new_path()
        for i in range(24): q=ds0+(ds1-ds0)*i/23; x,y,a=W_.pos(q); c.line_to(*proj(x-math.sin(a)*off*s,y+math.cos(a)*off*s))
        col(c,(20,20,30),.32); c.set_line_width(17); c.set_line_cap(1); c.stroke()
def fahr(W_,bg,k,v,crash,extra=None,vor=None,yawf=None,kn=None,v2=None,ease=.0):
    """Auto faehrt Weg; crash = Weg nach dem Ziel bis zum Aufprall"""
    tc=crash/v
    def z(c,b,t,o):
        b[...,:3]=lade(bg); ds=o*v if o<tc else crash; x,y,a=W_.pos(ds)
        if yawf: a=yawf(o if o<tc else tc)
        if extra: extra(c,b,t,o,0)
        spur(c,W_,0,ds) if o>.05 else None; 
        q=o-tc; jx=.10*math.exp(-q*9)*math.sin(q*60) if q>0 else 0; auto(b,k,x+jx,y,a)
        if vor and (not vor.startswith('a2') or y>-1.2): blit(b,lade(vor),540,960)
        if o<0: px,py=proj(x-math.cos(a)*2.1,y-math.sin(a)*2.1); [disc_(c,px-math.sin(i)*8,py-14-i*7,(9+i*4),WI,.35*(1-i/5)) for i in range(5) if (t*9+i)%2<1.3]
        if extra: extra(c,b,t,o,1)
        if q>0: X,Y=proj(x+math.cos(a)*2*(1 if not kn or not kn[3:] else kn[3]),y+math.sin(a)*2*(1 if not kn or not kn[3:] else kn[3]),.6); rauch(c,q,X,Y); funk(c,q,X,Y,n=30); ruf(c,q,kn[0] if kn else "RUMMS!",kn[1] if kn else 760,kn[2] if kn else 690)
    return z
