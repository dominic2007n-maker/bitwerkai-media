import core as K; from core import *; from lib2 import CH
K.R[:]=[(4.,3.,"STOPP, wenn das","Handy KOMPLETT ist",(14,8,46),((112,40,255),(255,46,140),(40,90,255)),(255,100,180)),(4.,3.,"STOPP bei der","Sonnenfinsternis",(20,8,20),((255,120,30),(130,30,160),(255,60,60)),(255,190,70)),(4.,3.,"STOPP, wenn das","Bild GERADE hängt",(6,34,34),((0,200,150),(0,120,220),(150,255,120)),(110,255,180)),(4.,3.,"STOPP genau","auf Stockwerk 7",(8,16,48),((0,150,255),(90,60,255),(0,220,230)),(90,215,255)),(4.,3.,"STOPP, wenn die","Wellen FLACH sind",(34,6,34),((255,40,150),(110,50,255),(0,170,255)),(255,130,220)),K.R[5]]
K.ST=ST=np.cumsum([0]+[r[0] for r in K.R]); K.TOTAL=TOTAL=float(ST[-1]); K.N=N=round(TOTAL*FPS)
def a1(c,t,o):
    w,h=330,650; d=o if o<0 else o*.55; r=random.Random(6); gl=math.exp(-abs(o)*7); glow(c,540,870,620,(255,120,220),.15+.5*gl)
    for i in range(3):
        for j in range(4):
            a=math.atan2(j-1.5,i-1)+r.uniform(-.5,.5); v=r.uniform(100,170); x,y=math.cos(a)*v*d,math.sin(a)*v*d*.3; an=r.uniform(-1.0,1.0)*d; cx,cy=(i-1)*w/3,(j-1.5)*h/4; c.save(); c.translate(540-x+cx,870-y+cy); c.rotate(an); c.translate(-cx,-cy); c.rectangle(-w/2+i*w/3-.6,-h/2+j*h/4-.6,w/3+1.2,h/4+1.2); c.clip(); phone(c,w,h); c.restore()
    if o>0: ring(c,540,870,o/.7,700,(255,120,220),18)
def a2(c,t,o):
    x=540; m=540-o*175 if o<0 else 540-o*120; tot=math.exp(-(o*3.2)**2); cy=850; glow(c,x,cy,560,(255,170,50),.55); n=40
    for i in range(n): a=i*TAU/n+t*.12; L=(250+60*math.sin(i*2.7+t*3))*(.55+1.0*tot); c.set_source(C.RadialGradient(x,cy,190,x,cy,190+L)); g=c.get_source(); g.add_color_stop_rgba(0,1,.85,.5,.75); g.add_color_stop_rgba(1,1,.5,.2,0); c.new_path(); c.move_to(x+190*math.cos(a-.05),cy+190*math.sin(a-.05)); c.line_to(x+(190+L)*math.cos(a),cy+(190+L)*math.sin(a)); c.line_to(x+190*math.cos(a+.05),cy+190*math.sin(a+.05)); c.close_path(); c.fill()
    c.new_path(); c.arc(x,cy,200,0,TAU); g=C.RadialGradient(x-60,cy-60,20,x,cy,200); g.add_color_stop_rgb(0,1,.97,.75); g.add_color_stop_rgb(1,1,.66,.16); c.set_source(g); c.fill(); c.new_path(); c.arc(m,cy,200,0,TAU); g=C.RadialGradient(m-70,cy-80,20,m,cy,200); g.add_color_stop_rgb(0,.16,.12,.24); g.add_color_stop_rgb(1,.05,.03,.09); c.set_source(g); c.fill()
    for dx,dy,q in ((-70,-40,34),(50,60,46),(60,-90,22),(-40,90,18)): c.new_path(); c.arc(m+dx,cy+dy,q,0,TAU); col(c,(255,255,255),.045); c.fill()
def a3(c,t,o):
    an=-o*.30 if o<0 else -o*.24; c.save(); c.translate(540,600); c.new_path(); c.arc(0,0,14,0,TAU); col(c,(240,240,250)); c.fill(); c.scale(.9,.9); c.rotate(an); col(c,(230,230,240)); c.set_line_width(5); c.move_to(0,0); c.line_to(-220,120); c.move_to(0,0); c.line_to(220,120); c.stroke(); soft(c,14,360,330,260,.35); rr(c,-320,110,640,460,16); c.set_source(grad(-320,110,320,570,(0,(255,200,90)),(.5,(190,110,40)),(1,(120,60,20)))); c.fill(); c.rectangle(-280,150,560,380); c.clip(); c.set_source(grad(0,150,0,530,(0,(255,120,140)),(.6,(255,200,120)),(1,(60,110,190)))); c.paint(); col(c,(255,245,190)); c.new_path(); c.arc(110,320,52,0,TAU); c.fill()
    for q,h,k in ((0,150,(110,60,150)),(1,95,(60,30,100))): c.new_path(); c.move_to(-280,530); [c.line_to(-280+i*80,530-h-(46 if (i+q)%2 else 0)) for i in range(8)]; c.line_to(280,530); c.close_path(); col(c,k); c.fill()
    c.restore(); x=cl(-an/.5,-1,1)*190; rr(c,270,1172,540,62,31); c.set_source(grad(0,1172,0,1234,(0,(190,255,90)),(1,(110,200,40)))); c.fill(); rr(c,540-x-52,1182,104,42,21); col(c,(245,255,225),.95); c.fill(); col(c,(20,50,10)); c.set_line_width(5); [ (c.move_to(q,1172),c.line_to(q,1234),c.stroke()) for q in (478,602) ]
def a4(c,t,o):
    v=430; off=o*v if o<0 else o*300; c.save(); rr(c,170,540,740,660,30); c.clip(); col(c,(16,20,44)); c.paint()
    for n in range(2,13):
        y=870-(n-7)*430+off
        if -300<y-870<900 or True:
            k=n==7; col(c,(38,46,92) if not k else (30,90,120)); c.rectangle(170,y-200,740,400); c.fill(); col(c,(90,100,160)); c.rectangle(170,y+200,740,30); c.fill(); rr(c,560,y-150,250,350,10); c.set_source(grad(560,0,810,0,(0,(150,158,190)),(.49,(205,210,232)),(.5,(120,126,160)),(1,(190,196,220)))); c.fill(); text(c,str(n),365,y+70,230,"Black",(255,255,255) if not k else (110,235,255))
    c.restore(); g=math.exp(-abs(o)*5); col(c,(110,235,255)); c.set_line_width(12); rr(c,170,662,740,416,24); c.stroke(); c.set_line_width(5); rr(c,170,540,740,660,30); col(c,(255,255,255),.4); c.stroke()
    for s in (-1,1): X=540+s*400; c.new_path(); c.move_to(X-s*0,870); c.line_to(X+s*44,840); c.line_to(X+s*44,900); c.close_path(); col(c,(110,235,255)); c.fill()
def a5(c,t,o):
    A=cl(abs(o)/3)**.8; n=17; g=math.exp(-abs(o)*6)
    for i in range(n):
        y=570+i*38; h=i/(n-1); kc=tuple(int(lerp(a,b,h)) for a,b in zip((255,90,190),(80,190,255))); col(c,kc,.95); c.set_line_width(6+5*g); c.set_line_join(1); c.new_path()
        for x in range(90,991,12): e=math.sin((x-90)/900*math.pi); c.line_to(x,y+A*e*(120*math.sin(x*.011+t*4+i*.35)+55*math.sin(x*.027-t*5+i*.6)))
        c.stroke()
    if o>0: ring(c,540,870,o/.7,680,(255,130,220),14)
K.DR[:]=[a1,a2,a3,a4,a5]; frame=K.frame
def snd3(name,ch,sty=0):
    import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise,tm
    S.start(K.TOTAL); H_=[K.ST[i]+3 for i in range(5)]; S.beat(K.TOTAL,.5,CH[ch],lambda t:any(h-.52<t<h-.01 for h in H_),sty); f="f"
    for i in range(1,6): put(f,whoosh(.34),K.ST[i]-.28,.55); put(f,boom(.7),K.ST[i],.3)
    for i,h in enumerate(H_):
        x=tm(3)/3; put(f,np.sin(2*np.pi*np.cumsum((150+40*i)*2**(2*x**1.6))/48000)*x**2*(1+.3*np.sin(2*np.pi*(4+14*x)*tm(3))),h-3,.10); put(f,rise(1),h-1,.18); [put(f,click(1500+400*(j%2)),h-3+j*.25,.4) for j in range(12)]; [put(f,ding(q*2**([0,2,4,5,7][i]/12),1.3,3.6),h+j*.05,.2) for j,q in enumerate((523,659,784,1047))]; put(f,boom(.9),h,.65)
    a=K.ST[5]; [put(f,pop(330*2**(k*3/12)),a+.5+k*.25,.42) for k in range(4)]; put(f,ding(1047,.9,5),a+1.72,.26); put(f,ding(1568,.9,5),a+1.8,.2); S.save(name+".wav",H_)
def sound(): snd3("stopp3",0)
