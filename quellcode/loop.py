from lib2 import *; from fehlt import ic
L,PER=4,2.6; TOTAL=L*PER; N=round(TOTAL*FPS); K=.315; ROT=.42; CX,CY=560,985
PL=[P5,P3,P4,P2]
# Fixpunkt der Aehnlichkeit: p = c + K*R(p-mitte)
R=np.array([[math.cos(ROT),-math.sin(ROT)],[math.sin(ROT),math.cos(ROT)]])*K; M0=np.array([540,960]); CC=np.array([CX,CY]); FP=np.linalg.solve(np.eye(2)-R,CC-R@M0)
def level(c,i,T,depth):
    base,bl,acc=PL[i%4]; c.set_source(grad(0,0,1080,1920,(0,tuple(min(255,int(v*.55+b)) for v,b in zip(bl[0],base))),(.5,base),(1,tuple(min(255,int(v*.5+b)) for v,b in zip(bl[1],base))))); c.rectangle(-40,-40,1160,2000); c.fill()
    r=random.Random(i%4*7+1); order=list(range(9)); r.shuffle(order)
    for j in range(16):
        a=j*TAU/16+.2; x=540+math.cos(a)*(430+60*(j%2)); y=960+math.sin(a)*(800+70*(j%3==0)); c.save(); c.translate(x,y); c.rotate(.5*math.sin(TAU*T/PER+j)); s=120+30*(j%3); rr(c,-s/2,-s/2,s,s,s*.24); col(c,acc,.20); c.fill_preserve(); col(c,acc,.8); c.set_line_width(4); c.stroke(); c.scale(s*.72,s*.72); ic(c,order[j%9]); c.restore()
    if i%4==2: rr(c,190,1530,700,150,40); col(c,(10,10,18),.85); c.fill_preserve(); col(c,(255,122,26)); c.set_line_width(5); c.stroke(); text(c,"Meine 3D-Druck-Modelle:",540,1586,36,"SemiBold",(215,218,228)); text(c,"cults3d.com/@schichtwerkdsgn",540,1646,42,"ExtraBold",(255,150,60),maxw=640)
    c.save(); c.translate(CX,CY); c.rotate(ROT); c.scale(K,K); c.translate(-540,-960); glow(c,540,960,1500,acc,.35); rr(c,-70,-70,1220,2060,190); c.set_source(grad(-70,0,1150,0,(0,(120,125,145)),(.5,(232,235,246)),(1,(105,110,130)))); c.fill(); rr(c,-28,-28,1136,1976,150); col(c,(6,6,12)); c.fill(); rr(c,0,0,1080,1920,128); c.clip()
    if depth>0: level(c,i+1,T,depth-1)
    c.restore(); c.save(); c.translate(CX,CY); c.rotate(ROT); c.scale(K,K); rr(c,-150,-925,300,74,37); col(c,(4,4,8)); c.fill(); c.restore()
def frame(g):
    T=g/FPS; z=T/PER; im=np.zeros((H,W,4),np.uint8); im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf); n=int(z+1e-9); f=z-n; f2=lerp(f,io(f),.45)
    c.save(); c.translate(*FP); s=K**(-f2); c.scale(s,s); c.rotate(-ROT*f2); c.translate(*(-FP))
    # eine Ebene weiter aussen, damit beim Drehen keine Ecken leer bleiben
    c.save(); c.translate(540,960); c.scale(1/K,1/K); c.rotate(-ROT); c.translate(-CX,-CY); level(c,n-1,T,5); c.restore(); c.restore()
    c.set_source(grad(0,0,0,560,(0,(0,0,0,.72)),(1,(0,0,0,0)))); c.rectangle(0,0,W,560); c.fill(); c.set_source(grad(0,1250,0,1920,(0,(0,0,0,0)),(1,(0,0,0,.7)))); c.rectangle(0,1250,W,670); c.fill()
    text(c,"Wo fängt das Video",540,300,84,"ExtraBold",shadow=.5,maxw=920); text(c,"NEU AN?",540,436,160,"Black",(255,212,40),shadow=.5); pill(c,"Findest du die Stelle?",1420,TAU*T/PER*2/9*1.0 if False else 0,1,True)
    return fin(c,sf,im,9,9,True,P1,(0,0,0))
def sound():
    import slib as S; from slib import put,whoosh,boom,pop,click
    S.start(TOTAL); SR=48000; t=np.arange(S.NS)/SR; v=np.zeros(S.NS)  # Shepard-Ton: steigt endlos, Anfang = Ende
    for o in range(8):
        x=(t/TOTAL*2+o)%8; f=55*2**x; ph=2*np.pi*np.cumsum(f)/SR; a=np.exp(-((x-4)/1.7)**2); v+=a*(np.sin(ph)+.3*np.sin(2*ph))
    S.mus+=v[:,None]*.05; b=PER/6
    for q in range(L*6):
        put("m",S.kick(),q*b,.6); [put("m",S.flt(S.ns(.045),8000,t="high")*np.exp(-S.tm(.045)*80),q*b+j*b/4,.08,.35*(-1)**j) for j in range(4)]
        if q%2: put("m",S.flt(S.ns(.18),1100,7000)*np.exp(-S.tm(.18)*22),q*b,.16)
        r=(33,36,31,29)[q//6%4]; [put("m",S.flt(np.sign(np.sin(2*np.pi*S.hz(r)*S.tm(.12))),600)*np.exp(-S.tm(.12)*9),q*b+j*b/4,.16) for j in(1,2,3)]
    for i in range(L): put("f",whoosh(.6),i*PER+PER*.5-.3,.35); put("f",boom(.6),i*PER+.01,.35)
    S.save("loop.wav")
