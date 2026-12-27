import bpy,bmesh,math,random,os,time,sys
from mathutils import Vector,Euler
PPU=120; EL=math.radians(52); AZ=math.radians(45); W,H=1080,1920
S=None
def reset(world=(.80,.88,1.0),ws=.72,sun=2.9,sundir=(48,8,-20),samples=32):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=samples; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.03; S.cycles.use_denoising=True
    try: S.cycles.denoiser='OPENIMAGEDENOISE'
    except Exception: pass
    S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.glossy_bounces=3; S.cycles.transmission_bounces=4; S.cycles.caustics_reflective=False; S.cycles.caustics_refractive=False; S.render.threads_mode='AUTO'; S.render.use_persistent_data=True
    S.view_settings.view_transform='AgX' if False else 'Standard'; S.view_settings.look='None'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(*world,1); b.inputs[1].default_value=ws
    o=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0],o.inputs[0])
    l=bpy.data.lights.new('sun','SUN'); l.energy=sun; l.angle=math.radians(6); l.color=(1,.95,.86); so=bpy.data.objects.new('sun',l); so.rotation_euler=[math.radians(a) for a in sundir]; S.collection.objects.link(so)
    c=bpy.data.cameras.new('cam'); c.type='ORTHO'; c.clip_end=400; co=bpy.data.objects.new('cam',c); S.collection.objects.link(co); S.camera=co; co.rotation_euler=(EL,0,AZ); MATS.clear()
MATS={}
def lin(k): return tuple((v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in k)
def mat(k,rough=.5,metal=0,coat=0,emit=0,trans=0):
    key=(k,rough,metal,coat,emit,trans)
    if key in MATS: return MATS[key]
    m=bpy.data.materials.new('m'); m.use_nodes=True; p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value=(*lin(k),1); p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal; p.inputs['Coat Weight'].default_value=coat; p.inputs['Transmission Weight'].default_value=trans
    if emit: p.inputs['Emission Color'].default_value=(*lin(k),1); p.inputs['Emission Strength'].default_value=emit
    MATS[key]=m; return m
def link(me,m,name='o',par=None,loc=(0,0,0),rot=(0,0,0),bev=0,seg=3,smooth=True,sub=0):
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=bool(bev) or not (len(p.vertices)>4 or name in('box','pr'))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(35); b.harden_normals=True if hasattr(b,'harden_normals') else False
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    if par: o.parent=par
    return o
def empty(loc=(0,0,0),rot=0,par=None): e=bpy.data.objects.new('e',None); S.collection.objects.link(e); e.location=loc; e.rotation_euler=(0,0,rot); e.parent=par; return e
def box(sz,m,loc=(0,0,0),bev=.05,par=None,rot=(0,0,0),taper=None):
    """loc = Mitte der Unterseite"""
    x,y,z=[v/2 for v in sz]; me=bpy.data.meshes.new('b'); t=taper or 1; V=[(-x,-y,0),(x,-y,0),(x,y,0),(-x,y,0)]+[(-x*t,-y*t,2*z),(x*t,-y*t,2*z),(x*t,y*t,2*z),(-x*t,y*t,2*z)]; me.from_pydata(V,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); return link(me,m,'box',par,loc,rot,min(bev,min(x,y,z)*.98) if bev else 0)
def cyl(r,h,m,loc=(0,0,0),bev=.03,par=None,rot=(0,0,0),r2=None,n=48):
    me=bpy.data.meshes.new('c'); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else max(r2,1e-4),depth=h); bmesh.ops.translate(bm,verts=bm.verts,vec=(0,0,h/2)); bm.to_mesh(me); bm.free(); return link(me,m,'cyl',par,loc,rot,bev)
def sph(r,m,loc=(0,0,0),par=None,sc=(1,1,1),n=32,cut=None):
    me=bpy.data.meshes.new('s'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n*2,v_segments=n,radius=r)
    if cut is not None: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,cut),plane_no=(0,0,-1),clear_outer=True); bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0)
    bm.to_mesh(me); bm.free(); o=link(me,m,'sph',par,loc); o.scale=sc; return o
def torus(R,r,m,loc=(0,0,0),par=None,rot=(0,0,0),n=64,k=24):
    me=bpy.data.meshes.new('t'); V=[];F=[]
    for i in range(n):
        a=i*math.tau/n
        for j in range(k): b=j*math.tau/k; V.append(((R+r*math.cos(b))*math.cos(a),(R+r*math.cos(b))*math.sin(a),r*math.sin(b)))
    for i in range(n):
        for j in range(k): F.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k))
    me.from_pydata(V,[],F); return link(me,m,'tor',par,loc,rot)
def prism(P,w,m,loc=(0,0,0),bev=.06,par=None,rot=(0,0,0),seg=4):
    """Profil P in (x,z), extrudiert in y um w"""
    me=bpy.data.meshes.new('p'); n=len(P); V=[(x,-w/2,z) for x,z in P]+[(x,w/2,z) for x,z in P]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; me.from_pydata(V,[],F); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return link(me,m,'pr',par,loc,rot,bev,seg)
def flat(P,m,z=.01,par=None):
    me=bpy.data.meshes.new('f'); me.from_pydata([(x,y,z) for x,y in P],[],[tuple(range(len(P)))]); return link(me,m,'fl',par,smooth=False)
def rect(x,y,w,h,m,z=.01,rot=0,par=None): c,s=math.cos(rot),math.sin(rot); return flat([(x+a*c-b*s,y+a*s+b*c) for a,b in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))],m,z,par)
def disc(x,y,r,m,z=.01,n=64,par=None): return flat([(x+r*math.cos(i*math.tau/n),y+r*math.sin(i*math.tau/n)) for i in range(n)],m,z,par)
def ground(m): return rect(0,0,80,80,m,0)
# ---------- Autos: Front zeigt nach +x, Laenge ~4, Mitte im Ursprung
def wheel(p,x,y,r=.36,w=.26):
    for q,k,rr_,ww in ((0,(24,25,32),r,w),(1,(205,210,222),r*.6,w+.03),(2,(120,126,142),r*.2,w+.06)): cyl(rr_,ww,mat(k,.6 if q==0 else .3,0 if q==0 else .6),(x,y-ww/2 if True else y,r),.05 if q==0 else .02,p,(-math.pi/2,0,0),n=36)
def car(k,kind='hatch',loc=(0,0,0),rot=0):
    e=empty(loc,rot); paint=mat(k,.28,0,1); gl=mat((28,38,60),.08,0,1); dark=mat((30,32,42),.6); wd=1.72
    if kind=='hatch': B=[(-1.88,.34),(-1.95,.62),(-1.88,.98),(-1.2,1.04),(.75,1.0),(1.45,.93),(1.92,.72),(1.98,.42),(1.9,.30),(-1.8,.30)]; G=[(-1.72,.98),(-1.42,1.52),(.15,1.55),(.98,.98)]; Rf=[(-1.45,1.5),(-1.36,1.62),(-.1,1.64),(.20,1.52)]
    elif kind=='sport': B=[(-2.0,.32),(-2.08,.62),(-1.98,.90),(-1.1,.92),(.6,.86),(1.5,.76),(2.1,.55),(2.14,.36),(2.0,.26),(-1.9,.26)]; G=[(-1.35,.88),(-.65,1.27),(.0,1.29),(.85,.84)]; Rf=[(-.72,1.24),(-.6,1.35),(-.12,1.36),(.08,1.27)]
    elif kind=='van': B=[(-2.1,.36),(-2.14,.7),(-2.1,1.2),(1.0,1.2),(1.85,1.02),(2.08,.75),(2.1,.42),(2.0,.32),(-2.0,.32)]; G=[(-2.04,1.15),(-1.98,1.72),(.75,1.74),(1.35,1.15)]; Rf=[(-2.0,1.70),(-1.94,1.92),(.4,1.94),(.82,1.72)]
    prism(B,wd,paint,par=e,bev=.13,seg=5); prism(G,wd*.86,gl,par=e,bev=.09); prism(Rf,wd*.80,paint,par=e,bev=.06)
    for x in (-1.22,1.25):
        for y in (-wd/2+.08,wd/2-.08): y2=y+(.05 if y>0 else -.05); cyl(.41 if kind!='sport' else .36,.24,dark,(x,y-.12,.36 if kind!='sport' else .34),.02,e,(-math.pi/2,0,0)); wheel(e,x,y2,.36 if kind!='sport' else .34)
    fx=B[-3][0]; [box((.10,.34,.13),mat((255,250,225),.2,emit=1.2),(fx-.05,s*.58,.56 if kind!='sport' else .50),.05,e) for s in (-1,1)]; [box((.08,.32,.13),mat((255,40,50),.3,emit=.8),(B[1][0]+.01,s*.60,.66),.04,e) for s in (-1,1)]
    box((.06,.7,.14),dark,(fx-.01,0,.40),.02,e); [box((.2,.14,.12),paint,(G[-1][0]-.28,s*(wd/2+.05),G[0][1]+.03),.05,e) for s in (-1,1)]
    if kind=='sport': box((.32,1.6,.05),paint,(-1.86,0,1.12),.02,e); [box((.1,.06,.24),dark,(-1.82,s*.55,.9),0,e) for s in (-1,1)]; [box((1.0 if False else 3.9,.16,.012),mat((255,255,255),.3,0,1),(0,s*.16,0),0,e).hide_set(True) or None for s in ()]
    return e
def tree(x,y,s=1,k=(90,190,110)): cyl(.10*s,.7*s,mat((140,96,66),.8),(x,y,0),.02); [sph(r*s,mat(k,.8),(x+dx*s,y+dy*s,z*s)) for r,dx,dy,z in ((.62,0,0,1.15),(.46,.22,.1,1.62),(.4,-.25,-.15,1.5))]
def cone(x,y,s=1): e=empty((x,y,0)); box((.5*s,.5*s,.06*s),mat((255,110,40),.5),bev=.02,par=e); cyl(.18*s,.24*s,mat((255,110,40),.5),(0,0,.06*s),.01,e,r2=.135*s); cyl(.135*s,.14*s,mat((255,255,255),.5),(0,0,.30*s),0,e,r2=.10*s); cyl(.10*s,.24*s,mat((255,110,40),.5),(0,0,.44*s),.01,e,r2=.035*s); return e
# ---------- Rendern
def cam(px,py,w,h,wx,wy,wz=0):
    """Weltpunkt landet auf Pixel (px,py)"""
    c=S.camera; R=c.rotation_euler.to_matrix(); r,u,f=R@Vector((1,0,0)),R@Vector((0,1,0)),R@Vector((0,0,-1)); P=Vector((wx,wy,wz)); c.location=P-r*((px-w/2)/PPU)-u*(-(py-h/2)/PPU)-f*60; c.data.ortho_scale=max(w,h)/PPU; S.render.resolution_x=w; S.render.resolution_y=h; S.render.resolution_percentage=100
PCT=int(os.environ.get('PCT','100'))
def rend(fn,alpha,sam=None):
    if os.path.exists(fn) and PCT==100 and not os.environ.get('NEU'): return
    S.render.resolution_percentage=PCT
    if PCT<100: fn='r/pv_'+os.path.basename(fn)
    S.render.film_transparent=alpha; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA' if alpha else 'RGB'; S.render.image_settings.compression=30; S.render.filepath=os.path.abspath(fn); o=S.cycles.samples
    if sam: S.cycles.samples=sam
    t=time.time(); bpy.ops.render.render(write_still=True); S.cycles.samples=o; print('##',fn,round(time.time()-t,1),flush=True)
OX,OY=540,960
def scene(fn,sam=None): cam(OX,OY,W,H,0,0); rend(fn,False,sam)
def kids(o): return [o]+[x for c in o.children for x in kids(c)]
def only(objs):
    keep={x.name for o in objs for x in kids(o)}
    for o in S.objects:
        if o.type=='MESH': o.hide_render=o.name not in keep
def front(fn,objs):
    only(objs); cam(OX,OY,W,H,0,0); rend(fn,True,32)
    for o in S.objects: o.hide_render=False
def sprite(fn,e,size,angs=None,shadow='mit',mask=False,sam=None,cy=.5,lift=0):
    """mit: Objekt+Schatten; ohne: nur Objekt; nur: nur Schatten"""
    only([e]); g=None
    if shadow!='ohne': g=rect(0,0,60,60,mat((200,200,200)),0); g.is_shadow_catcher=True; g.hide_render=False
    if shadow=='nur':
        for x in kids(e): x.visible_camera=False
    w,h=size; r0=e.rotation_euler.z; e.location.z+=lift
    for i,a in enumerate(angs or [None]):
        if a is not None: e.rotation_euler.z=a
        bpy.context.view_layer.update(); cam(w/2,h*cy,w,h,0,0); rend(fn if angs is None else f'{fn}_{i:03d}.png',True,sam)
    e.rotation_euler.z=r0; e.location.z-=lift
    if g: bpy.data.objects.remove(g)
    for x in kids(e): x.visible_camera=True
    for o in S.objects: o.hide_render=False
