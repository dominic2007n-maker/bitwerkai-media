import sys; sys.path.insert(0,'/home/claude/spiel')
from bl import *; import bl, numpy as np, json
from bpy_extras.object_utils import world_to_camera_view as w2c
MODE='w'; ZN=[]; MM={}
def M(kind='r'):
    """r=Resin  f=Fenster/Lampe  c1..=Leuchtfarbe"""
    if kind in MM: return MM[kind]
    m=bpy.data.materials.new(kind); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; N.clear(); out=N.new('ShaderNodeOutputMaterial'); p=N.new('ShaderNodeBsdfPrincipled'); g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],s.inputs[0])
    w=N.new('ShaderNodeMath'); w.operation='SINE'; k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=math.tau/.10; L.new(s.outputs['Z'],k.inputs[0]); L.new(k.outputs[0],w.inputs[0]); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.55; b.inputs['Distance'].default_value=.035; L.new(w.outputs[0],b.inputs['Height']); L.new(b.outputs[0],p.inputs['Normal'])
    p.inputs['Base Color'].default_value=(*lin((236,234,228) if kind!='f' else (206,204,200)),1); p.inputs['Roughness'].default_value=.42; p.inputs['Coat Weight'].default_value=.25
    if MODE=='g':
        G=dict(r=((255,150,70),.16),f=((255,196,90),5.),rosa=((255,110,170),.9),blau=((90,170,255),.8),gruen=((70,220,140),.40),rot=((255,70,50),.8),gelb=((255,205,110),.9),mond=((255,222,150),.42)); c,e=G[kind]; p.inputs['Emission Color'].default_value=(*lin(c),1); p.inputs['Emission Strength'].default_value=e
        if kind!='f': # Licht kommt von unten: Verlauf
            r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=0; r.inputs['From Max'].default_value=6.5; r.inputs['To Min'].default_value=e*1.7; r.inputs['To Max'].default_value=e*.55; L.new(s.outputs['Z'],r.inputs['Value']); L.new(r.outputs[0],p.inputs['Emission Strength'])
        L.new(p.outputs[0],out.inputs[0])
    else:
        e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin((255,150,70)),1); e.inputs[1].default_value=1.0; mx=N.new('ShaderNodeMixShader'); L.new(g.outputs['Backfacing'],mx.inputs[0]); L.new(p.outputs[0],mx.inputs[1]); L.new(e.outputs[0],mx.inputs[2])
        gt=N.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; L.new(s.outputs['Z'],gt.inputs[0]); gt.inputs[1].default_value=99; ZN.append(gt); tr=N.new('ShaderNodeBsdfTransparent'); m2=N.new('ShaderNodeMixShader'); L.new(gt.outputs[0],m2.inputs[0]); L.new(mx.outputs[0],m2.inputs[1]); L.new(tr.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],out.inputs[0])
    MM[kind]=m; return m
def lathe(P,m,loc=(0,0,0),n=64):
    me=bpy.data.meshes.new('l'); V=[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),z) for r,z in P for i in range(n)]; F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(range((len(P)-1)*n,len(P)*n))]; me.from_pydata(V,[],F); return link(me,m,'lat',loc=loc)
def sockel(r=2.35): cyl(r,.34,M(),(0,0,0),.08,n=96)
def tanne(x,y,s,z=.3): cyl(.12*s,.5*s,M(),(x,y,z),0); [cyl((.72-.17*i)*s,.85*s,M('gruen'),(x,y,z+.35*s+i*.52*s),0,r2=.03,n=24) for i in range(3)]
def leuchtturm():
    sockel(); [sph(r,M(),(x,y,z),sc=(1,1,.7),n=14) for r,x,y,z in ((1.3,0,.1,.3),(.9,-1.0,-.4,.3),(.8,1.0,-.5,.3),(.7,.3,-1.2,.3))]; lathe([(1.0,.9),(.92,1.4),(.80,2.6),(.70,3.9),(.68,4.3)],M()); [cyl(q,.34,M('rot'),(0,0,z),0,r2=q-.035) for q,z in ((.93,1.6),(.84,2.5),(.76,3.4))]; cyl(.98,.16,M(),(0,0,4.3),.03); [cyl(.035,.4,M(),(.9*math.cos(a),.9*math.sin(a),4.45),0,n=8) for a in [i*math.tau/14 for i in range(14)]]; torus(.9,.045,M(),(0,0,4.85)); cyl(.46,.85,M('f'),(0,0,4.46),.02); [cyl(.045,.86,M(),(.47*math.cos(a),.47*math.sin(a),4.46),0,n=8) for a in [i*math.tau/8 for i in range(8)]]; cyl(.72,.75,M('rot'),(0,0,5.3),.02,r2=.06); sph(.12,M(),(0,0,6.1)); [box((.26,.2,.36),M('f'),(0,-.86+z*.045,z),.02) for z in (2.05,3.0,3.9)]
    box((.95,.8,.7),M(),(1.35,-.35,.7),.02); prism([(-.62,0),(.62,0),(0,.55)],.95,M('rot'),(1.35,-.35,1.4),.02); box((.25,.1,.28),M('f'),(1.35,-.78,.95),.01); [cyl(.09,.6+.1*i,M(),(-1.9+.32*i,-1.1-.12*i,.3),0,n=12) for i in range(4)]
def saturn():
    sockel(1.7); lathe([(1.2,.3),(.6,.55),(.34,.95),(.26,1.5),(.5,1.95)],M()); c=(0,0,3.6); sph(1.72,M('gelb'),c,n=48); [torus(1.72*math.cos(a),.05,M('rot' if i%2 else 'gelb'),(0,0,3.6+1.72*math.sin(a))) for i,a in enumerate((-.75,-.4,.4,.75,1.05))]
    for r0,r1 in ((2.02,2.42),(2.52,2.95)):
        o=lathe([(r0,-.05),(r1,-.05),(r1,.05),(r0,.05),(r0,-.05)],M('blau'),c,96); o.data.polygons[-1].select=False; me=o.data; bm=bmesh.new(); bm.from_mesh(me); [bm.faces.remove(f) for f in list(bm.faces) if len(f.verts)>4]; bm.to_mesh(me); bm.free(); o.rotation_euler=(.30,.32,0)
    [sph(.16,M('f'),(x,y,.36),n=10) for x,y in ((1.2,-.7),(-1.2,-.7),(0,-1.4))]
def rakete():
    sockel(2.2); r=random.Random(2); [sph(r.uniform(.5,.8),M('gelb'),(1.35*math.cos(a),1.0*math.sin(a),.55),n=16) for a in [i*math.tau/9 for i in range(9)]]; sph(.9,M('rot'),(0,0,.8)); cyl(.55,.5,M(),(0,0,1.5),.03,r2=.42); lathe([(.62,1.9),(.92,2.5),(1.02,3.2),(.98,4.0),(.80,4.8)],M()); lathe([(.80,4.8),(.60,5.4),(.32,5.95),(.05,6.35)],M('rot')); torus(.82,.06,M(),(0,0,4.8)); torus(.98,.06,M('rot'),(0,0,2.75))
    t=torus(.42,.11,M(),(0,-.98,3.75),rot=(math.pi/2-.06,0,0)); s=sph(.40,M('f'),(0,-.93,3.75),sc=(1,.35,1)); sph(.2,M('f'),(0,-.92,2.98),sc=(1,.5,1))
    for i in range(4): a=i*math.pi/2+math.pi/4; e=empty((0,0,0),a); o=prism([(.7,2.0),(1.75,1.0),(1.8,1.9),(.92,3.2)],.18,M('rot'),(0,0,0),.05); o.parent=e
def burg():
    sockel(); cyl(2.05,.45,M('gruen'),(0,0,.25),.15,r2=1.9)
    def turm(x,y,r,h,z=.6,dach=1):
        cyl(r,h,M(),(x,y,z),.02); cyl(r*1.18,.22,M(),(x,y,z+h-.1),.02); [box((.2*r/.5,.14,.2),M(),(x+r*1.08*math.cos(a),y+r*1.08*math.sin(a),z+h+.1),0,rot=(0,0,a+math.pi/2)) for a in [i*math.tau/8 for i in range(8)]]
        if dach: cyl(r*1.02,r*2.1,M('rot'),(x,y,z+h+.1),0,r2=.03)
        [box((.18,.12,.34),M('f'),(x,y-r,z+h*q),.02) for q in (.45,.75)]
    for x,y in ((-1.35,-1.0),(1.35,-1.0),(-1.2,1.1),(1.2,1.1)): turm(x,y,.48,1.9)
    box((2.5,.32,1.3),M(),(0,-1.0,.6),.02); [box((.28,.34,.22),M(),(x,-1.0,1.9),0) for x in (-.8,-.4,0,.4,.8)]; box((.32,2.2,1.3),M(),(-1.3,0,.6),.02); box((.32,2.2,1.3),M(),(1.3,0,.6),.02); prism([(-.36,0),(.36,0),(.36,.55),(.22,.8),(0,.9),(-.22,.8),(-.36,.55)],.12,M('f'),(0,-1.18,.62),.01)
    box((1.5,1.3,2.5),M(),(0,.35,.6),.03); [box((.24,.1,.42),M('f'),(x,-.32,2.35),.02) for x in (-.42,0,.42)]; turm(0,.4,.62,3.5,.6); cyl(.03,.8,M(),(0,.4,5.4),0,n=8); box((.5,.04,.3),M('rot'),(.27,.4,5.85),0)
def torii():
    sockel(); [box((1.7-.1*i,.9,.16),M(),(-.35,-1.35+.35*i,.3+.16*i),.02) for i in range(3)]; r=M('rot'); [cyl(.17,3.1,r,(-.35+s*1.05,-.2,.6),.02,r2=.14) for s in (-1,1)]; box((3.3,.32,.24),r,(-.35,-.2,3.55),.03); box((3.7,.42,.16),M(),(-.35,-.2,3.79),.03); box((2.6,.2,.2),r,(-.35,-.2,2.85),.02); box((.22,.16,.5),r,(-.35,-.2,3.05),.02)
    p=[(1.45,.7,.3),(1.55,.75,1.2),(1.3,.8,2.2),(1.5,.8,3.1)]; [ (lambda a,b,q:(lambda o:setattr(o,'rotation_euler',(Vector(b)-Vector(a)).to_track_quat('Z','Y').to_euler()))(cyl(q,(Vector(b)-Vector(a)).length*1.08,M(),a,0,r2=q*.8,n=16)))(p[i],p[i+1],.3-.05*i) for i in range(3)]
    [sph(q,M('rosa'),(x,y,z),n=16) for q,x,y,z in ((1.0,1.4,.8,4.0),(.75,.55,.9,4.1),(.7,2.0,.5,3.6),(.75,1.7,.9,4.8),(.62,.9,.7,4.9),(.55,1.3,.8,5.45),(.5,.0,.9,3.95))]
    for x,y in ((-1.9,-.9),(1.0,-1.5)): cyl(.2,.7,M(),(x,y,.3),.02); box((.42,.42,.34),M('f'),(x,y,1.0),.03); cyl(.42,.26,M(),(x,y,1.34),.02,r2=.05,n=4,rot=(0,0,math.pi/4))
    [sph(.09,M('rosa'),(x,y,.38),n=8) for x,y in ((.4,-1.2),(1.7,-1.0),(-1.3,-1.6),(.1,-1.9),(-1.9,.2),(1.9,-.2))]
def huette():
    sockel(); [sph(r,M(),(x,y,.2),sc=(1.3,1,.5),n=16) for r,x,y in ((1.2,-.8,.8),(1.0,1.1,.7),(.7,-1.3,-.9))]; box((2.4,1.8,1.5),M(),(0,.1,.45),.02); [box((2.5,.05,.05),M(),(0,-.82,.6+i*.22),0) for i in range(6)]; prism([(-1.65,-.12),(0,1.62),(1.65,-.12),(1.5,-.30),(0,1.26),(-1.5,-.30)],2.4,M(),(0,.1,1.95),.03); prism([(-1.2,0),(1.2,0),(0,1.35)],1.8,M(),(0,.1,1.9),.0)
    [box((.5,.08,.55),M('f'),(x,-.82,1.05),.02) for x in (-.75,.75)]; [ (box((.05,.1,.55),M(),(x,-.86,1.05),0),box((.5,.1,.05),M(),(x,-.86,1.3),0)) for x in (-.75,.75)]; box((.5,.1,.95),M('rot'),(0,-.82,.45),.02); cyl(.24,.1,M('f'),(0,-.78,2.55),.0,rot=(math.pi/2,0,0),n=24); box((.42,.42,1.3),M(),(.85,.5,2.6),.02); box((.54,.54,.16),M(),(.85,.5,3.85),.02); [sph(q,M('gelb'),(.85+dx,.5,z),n=14) for q,dx,z in ((.24,0,4.25),(.32,.12,4.65),(.4,.0,5.15))]
    tanne(-1.75,.5,1.45); tanne(1.8,-.35,1.0); tanne(-1.7,-.9,.75)
def pilzhaus():
    sockel(); sph(1.5,M('gruen'),(0,0,.25),sc=(1.25,1.2,.3)); lathe([(1.25,.4),(1.12,1.0),(1.0,1.7),(.98,2.3),(1.15,2.9)],M()); lathe([(1.0,2.75),(2.0,2.72),(2.3,2.95),(2.28,3.3),(2.02,3.95),(1.55,4.6),(.95,5.1),(.4,5.32),(.02,5.36)],M('rot')); [ (lambda o:None)(sph(q,M('f'),(2.05*math.cos(a)*c_,2.05*math.sin(a)*c_,z),n=16,sc=(1,1,.8))) for q,a,c_,z in ((.34,-1.57,.92,3.95),(.26,-.75,.98,3.65),(.28,-2.4,.96,3.7),(.24,-1.15,.62,4.72),(.22,-2.2,.62,4.72),(.2,-.1,.98,3.6),(.2,-3.1,.98,3.6))]
    prism([(-.34,0),(.34,0),(.34,.62),(.2,.88),(0,.96),(-.2,.88),(-.34,.62)],.14,M(),(-.1,-1.13,.45),.02); prism([(-.24,0),(.24,0),(.24,.6),(0,.82),(-.24,.6)],.14,M('f'),(-.1,-1.18,.5),.01); [ (torus(.24,.06,M(),(x,y,1.95),rot=(math.pi/2,0,z)),cyl(.22,.1,M('f'),(x,y+.05,1.95),0,rot=(math.pi/2,0,z),n=24)) for x,y,z in ((.62,-.86,.62),(-.66,-.84,-.62))]; cyl(.2,.9,M(),(1.05,.3,4.6),.02); cyl(.32,.22,M(),(1.05,.3,5.45),.02,r2=.2)
    [ (cyl(.07,.4,M(),(x,y,.4),0,n=10),sph(.24,M('rosa'),(x,y,.8),sc=(1,1,.7),n=14)) for x,y in ((1.7,-.8),(1.35,-1.35),(-1.75,-.75))]
def mond():
    sockel(1.8); lathe([(1.4,.3),(.9,.5),(.7,.75)],M()); c=Vector((0,0,2.45)); o=sph(1.9,M('mond'),c,n=48); r=random.Random(8); me=o.data; K=[(Vector((r.gauss(0,1),r.gauss(-.6,1),r.gauss(0,1))).normalized(),r.uniform(.16,.42)) for _ in range(34)]
    for v in me.vertices:
        n=v.co.normalized(); d=0
        for q,w in K:
            a=n.angle(q)/w
            if a<1.25: d+=(-.11*w/.3*(1-a*a) if a<.9 else .035*w/.3*math.sin((a-.9)/.35*math.pi))
        v.co=n*(1.9+d)
    w=M(); z=4.25; [sph(.2,w,(s*.2,-.02,z+.14),sc=(.9,1.2,.8),n=14) for s in (-1,1)]; [cyl(.17,.5,w,(s*.19,0,z+.15),.04,n=20) for s in (-1,1)]; sph(.42,w,(0,0,z+.95),sc=(1,.85,1.05)); box((.6,.3,.75),w,(0,.36,z+.6),.08); sph(.42,w,(0,0,z+1.62)); sph(.32,M('f'),(0,-.16,z+1.62),sc=(1,.95,.8)); [setattr(cyl(.13,.62,w,(s*.36,0,z+1.18),.05,n=16),'rotation_euler',(0,s*(2.5 if s<0 else 1.0),0)) for s in (-1,1)]
    cyl(.035,1.7,w,(1.02,0,3.95),0,n=10); box((.75,.05,.46),M('rot'),(1.42,0,5.15),0)
ALLE="leuchtturm saturn rakete burg torii huette pilzhaus mond".split(); NZ=26; OBEN=dict(leuchtturm=6.25,saturn=5.4,rakete=6.4,burg=6.2,torii=6.05,huette=5.6,pilzhaus=5.75,mond=6.35)
def szene(mode):
    global MODE; MODE=mode; ZN.clear(); MM.clear()
    g=mode=='g'; bl.reset(world=(.05,.07,.16) if g else (.62,.70,.92),ws=.35 if g else .55,sun=.12 if g else 2.4,sundir=(48,0,-42),samples=14 if not g else 48); S=bpy.context.scene; S.cycles.transparent_max_bounces=24
    rect(0,0,80,80,mat((34,38,56),.55),-.22); box((7.4,7.4,.16),mat((56,62,84),.35,.2),(0,0,-.2),.08); [rect(x,0,.02,7.0,mat((96,106,138),.5),-.034) for x in np.arange(-3,3.1,1)]; [rect(0,y,7.0,.02,mat((96,106,138),.5),-.033) for y in np.arange(-3,3.1,1)]
    [box((.5,.5,11),mat((44,48,68),.4,.4),(s*4.1,3.4,-.2),.06) for s in (-1,1)]; [box((.10,.06,11),mat((255,122,40),.4,emit=.0 if g else .35),(s*4.1,3.12,-.2),0) for s in (-1,1)]; box((8.7,.4,.5),mat((44,48,68),.4,.4),(0,3.4,10.2),.05); box((40,.2,30),mat((30,34,52),.8),(0,9,-1),0)
    c=S.camera; c.data.type='PERSP'; c.data.sensor_fit='HORIZONTAL'; c.data.lens=36*2350/1080; loc=Vector((0,-18.5,8.6)); c.location=loc; c.rotation_euler=(Vector((0,0,2.75))-loc).to_track_quat('-Z','Y').to_euler(); S.render.resolution_x=1080; S.render.resolution_y=1920; S.render.resolution_percentage=100; S.render.film_transparent=False; S.render.image_settings.file_format='PNG'; return S
def rand(S,x0,y0,x1,y1): S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x=x0/1080; S.render.border_max_x=x1/1080; S.render.border_min_y=1-y1/1920; S.render.border_max_y=1-y0/1920
BOX=(150,480,930,1440)
def render(S,fn): S.render.filepath=os.path.abspath(fn); bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='bg': S=szene('w'); render(S,'d/bg.png'); bpy.context.view_layer.update(); json.dump({f"{x},{y},{z}":[w2c(S,S.camera,Vector((x,y,z))).x*1080,1920-w2c(S,S.camera,Vector((x,y,z))).y*1920] for x in (-3,0,3) for y in (0,) for z in (0,3,6)},open('d/proj.json','w'))
    elif a=='test':
        for n in sys.argv[2:]:
            S=szene('g'); globals()[n](); S.render.resolution_percentage=40; S.cycles.samples=12; render(S,f'd/t_{n}_g.png'); S=szene('w'); globals()[n](); S.render.resolution_percentage=40; S.cycles.samples=12
            for q in (.55,1.2): 
                for m in ZN: m.inputs[1].default_value=q*OBEN[n]
                render(S,f'd/t_{n}_{q}.png')
    else:
        for n in sys.argv[2:]:
            t0=time.time(); S=szene('g'); globals()[n](); render(S,f'd/{n}_g.png'); S=szene('w'); globals()[n](); rand(S,*(BOX if n in('saturn','torii') else (230,480,860,1440))); S.cycles.max_bounces=3; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.transparent_max_bounces=12; S.cycles.samples=8; S.cycles.adaptive_min_samples=4; S.cycles.adaptive_threshold=.1
            for i in range(1,NZ+1):
                for m in ZN: m.inputs[1].default_value=OBEN[n]*i/NZ if i<NZ else 99
                render(S,f'd/{n}_{i:02d}.png')
            print('FERTIG',n,round(time.time()-t0),flush=True)
