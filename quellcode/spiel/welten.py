from bl import *; import pfad
from autos import haus,hecke,laterne,G
YE=(255,196,50); STL=(205,212,228)
def spr(n,bau,size,cy=.5,shadow=True,mask=None):
    """n: Objekt; n_s: Schatten; n_m: Maske"""
    reset(samples=24); e=empty((0,0,0)); bau(e)
    sprite(f'r/{n}.png',e,size,None,'ohne',cy=cy)
    if shadow: sprite(f'r/{n}_s.png',e,(size[0]+260,size[1]),None,'nur',cy=cy,lift=1.0)
    if mask: 
        for o in list(bpy.context.scene.objects):
            if o.type=='MESH': bpy.data.objects.remove(o)
        e=empty((0,0,0)); mask(e); sprite(f'r/{n}_m.png',e,size,None,'ohne',sam=8,cy=cy)
# ---- Baustelle
def container(e): 
    k=mat((255,90,70),.5); box((3.3,1.5,1.35),k,(0,0,0),.05,e); [box((.09,1.54,1.16),mat((225,66,52),.5),(-1.5+i*.3,0,.1),.02,e) for i in range(11)]; [box((3.34,.12,.12),mat((255,130,105),.5),(0,s*.72,z),.02,e) for s in (-1,1) for z in (0,1.25)]
def seile(e,z=1.35,dx=1.3,dy=.6,h=1.3):
    for x in (-dx,dx):
        for y in (-dy,dy): v=Vector((-x,-y,h)); o=cyl(.025,v.length,mat((60,64,84),.5),(x,y,z),0,e); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    box((.4,.3,.3),mat(YE,.5),(0,0,z+h),.06,e); cyl(.03,9,mat((60,64,84),.5),(0,0,z+h+.3),0,e)
def cont_s(e): container(e); seile(e)
def laster(e,x=0,y=0):
    d=mat((44,48,66),.6); box((5.0,1.2,.22),d,(-.1,y,.55),.04,e); box((3.6,1.6,.16),mat((90,96,120),.6),(-.75,y,.74),.03,e); c=mat((70,150,255),.3,0,1); box((1.25,1.6,1.55),c,(1.85,y,.52),.14,e,taper=.94); box((.5,1.42,.62),mat((28,38,60),.08,0,1),(2.27,y,1.28),.06,e); box((.7,1.64,.55),mat((28,38,60),.08,0,1),(1.85,y,1.32),.05,e); [box((.08,.3,.16),mat((255,250,225),.2,emit=1.2),(2.48,y+s*.5,.75),.04,e) for s in (-1,1)]; box((.1,1.5,.2),d,(2.5,y,.5),.03,e)
    [wheel(e,q,y+s*.74,.38,.3) for q in (-2.0,-1.1,1.85) for s in (-1,1)]
def zaun(y): [ (box((1.7,.08,.5),mat((255,255,255) if i%2 else (255,90,70),.6),(-9+i*1.8,y,.35),.02),box((.08,.3,.5),mat((90,96,120),.6),(-9+i*1.8,y,0),0)) for i in range(11)]
def c1(): reset(); ground(G(240,205,150)); rect(0,0,60,3.4,G(150,140,130),.004); zaun(3.3); [box((1.5,.9,.5),mat(k,.6),(x,y,z),.05) for x,y,z,k in ((-4.6,5.2,0,(200,120,80)),(-4.4,5.2,.5,(215,135,90)),(-3,5.4,0,(200,120,80)))]; [cyl(.35,.9,mat(k,.5),(x,y,0),.05) for x,y,k in ((2.2,5.2,(80,170,240)),(3,5.6,(255,200,60)),(2.9,4.7,(90,205,140)))]; cone(-2.6,-3); cone(.6,-3); cone(3.8,-3); tree(5.6,-5,1.2); box((3.2,2,1.7),mat((255,240,210),.6),(1.4,8.6,0),.08); hecke(-1,-5.4,7); scene('r/c1.png')
def dach(e): k=mat((255,95,80),.55); prism([(-1.75,0),(0,1.25),(1.75,0)],3.5,k,(0,0,0),.06,e); [box((.05,3.54,.05),mat((225,70,60),.6),(s*(1.75-i*.36)*1,0,i*.257+.03),0,e,(0,s*-.62*-1,0)) for s in (-1,1) for i in range(1,5)]; box((.5,.5,1.1),mat((240,235,230),.6),(.85,.8,.35),.04,e)
def dach_s(e): dach(e); seile(e,1.0,1.2,1.0,1.7)
def c2():
    reset(); ground(G(150,215,140)); box((3,3,2.0),mat((255,235,200),.6),(0,0,0),.05); w=mat((120,200,240),.1,0,1); [box((.06,.7,.7),w,(1.5,s*.75,.8),.02) for s in (-1,1)]; box((.8,.06,1.4),mat((90,150,230),.5),(.1,-1.5,0),.02); box((.6,.06,.6),w,(-.95,-1.5,.85),.02); box((.6,.06,.6),w,(1.0,-1.5,.85),.02); rect(.1,-4,1.1,5,G(225,215,200),.01); tree(-3.4,1.6,1.4); tree(3.2,3.4,1.2,(255,170,180)); tree(4.6,-1.6,1.1); hecke(-3.6,-2.2,3); [box((.7,.35,.25),mat((205,110,80),.7),(3+i%2*.75,-2.6-(i//2)*.4,0),.03) for i in range(6)]; cone(-2,-4); zaun(6); scene('r/c2.png')
def deckel(e): cyl(1.05,.16,mat((120,126,150),.45,.3),(0,0,0),.04,e,n=72); [torus(R_,.035,mat((86,92,116),.5),(0,0,.16),e) for R_ in (.85,.6)]; [box((.5,.07,.05),mat((86,92,116),.5),(.0+.24*math.cos(a),.24*math.sin(a),.15),.02,e,(0,0,a)) for a in (0,math.pi/3*2,math.pi/3*4)]; [cyl(.07,.03,mat((40,44,60),.6),(.95*math.cos(a)*.76,.95*math.sin(a)*.76,.145),0,e) for a in (.5,.5+math.pi)]
def c3():
    reset(); rect(0,0,80,80,G(108,114,138),0); disc(0,0,1.2,G(70,76,98),.006); disc(0,0,1.03,G(10,10,16),.01); [rect(x,3.2,1.6,.14,G(255,255,255),.012) for x in range(-12,12,3)]; [rect(x,-3.2,1.6,.14,G(255,255,255),.012) for x in range(-12,12,3)]; box((60,8,.16),G(225,215,205),(0,9,0),.04); box((60,8,.16),G(225,215,205),(0,-9.6,0),.04); [cone(x,y) for x,y in ((-1.9,1.9),(1.9,1.9),(1.9,-1.9),(-1.9,-2.1))]; haus(-1,8.4,(140,200,255),2.4); tree(3,6.4,1.2); tree(1.5,-7,1.2); laterne(-3.4,5.6); hecke(-3,-7.4,4); box((1.6,.1,.9),mat(YE,.5),(3.7,.2,.5),.03,rot=(0,0,-1.2)); [box((.08,.08,.6),mat((60,64,84),.5),(3.7+q*.22,.2-q*.6,0),0) for q in (-1,1)]; scene('r/c3.png')
def seg(e): box((2.5,2.6,.32),mat((225,228,240),.6),(0,0,0),.03,e); rect(0,0,2.5,2.0,mat((96,102,126),.9),.325,par=e); [rect(0,0,1.0,.1,mat((255,255,255),.9),.33,par=e)]; [box((2.5,.12,.34),mat((255,120,80),.5),(0,s*1.24,.32),.02,e) for s in (-1,1)]
def seg_s(e): seg(e); seile(e,.6,1.0,1.1,1.6)
def c4():
    reset(); ground(mat((50,165,225),.12,0,.3)); 
    for s in (-1,1): e=empty((s*(1.27+5),0,1.0)); box((10,2.6,.32),mat((225,228,240),.6),(0,0,0),.03,e); rect(0,0,10,2.0,mat((96,102,126),.9),.325,par=e); [rect(-4.5+i*1.8,0,1.0,.1,mat((255,255,255),.9),.33,par=e) for i in range(6)]; [box((10,.12,.34),mat((255,120,80),.5),(0,q*1.24,.32),.02,e) for q in (-1,1)]; box((.7,2.0,1.1),mat((200,205,222),.7),(s*2.0,0,-.1),.05)
    [box((2.4,2.4,.5),G(130,205,120),(x,y,-.25),.2) for x,y in ((-3.6,5),(4,6.4),(3.2,-5.6))]; tree(-3.6,5,1.2); tree(4,6.4,1.1); tree(3.2,-5.6,1.2); [rect(x,y,l,.05,mat((190,230,255),.5),.01) for x,y,l in ((-2,-3,1.6),(1,3.4,1.8),(-4.5,-5,1.3),(4.8,3.2,1.4),(-.4,6.6,1.4))]; prism([(-1,-.1),(-1.1,.3),(1.4,.3),(1.0,-.1)],.9,mat((250,250,252),.4),(-2,-4.6,0),.08,rot=(0,0,-.5)); scene('r/c4.png')
# ---- Kueche
def tisch(k,t): reset(); ground(G(*k)); cyl(3.3,.16,mat(t,.5),(0,0,0),.06,n=96)
def teller(z=.16,r=2.0): cyl(r*.7,.14,mat((250,250,252),.25,0,1),(0,0,z),.05,r2=r,n=96); return z+.14
def bun(e): sph(1.32,mat((235,150,65),.45,0,.3),(0,0,-.02),e,(1,1,.72),cut=0); r=random.Random(3); [sph(.065,mat((255,238,195),.5),(1.32*math.sin(a)*math.cos(b),1.32*math.sin(a)*math.sin(b),.72*1.32*math.cos(a)),e,(1.4,.8,.7),n=10) for a,b in [(r.uniform(.05,1.0),r.uniform(0,6.28)) for _ in range(34)]]
def obst(): [sph(.42,mat(k,.4,0,.6),(x,y,.40)) for x,y,k in ((-4.3,2.6,(255,90,80)),(-3.7,3.3,(255,170,50)),(-4.9,3.4,(120,205,80)))]
def flasche(x,y,k): cyl(.36,1.3,mat(k,.35,0,.6),(x,y,0),.1); cyl(.36,.4,mat(k,.35,0,.6),(x,y,1.28),.05,r2=.13); cyl(.13,.3,mat((255,255,255),.5),(x,y,1.6),.02)
def d1():
    tisch((255,190,110),(200,130,80)); z=teller(); cyl(1.3,.42,mat((235,150,65),.5),(0,0,z),.16,n=72); cyl(1.36,.30,mat((110,58,36),.8),(0,0,z+.42),.12,n=72); b=box((2.05,2.05,.07),mat((255,196,40),.4),(0,0,z+.72),.02,rot=(0,0,.4)); 
    me=bpy.data.meshes.new('sal'); n=72; V=[(0,0,0)]+[((1.42+.10*math.sin(i*TAU_/n*9))*math.cos(i*TAU_/n),(1.42+.10*math.sin(i*TAU_/n*9))*math.sin(i*TAU_/n),.05*math.sin(i*TAU_/n*13)) for i in range(n)]; me.from_pydata(V,[],[(0,1+i,1+(i+1)%n) for i in range(n)]); o=link(me,mat((110,200,70),.6),loc=(0,0,z+.86)); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.07; [cyl(.62,.12,mat((235,60,50),.35,0,.5),(.62*math.cos(a),.62*math.sin(a),z+.90),.04) for a in (.4,2.5,4.6)]; print('Z',z+1.02)
    flasche(-3.6,3.6,(235,50,45)); flasche(-2.7,4.3,(255,200,40)); [box((.16,1.5,.16),mat((255,205,90),.5),(3.4+i*.2,1.6-(i%3)*.3,.0+(i%2)*.16),.03,rot=(0,0,.3+i*.35)) for i in range(7)]; tree if 0 else None; cyl(.55,1.3,mat((255,90,120),.35,0,.6),(2.4,-4.4,0),.05,r2=.68); cyl(.06,1.6,mat((255,255,255),.4),(2.5,-4.4,1.0),.01); scene('r/d1.png')
TAU_=math.tau
def ei(e): o=sph(.72,mat((255,236,214),.45,0,.3),(0,0,.92),e,(1,1,1.28))
def d2(): tisch((150,215,225),(255,255,255)); cyl(1.15,.12,mat((90,150,255),.35,0,.7),(0,0,.16),.05,r2=1.25,n=72); cyl(.30,.45,mat((90,150,255),.35,0,.7),(0,0,.26),.04,r2=.24); cyl(.34,.55,mat((90,150,255),.35,0,.7),(0,0,.68),.05,r2=.74,n=72); cyl(.62,.03,mat((40,70,150),.6),(0,0,1.215),0); box((.36,2.4,.07),mat((220,225,238),.2,.7),(1.95,-.2,.17),.03); sph(.3,mat((220,225,238),.2,.7),(1.95,1.2,.22),sc=(.9,1.4,.35)); [box((1.1,1.1,.22),mat((235,165,85),.6),(-1.2+i*.2,5.2,i*.22),.09,rot=(0,0,.3*i)) for i in range(3)]; cyl(.42,.85,mat((255,110,130),.35,0,.6),(3.4,3.2,0),.06); torus(.24,.07,mat((255,110,130),.35,0,.6),(3.85,3.0,.45),rot=(math.pi/2,0,-.4)); cyl(.36,.02,mat((110,65,40),.3),(3.4,3.2,.84),0); cyl(.24,.6,mat((250,250,250),.4),(-2,-4.2,0),.05,r2=.18); obst(); scene('r/d2.png')
def deck(e): cyl(1.42,.12,mat((255,100,90),.3,0,.8),(0,0,0),.05,e,n=72); sph(1.34,mat((255,100,90),.3,0,.8),(0,0,.08),e,(1,1,.36),cut=0); cyl(.10,.2,mat((60,64,84),.5),(0,0,.52),.02,e); sph(.2,mat((60,64,84),.4,0,.5),(0,0,.80),e,(1,1,.7))
def d3():
    reset(); ground(G(255,214,170)); box((6.4,5.4,.22),mat((52,56,76),.25,0,.8),(0,.2,0),.1); [torus(R_,.05,mat((255,80,60),.4,emit=1.5),(x,y,.24)) for x,y,q in ((0,0,1.6),) for R_ in (1.62,1.46)]; [cyl(.2,.16,mat((230,234,245),.3),(-2+i*1.3,-2.3,.0+.2),.03) for i in range(4)]
    r=mat((255,100,90),.3,0,.8); me=cyl(1.42,1.25,r,(0,0,.24),.06,n=96); cyl(1.28,.02,mat((255,150,50),.35),(0,0,1.485),0,n=72); [torus(.30,.12,r,(s*1.62,0,1.15)) for s in (-1,1)]; [sph(.17,mat(k,.5),(.8*math.cos(a),.8*math.sin(a)*1,1.5),sc=(1,1,.5)) for a,k in ((.5,(110,200,80)),(1.9,(255,225,90)),(3.3,(235,70,60)),(4.6,(110,200,80)),(5.6,(255,225,90)))]; obst(); [cyl(.3,1.0+.2*i,mat(k,.4,0,.5),(3.9+i*.0,2.6+i*.8,0),.05) for i,k in enumerate(((255,205,80),(110,200,140)))]; box((2.4,1.5,.14),mat((215,150,95),.6),(1.4,-4.8,0),.06); [cyl(.3,.1,mat((235,70,60),.4),(.8+i*.35,-4.8,.14+i*.02),.02,rot=(0,.2,0)) for i in range(4)]; scene('r/d3.png')
def butter(e): box((.95,.95,.30),mat((255,226,90),.35,0,.3),(0,0,0),.09,e)
def d4():
    tisch((205,180,250),(255,245,230)); z=teller(); r=random.Random(4)
    for i in range(6): cyl(1.5+r.uniform(-.05,.05),.27,mat((225,150,75),.6),(r.uniform(-.07,.07),r.uniform(-.07,.07),z+i*.27),.12,n=72); cyl(1.36,.02,mat((250,190,110),.6),(0,0,z+i*.27+.262),.0,n=64)
    s=mat((150,70,20),.08,0,1); zz=z+6*.27+.03; print('Z4',zz); cyl(1.02,.05,s,(0,0,zz-.03),.025,n=64); [ (box((.30,.12,1.1-.25*i),s,(1.5*math.cos(a),1.5*math.sin(a),zz-1.1+.25*i),.05,rot=(0,0,a+math.pi/2)),box((.75,.30,.08),s,(1.18*math.cos(a),1.18*math.sin(a),zz-.05),.03,rot=(0,0,a))) for i,a in enumerate((-1.1,-.3,-2.0))]; [sph(.2,mat((70,90,200),.4,0,.5),(x,y,.44)) for x,y in ((1.4,-1.3),(1.1,-1.6),(1.7,-.95))]; [sph(.23,mat((235,50,70),.4,0,.5),(x,y,.46),sc=(1,1,1.15)) for x,y in ((-1.6,-.9),(-1.4,-1.3))]; flasche(-3.7,3.4,(170,90,40)); cyl(.42,.85,mat((90,190,160),.35,0,.6),(3.4,3.0,0),.06); cyl(.36,.02,mat((110,65,40),.3),(3.4,3.0,.84),0); box((.3,2.6,.07),mat((220,225,238),.2,.7),(2.9,-2.4,.0),.03,rot=(0,0,.5)); obst(); scene('r/d4.png')
# ---- Satisfying
KS=((255,90,110),(255,150,60),(255,210,70),(100,215,140),(80,180,255),(150,120,255))
def stein(k): return lambda e: box((2.2,2.2,.52),mat(k,.35,0,.8),(0,0,0),.14,e)
def e1(): reset(world=(.9,.86,1)); ground(G(205,190,255)); cyl(2.3,.25,mat((245,240,255),.4,0,.5),(0,0,0),.1,n=96); [box((2.2,2.2,.52),mat(k,.35,0,.8),(0,0,.25+i*.52),.14,rot=(0,0,(0,.06,-.05,.04,0)[i])) for i,k in enumerate(KS[:5])]; [sph(.5+.2*i,mat(k,.35,0,.8),(x,y,.5+.2*i)) for i,(x,y,k) in enumerate(((-3.8,2.4,KS[2]),(3.8,2.4,KS[0]),(2.4,-4.0,KS[3])))]; torus(.8,.28,mat(KS[4],.35,0,.8),(-2.8,-3.4,.28)); cyl(.7,1.5,mat(KS[1],.35,0,.8),(-1.2,5.8,0),.1,r2=.05); scene('r/e1.png')
def puz(ex=0,n=20):
    """Puzzleteil-Umriss, Kante 2; Noppen: rechts/oben raus, links/unten rein"""
    s=1-ex; P=[]
    def kante(a,b,sg):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=uy,-ux; r=(.30+(-ex if sg>0 else ex)); h=.24; m=L/2; w=.17+(-ex if sg>0 else ex); P.append(a); a0=math.asin(min(.99,w/r)); P.extend([(a[0]+ux*(m-w)+0,a[1]+uy*(m-w))]); 
        for i in range(n+1): q=-math.pi+a0+(2*math.pi-2*a0)*i/n; x=r*math.sin(q)*-1*-1; y=h+.06-r*math.cos(q)*-1; xx=m+x; yy=(h+.06+r*math.cos(q))*sg; P.append((a[0]+ux*xx+nx*yy,a[1]+uy*xx+ny*yy))
        P.append((a[0]+ux*(m+w),a[1]+uy*(m+w)))
    kante((-s,-s),(s,-s),-1); kante((s,-s),(s,s),1); kante((s,s),(-s,s),1); kante((-s,s),(-s,-s),-1); return P
def platte(P,h,m,z=0,par=None,bev=.05):
    me=bpy.data.meshes.new('pz'); n=len(P); me.from_pydata([(x,y,0) for x,y in P]+[(x,y,h) for x,y in P],[],[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]); return link(me,m,loc=(0,0,z),par=par,bev=bev)
def teil(e): platte(puz(.02),.42,mat(KS[1],.35,0,.7),0,e)
def e2():
    reset(); ground(G(120,205,215)); 
    for i in (-2,-1,0,1,2):
        for j in (-2,-1,0,1,2):
            if (i,j)==(0,0): continue
            k=KS[(i*2+j*3+20)%6]; k=KS[4] if k==KS[1] else k; o=platte(puz(.02),.42,mat(k,.35,0,.7)); o.location=(i*2,j*2,0)
    flat(puz(0),G(70,130,150),.006); scene('r/e2.png')
def kugel(e): sph(.52,mat((255,70,90),.15,0,1),(0,0,.52),e)
def e3():
    reset(world=(.86,.92,1)); ground(G(255,205,190)); P=pfad.E3.P; A=pfad.E3.A; n=len(P); idx=list(range(0,n,5)); V=[];F=[]; prof=[(-.95,0),(-.95,.42),(-.62,.42),(-.45,.18),(0,.08),(.45,.18),(.62,.42),(.95,.42),(.95,0)]; m=len(prof)
    for i in idx: a=A[i]; V+=[(P[i][0]-math.sin(a)*u,P[i][1]+math.cos(a)*u,z) for u,z in prof]
    for q in range(len(idx)-1): F+=[(q*m+j,q*m+j+1,(q+1)*m+j+1,(q+1)*m+j) for j in range(m-1)]
    me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); link(me,mat((250,250,255),.35,0,.6),smooth=True); torus(.52,.07,mat((255,200,50),.35,0,.6),(0,0,.24)); [sph(r,mat(k,.35,0,.8),(x,y,r)) for x,y,r,k in ((-3.6,4.2,.8,KS[4]),(3.6,-4.4,.7,KS[2]),(4.6,3.6,.6,KS[3]))]; torus(.8,.28,mat(KS[5],.35,0,.8),(-3.4,-3.8,.28)); scene('r/e3.png')
def wuerfel(e): box((1.96,1.96,1.7),mat((255,210,70),.35,0,.8),(0,0,-1.7),.05,e)
def e4():
    reset(world=(.86,1,.94)); ground(G(150,225,195)); h=1.9; k=mat((120,110,245),.4,0,.6); [box(s,k,(x,y,0),.0) for s,x,y in (((5.2,1.6,h),0,1.8),((5.2,1.6,h),0,-1.8),((1.6,2.0,h),1.8,0),((1.6,2.0,h),-1.8,0))]; rect(0,0,2.1,2.1,G(40,34,90),.02); [box((.9,.9,.9),mat(q,.35,0,.8),(x,y,0),.12,rot=(0,0,.5)) for x,y,q in ((-4.4,3.4,KS[0]),(4.6,2.6,KS[1]),(1.2,-5.6,KS[4]))]; scene('r/e4.png')
def sprites():
    spr('cont',cont_s,(620,900),.80,mask=container); spr('laster',laster,(760,640),.62); spr('dach',dach_s,(680,900),.74,mask=dach); spr('deckel',deckel,(400,320)); spr('seg',seg_s,(620,860),.74,mask=seg)
    spr('bun',bun,(460,420),.62); spr('ei',ei,(300,420),.72); spr('deck',deck,(460,400),.62); spr('butter',butter,(260,240)); spr('stein',stein(KS[5]),(480,420)); spr('teil',teil,(620,460)); spr('kugel',kugel,(240,260),.66); spr('wuerfel',wuerfel,(460,560),.35,shadow=True)
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
