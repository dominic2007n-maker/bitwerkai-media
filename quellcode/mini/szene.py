import sys; sys.path.insert(0,'/home/claude/spiel')
from bl import *; import bl, numpy as np, json
from mathutils import Matrix
V=Vector; OVR=(38,92,190); HEL=(255,196,30); HAUT=(240,186,146); REF=(225,240,90); BOOT=(54,44,44)
def init(tr,smp,dof=False):
    bl.reset(world=(.86,.90,1.),ws=.62,sun=2.7,sundir=(50,12,-38),samples=smp); S=bpy.context.scene; S.cycles.max_bounces=4; S.cycles.use_denoising=True; S.render.film_transparent=tr
    c=S.camera; c.data.type='PERSP'; c.data.sensor_fit='HORIZONTAL'; c.data.lens=36*1960/1080; c.location=(0,-13.2,7.4); c.rotation_euler=(V((0,0,2.35))-V(c.location)).to_track_quat('-Z','Y').to_euler()
    if dof: c.data.dof.use_dof=True; c.data.dof.focus_distance=13.6; c.data.dof.aperture_fstop=.045*10
    S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=100; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; return S
def proj(S,p): 
    from bpy_extras.object_utils import world_to_camera_view as w; bpy.context.view_layer.update(); q=w(S,S.camera,V(p)); return q.x*1080,1920-q.y*1920
def glied(a,b,r,m,r2=None):
    a,b=V(a),V(b); d=b-a; o=cyl(r,d.length,m,a,.02,r2=r2 or r,n=20); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def arbeiter(loc,rz,ph,akt,ov=OVR):
    """Figur ca. 1.7 hoch, blickt nach +y (rz dreht). akt: schaufel, besen, wink, hammer, jubel"""
    m=mat(ov,.75); h=mat(HEL,.35,0,.5); s=mat(HAUT,.6); rf=mat(REF,.5,emit=.25); bt=mat(BOOT,.7); gl=mat((70,70,84),.8); W=Matrix.Translation(V(loc))@Matrix.Rotation(rz,4,'Z'); P=lambda x,y,z:W@V((x,y,z)); sn=math.sin(ph); bo=dict(schaufel=.16+.16*sn,besen=.20,hammer=.18+.10*sn,wink=0,jubel=0)[akt]; hop=max(0,sn)*.22 if akt=='jubel' else 0; z0=hop
    for q in (-1,1):
        f=.10*q if akt in('schaufel','besen','hammer') else 0; glied(P(q*.15,f,z0+.10),P(q*.12,0,z0+.66),.125,m); o=sph(.15,bt,P(q*.15,f+.05,z0+.07),sc=(.85,1.35,.6),n=16); o.rotation_euler=(0,0,rz); k=cyl(.135,.06,rf,P(q*.143,f*.8,z0+.24),0,n=20)
    hp=V((0,0,z0+.62)); br=hp+V((0,bo*1.0,.56)); glied(P(*hp),P(*br),.235,m,.255); sph(.25,m,P(*br),sc=(1.05,.9,.7),n=20)
    md=hp.lerp(br,.50); d=(br-hp).normalized(); o=cyl(.262,.075,rf,P(*md),0,n=28); o.rotation_euler=(W.to_3x3()@d).to_track_quat('Z','Y').to_euler()
    kp=br+d*.36; sph(.225,s,P(*kp),n=24); e=sph(.265,h,P(*(kp+V((0,0,.05)))),sc=(1,1.05,.92),n=28,cut=0); e.rotation_euler=(-bo*.9,0,rz) if 0 else (0,0,rz); cyl(.33,.035,h,P(*(kp+V((0,.03,.045)))),.01,n=32); box((.07,.50,.05),h,P(*(kp+V((0,0,.27)))),.02,rot=(0,0,rz))
    for q in (-1,1): sph(.032,mat((24,24,30),.3),P(*(kp+V((q*.085,.205,-.02)))),n=10)
    sl,sr=br+V((-.25,0,.02)),br+V((.25,0,.02))
    def arm(a,hd):
        mid=a.lerp(hd,.5)+V((0,0,-.07)); glied(P(*a),P(*mid),.095,m); glied(P(*mid),P(*hd),.085,m); sph(.10,gl,P(*hd),n=14)
    if akt=='schaufel':
        y=.52+.34*sn; z=z0+.62-.16*sn; a,b=V((.10,y-.10,z+.24)),V((-.06,y+.16,z)); arm(sr,a); arm(sl,b); t=(b-a).normalized(); e0=a-t*.16; e1=b+t*.52; glied(P(*e0),P(*e1),.032,mat((168,112,64),.6)); o=box((.28,.34,.05),mat((176,184,200),.3,.7),P(*(e1+t*.02)),.02); o.rotation_euler=(-.35+.3*sn,0,rz)
    elif akt=='besen':
        x=.26*sn; a,b=V((.10+x*.5,.42,z0+1.0)),V((-.05+x*.8,.62,z0+.74)); arm(sr,a); arm(sl,b); t=(b-a).normalized(); e1=b+t*.72; glied(P(*(a-t*.25)),P(*e1),.03,mat((168,112,64),.6)); o=box((.46,.14,.10),mat((200,60,60),.5),P(*e1),.02,rot=(0,0,rz)); o=box((.44,.12,.16),mat((244,222,150),.9),P(*(e1+V((0,.02,-.13)))),.01,rot=(0,0,rz))
    elif akt=='hammer':
        u=.5+.5*sn; hd=V((.20,.46-.10*u,z0+.72+.62*u)); arm(sr,hd); arm(sl,V((-.16,.46,z0+.74))); t=V((0,math.sin(1.9-1.5*u),math.cos(1.9-1.5*u))); glied(P(*hd),P(*(hd+t*.42)),.032,mat((168,112,64),.6)); o=glied(P(*(hd+t*.42+V((-.16,0,0)))),P(*(hd+t*.42+V((.16,0,0)))),.075,mat((120,126,140),.3,.7))
    elif akt=='wink':
        a=V((-.55-.16*sn,.10,br.z+.42+.10*sn)); b=V((.55+.16*sn,.10,br.z+.42-.10*sn)); arm(sl,a); arm(sr,b); [sph(.13,mat(k,.4,emit=.5),P(*(p+V((0,0,.12)))),n=16) for p,k in ((a,(255,70,60)),(b,(70,220,110)))]
    else:
        for q,sh_ in ((-1,sl),(1,sr)): arm(sh_,V((q*(.38+.06*sn),.06,br.z+.62)))
def schraube(x,y,r,rz=0,lie=True):
    m=mat((178,184,198),.28,.85); e=empty((x,y,.16*r+.02),rz); e.rotation_euler=(0,math.pi/2,rz); cyl(.34*r,.26*r,m,(0,0,0),.03,e,n=6); cyl(.16*r,1.3*r,m,(0,0,.2*r),.01,e,n=20); [torus(.165*r,.022*r,m,(0,0,(.4+.13*i)*r),par=e) for i in range(7)]
def telefon(dirt):
    al=mat((84,92,116),.28,.75,.3); p=box((15,15,2.4),al,(0,7.5,0),.42); cu=bmesh.new() if 0 else None
    # Buchse: Stadion ausschneiden
    bpy.ops.mesh.primitive_cube_add(size=1); q=bpy.context.object; q.scale=(3.2,3.6,1.34); q.location=(0,.6,1.22); cs=[q]
    for s in (-1,1): bpy.ops.mesh.primitive_cylinder_add(radius=.67,depth=3.6,vertices=48,location=(s*1.6,.6,1.22),rotation=(math.pi/2,0,0)); cs.append(bpy.context.object)
    for x in (-4.1,-3.35,3.35,4.1): bpy.ops.mesh.primitive_cylinder_add(radius=.24,depth=1.6,vertices=32,location=(x,.2,1.22),rotation=(math.pi/2,0,0)); cs.append(bpy.context.object)
    for o in cs: md=p.modifiers.new('b','BOOLEAN'); md.operation='DIFFERENCE'; md.object=o; md.solver='EXACT'; o.hide_render=True; o.hide_viewport=True; o.display_type='WIRE'
    rim=mat((206,212,226),.2,.9); 
    for s in (-1,1):
        for i in range(13): a=math.pi/2+s*i*math.pi/12 if s>0 else math.pi/2-(-s)*i*math.pi/12*-1
    box((2.9,2.0,.30),mat((34,36,46),.5),(0,1.35,1.07),.05); [box((.20,1.3,.03),mat((255,196,80),.25,.9,emit=.15),(-1.1+.275*i,1.05,1.37),.0) for i in range(9)]; box((4.6,.1,1.4),mat((18,20,28),.8),(0,2.3,.52),0)
    rect(0,7.6,13.6,13.8,mat((14,18,34),.08,0,1.),2.41); g=mat((255,70,70) if dirt else (80,240,150),.4,emit=.9); w=mat((210,220,245),.4,emit=.9); box((1.9,3.0,.02),w,(0,4.6,2.43),0); box((1.7,2.8,.02),mat((14,18,34),.3),(0,4.6,2.445),0); box((.8,.3,.02),w,(0,6.25,2.43),0); box((1.45,.45 if dirt else 2.5,.02),g,(0,3.45 if dirt else 4.6,2.46),0)
    r=random.Random(11); K=((150,152,166),(126,130,148),(172,164,160),(110,118,140)); N_={3:150,2:90,1:40,0:0}[dirt]
    for i in range(150):
        x=r.uniform(-1.95,1.95); zz=r.uniform(.66,1.78); y=r.uniform(-.12,.75); q=r.uniform(.13,.27); k=K[i%4]; rz=r.uniform(0,3)
        if i<N_: o=sph(q,mat(k,1.),(x,y,zz),sc=(1,r.uniform(.6,1),r.uniform(.55,.9)),n=10); o.rotation_euler=(rz,rz,rz)
    if dirt:
        for i in range(70*dirt//3):
            x=r.uniform(-1.9,1.9); z=r.uniform(.7,1.75); a=r.uniform(0,6.28); l=r.uniform(.25,.6); glied((x,-.08,z),(x+math.cos(a)*l,-.20-r.random()*.15,z+math.sin(a)*l*.6),.016,mat(K[i%4],1.))
def kran():
    y=mat((255,176,30),.38,0,.5); g=mat((60,64,80),.5); t=mat((150,200,230),.1,0,1.); e=empty((3.0,3.0,2.42),.62); box((1.5,2.5,.42),g,(0,0,.34),.08,e); [cyl(.36,.3,mat((30,30,38),.8),(s*.78-.15*(s<0)*0,p,.36),.06,e,(0,math.pi/2,0),n=28) for s in (-1,1) for p in (-.85,0,.85)]; box((1.35,1.5,.75),y,(0,.35,.78),.10,e); box((.62,.85,.85),y,(-.42,-.85,.78),.10,e); box((.5,.06,.45),t,(-.42,-1.29,1.02),.02,e); box((.06,.6,.45),t,(-.75,-.85,1.02),.02,e)
    a=V((2.75,2.7,3.75)); b=V((.1,-.75,7.1)); d=b-a; 
    for u0,u1,w in ((0,.50,.46),(.42,.78,.36),(.72,1.0,.27)):
        p0,p1=a+d*u0,a+d*u1; o=box((w,w,(p1-p0).length),y if w!=.36 else mat((255,140,20),.38,0,.5),p0,.04); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    glied(a+V((-.5,-.7,-.3)),a+d*.36,.11,mat((190,196,210),.25,.8)); cyl(.24,.26,g,b+V((-.13,0,0)),.03,rot=(0,math.pi/2,0),n=28); return b
def boden():
    ground(mat((206,150,98),.55,0,.15)); [rect(x,0,.035,90,mat((150,102,62),.7),.004) for x in np.arange(-9.3,10,3.1)]; r=random.Random(5)
    for i in range(46): x=r.uniform(-9,9); rect(x,r.uniform(-6,12),.02,r.uniform(1,5),mat((178,124,78),.7),.003)
    o=rect(0,0,120,70,mat((74,88,140),.9),0); o.location=(0,46,20); o.rotation_euler=(math.pi/2,0,0); [sph(r.uniform(.5,1.1),mat(r.choice(((255,190,100),(255,150,90),(255,220,160),(130,190,255))),.5,emit=1.6),(r.uniform(-13,13),r.uniform(34,43),r.uniform(3,26)),n=16) for _ in range(34)]
    schraube(-2.5,-4.5,1.0,.6); schraube(2.0,-5.3,.9,2.5); 
    for x,y in ((1.0,-4.2),(-1.1,-5.6)): cyl(.34,.24,mat((196,200,212),.28,.85),(x,y,0),.03,n=6); cyl(.17,.245,mat((40,40,48),.6),(x,y,.003),0,n=24)
    for x,y in ((-3.0,-1.5),(3.1,-1.2)): cyl(.26,.05,mat((255,110,30),.5),(x,y,0),.01,n=4,rot=(0,0,math.pi/4)); cyl(.19,.62,mat((255,110,30),.5),(x,y,.04),0,r2=.04,n=28); cyl(.150,.13,mat((255,255,255),.5),(x,y,.24),0,r2=.118,n=28)
def flusen(n,s,sd=1):
    r=random.Random(sd); K=((150,152,166),(126,130,148),(172,164,160),(110,118,140)); [sph(r.uniform(.15,.3)*s,mat(K[i%4],1.),(r.gauss(0,.26)*s,r.gauss(0,.26)*s,r.gauss(0,.2)*s),sc=(1,.8,.8),n=10) for i in range(n)]
    for i in range(40): a,b=r.uniform(0,6.28),r.uniform(-1,1); d=V((math.cos(a),math.sin(a),b)); glied(d*.3*s,d*(.5+.3*r.random())*s,.014,mat(K[i%4],1.))
def stecker(y):
    w=mat((244,246,252),.35,0,.4); m=mat((196,202,216),.2,.9); z=1.22
    def stad(wd,h,d,mm,yy,bv):
        o=box((wd,d,h),mm,(0,yy+d/2,z-h/2),bv); return o
    stad(4.1,1.05,2.2,m,y-2.2,.5); box((3.2,.06,.42),mat((20,22,30),.7),(0,y+.0,z-.21),.0); stad(4.75,1.55,2.6,w,y-4.7,.5); glied((0,y-4.6,z),(0,y-12,z),.40,w)
ACT=[('w1',(-1.55,-1.15,0),-.35,'schaufel'),('w2',(1.62,-1.05,0),.30,'besen'),('w3',(-2.55,1.0,2.42),-2.6,'wink'),('w4',(-2.15,-3.1,0),2.5,'hammer')]
JUB=[('j1',(-2.95,.75,2.42),-2.8),('j2',(-1.85,1.15,2.42),3.1),('j3',(-.75,.75,2.42),3.1),('j4',(.45,1.15,2.42),2.9)]
def rend_(S,fn): S.render.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True)
def rahmen(S,p,w,h0,h1):
    x0,y1=proj(S,(p[0]-w,p[1],p[2]-h0)); x1,y0=proj(S,(p[0]+w,p[1],p[2]+h1)); x0,x1,y0,y1=max(0,int(x0)),min(1080,int(x1)),max(0,int(y0)),min(1920,int(y1)); S.render.use_border=S.render.use_crop_to_border=True; S.render.border_min_x=x0/1080; S.render.border_max_x=x1/1080; S.render.border_min_y=1-y1/1920; S.render.border_max_y=1-y0/1920; return x0,y0,x1,y1
if __name__=='__main__':
    a=sys.argv[1]; info={}
    if a=='test':
        S=init(False,10); boden(); telefon(3); kran(); [arbeiter(l,r,.8,k) for _,l,r,k in ACT]; S.render.resolution_percentage=55; rend_(S,'m/test.png'); S=init(False,10); boden(); telefon(0); kran(); stecker(.35); [arbeiter(l,r,1.2,'jubel') for _,l,r in JUB]; S.render.resolution_percentage=55; rend_(S,'m/test2.png')
    if a=='bg':
        for d in (3,2,1,0): S=init(False,40,True); boden(); telefon(d); b=kran(); rend_(S,f'm/bg{d}.png')
        info=dict(spitze=proj(S,(.1,-.75,7.0)),port=proj(S,(0,-.3,1.3)),pu=proj(S,(1,-.3,1.3))[0]-proj(S,(0,-.3,1.3))[0]); json.dump(info,open('m/info.json','w'))
    if a=='fig':
        for n,l,r,k in ACT+[(n,l,r,'jubel') for n,l,r in JUB]:
            for i in range(10): S=init(True,16); arbeiter(l,r,i*math.tau/10,k,OVR if n[1] in '13' else (222,84,40)); info[n]=rahmen(S,l,1.35,.25,2.5)+proj(S,l); rend_(S,f'm/{n}_{i}.png')
        json.dump(info,open('m/fig.json','w'))
    if a=='rest':
        for s in (1,2): S=init(True,24); flusen(26,1.15,s); S.camera.location=(0,-9,3.5); S.camera.rotation_euler=(V((0,0,0))-V((0,-9,3.5))).to_track_quat('-Z','Y').to_euler(); S.render.resolution_x=S.render.resolution_y=360; S.camera.data.lens=36*4.0; rend_(S,f'm/fl{s}.png')
        for i in range(40): S=init(True,10); stecker(-11.5+11.9*i/39); S.render.resolution_percentage=60; rend_(S,f'm/st{i}.png')
