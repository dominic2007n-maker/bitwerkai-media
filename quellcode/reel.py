import tr as LG, cairocffi as C, numpy as np, cv2, math, random, sys, subprocess
W,H,FPS=1080,1920,60; TAU=math.tau
# (Dauer, Treffer, Zeile1, Zeile2, Grundfarbe, Blobfarben, Akzent)
R=[(4.0,3.0,"STOPP das Video,","bevor dein Handy aufschlägt!",(16,10,44),((112,40,255),(255,46,140),(40,90,255)),(255,70,150)),
   (4.0,3.0,"STOPP bei","genau 100 %",(4,26,30),((0,210,130),(0,130,255),(120,255,90)),(60,255,150)),
   (4.0,3.0,"STOPP, wenn der","Stecker endlich passt",(6,16,48),((0,160,255),(90,60,255),(0,230,240)),(60,200,255)),
   (3.0,2.0,"STOPP, wenn der","Toast ganz oben ist",(44,16,8),((255,120,20),(255,50,60),(255,200,40)),(255,170,40)),
   (4.0,3.0,"STOPP um","Punkt Mitternacht",(20,6,40),((255,40,170),(120,50,255),(255,170,40)),(255,200,70)),
   (4.5,None,"","",(14,10,40),((112,40,255),(0,190,255),(255,70,150)),(255,212,40))]
ST=np.cumsum([0]+[r[0] for r in R]); TOTAL=float(ST[-1]); N=round(TOTAL*FPS)
cl=lambda x,a=0.,b=1.: max(a,min(b,x)); lerp=lambda a,b,x:a+(b-a)*x
def io(x): x=cl(x); return x*x*(3-2*x)
def expo(x): x=cl(x); return 1-2**(-10*x) if x<1 else 1.
def back(x,s=1.9): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def spring(x): return 0. if x<=0 else 1-math.exp(-6.5*x)*math.cos(15*x)
def col(c,rgb,a=1): c.set_source_rgba(rgb[0]/255,rgb[1]/255,rgb[2]/255,a)
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-TAU/4,0); c.arc(x+w-r,y+h-r,r,0,TAU/4); c.arc(x+r,y+h-r,r,TAU/4,TAU/2); c.arc(x+r,y+r,r,TAU/2,TAU*.75); c.close_path()
def grad(x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,k in st: g.add_color_stop_rgba(p,k[0]/255,k[1]/255,k[2]/255,k[3] if len(k)>3 else 1)
    return g
def font(c,w,s): c.select_font_face("Inter "+w if w else "Inter"); c.set_font_size(s)
def adv(c,s): return c.text_extents(LG.T(s,0))[4]
def text(c,s,x,y,size,w="Black",rgb=(255,255,255),a=1,anchor="m",maxw=None,shadow=0):
    s=LG.T(s); font(c,w,size)
    if maxw and adv(c,s)>maxw: size*=maxw/adv(c,s); font(c,w,size)
    q=adv(c,s); x0=x-(q/2 if anchor=="m" else q if anchor=="r" else 0)
    if shadow: col(c,(0,0,0),shadow*a); c.move_to(x0,y+size*.06); c.show_text(s)
    col(c,rgb,a); c.move_to(x0,y); c.show_text(s); return size
def pop_text(c,s,x,y,size,t,rgb,w="Black",maxw=920,d=.022):
    """Buchstaben federn einzeln rein"""
    s=LG.T(s)
    font(c,w,size)
    if adv(c,s)>maxw: size*=maxw/adv(c,s); font(c,w,size)
    x0=x-adv(c,s)/2
    for i,ch in enumerate(s):
        q=spring((t-i*d)*1.5) if t<9 else 1; 
        if q>.01 and ch!=" ":
            px=x0+adv(c,s[:i]+"|")-adv(c,"|"); wd=adv(c,ch); c.save(); c.translate(px+wd/2,y+(1-q)*70); c.rotate((1-q)*.5); c.scale(max(q,.02),max(q,.02))
            col(c,(0,0,0),.35); c.move_to(-wd/2,size*.06); LG.SHOW(c,ch); col(c,rgb,min(1,q*1.5)); c.move_to(-wd/2,0); LG.SHOW(c,ch); c.restore()
gy,gx=np.mgrid[0:240,0:135].astype(np.float32); gx/=135; gy/=135
def bg(base,blobs,t,boost=0):
    a=np.empty((240,135,3),np.float32); a[:]=base
    for i,b in enumerate(blobs):
        cx=.5+.42*math.sin(t*.9+i*2.1); cy=.89+.62*math.cos(t*.7+i*1.7); g=np.exp(-((gx-cx)**2+(gy-cy)**2)/(.10+.03*math.sin(t+i)))*(.42+boost)
        a+=g[...,None]*np.array(b,np.float32)*.62
    v=1-.5*np.clip(((gx-.5)**2+(gy-.89)**2*.5)*1.1,0,1); a*=v[...,None]
    im=cv2.resize(np.clip(a,0,255),(W,H),interpolation=cv2.INTER_CUBIC); return np.clip(im,0,255).astype(np.uint8)
def dots(c,t,acc,big):
    c.save(); off=(t*46)%72; col(c,(255,255,255),.075)
    for j in range(28):
        for i in range(16): c.arc(i*72,j*72-off,2.6,0,TAU); c.fill()
    c.restore(); font(c,"Black",760); s=big; q=adv(c,s); c.save(); c.translate(540,840); c.rotate(-.10+.03*math.sin(t)); c.move_to(-q/2+40*math.sin(t*.8),270); c.text_path(s); col(c,(255,255,255),.10); c.set_line_width(4); c.stroke(); c.restore()
def ring(c,x,y,p,R_,rgb,lw=16):
    if 0<p<1: c.new_path(); col(c,rgb,(1-p)**1.4); c.set_line_width(max(.5,lw*(1-p))); c.arc(x,y,R_*expo(p),0,TAU); c.stroke()
def parts(c,x,y,dt,n,sp,cols,seed=1,g=1500,life=1.0,sq=True,up=0):
    if dt<=0 or dt>life: return
    r=random.Random(seed)
    for i in range(n):
        a=r.uniform(0,TAU); v=r.uniform(.25,1)*sp; px=x+math.cos(a)*v*dt; py=y+(math.sin(a)*v-up)*dt+.5*g*dt*dt; s=r.uniform(6,18)*(1-dt/life); k=cols[i%len(cols)]; c.save(); c.translate(px,py); c.rotate(a+dt*r.uniform(-14,14)); col(c,k,min(1,2*(1-dt/life)))
        if sq: c.rectangle(-s/2,-s/3,s,s*.66)
        else: c.new_path(); c.arc(0,0,s*.4,0,TAU)
        c.fill(); c.restore()
def bolt(c,x,y,s,rgb,a=1):
    c.move_to(x+.12*s,y-.5*s)
    for p,q in ((-.30,.08),(-.03,.08),(-.12,.5),(.30,-.10),(.04,-.10)): c.line_to(x+p*s,y+q*s)
    c.close_path(); col(c,rgb,a); c.fill()
def phone(c,w,h,crack=0,dead=0,t=0):
    rr(c,-w/2,-h/2,w,h,w*.15); c.set_source(grad(-w/2,0,w/2,0,(0,(120,125,145)),(.5,(225,228,240)),(1,(105,110,130)))); c.fill()
    m=w*.045; rr(c,-w/2+m,-h/2+m,w-2*m,h-2*m,w*.115); c.save(); c.clip_preserve(); c.set_source(grad(-w/2,-h/2,w/2,h/2,(0,(255,90,150)),(.5,(130,70,255)),(1,(30,190,255))) if not dead else grad(0,-h/2,0,h/2,(0,(26,26,36)),(1,(10,10,16)))); c.paint()
    if not dead:
        text(c,"09:41",0,-h*.20,w*.25,"Bold"); 
        for i in range(2): rr(c,-w*.37,h*(-.04+.17*i),w*.74,h*.13,w*.06); col(c,(255,255,255),.28); c.fill()
    c.new_path(); c.move_to(-w*.5,h*.1); c.line_to(w*.1,-h*.5); c.line_to(w*.32,-h*.5); c.line_to(-w*.5,h*.32); c.close_path(); col(c,(255,255,255),.10); c.fill()
    if crack>0:
        r=random.Random(5); ox,oy=w*.30,h*.36
        for i in range(17):
            a=i/17*TAU+r.uniform(-.15,.15); x,y=ox,oy; c.move_to(x,y)
            for k in range(6): a+=r.uniform(-.35,.35); L=w*.20*r.uniform(.6,1.4)*crack; x+=math.cos(a)*L; y+=math.sin(a)*L; c.line_to(x,y)
            col(c,(255,255,255),.85); c.set_line_width(w*.012); c.stroke()
        for q in (.10,.22,.38):
            c.new_path()
            for i in range(14): a=i/13*TAU; d=w*q*r.uniform(.8,1.2)*crack; c.line_to(ox+math.cos(a)*d,oy+math.sin(a)*d)
            col(c,(255,255,255),.6); c.set_line_width(w*.008); c.stroke()
    c.restore(); rr(c,-w*.13,-h/2+m*1.9,w*.26,w*.075,w*.037); col(c,(0,0,0)); c.fill()
def soft(c,x,y,rx,ry,a):
    c.save(); c.translate(x,y); c.scale(rx,ry); g=C.RadialGradient(0,0,0,0,0,1); g.add_color_stop_rgba(0,0,0,0,a); g.add_color_stop_rgba(1,0,0,0,0); c.set_source(g); c.arc(0,0,1,0,TAU); c.fill(); c.restore()
def glow(c,x,y,r,rgb,a):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*[k/255 for k in rgb],a); g.add_color_stop_rgba(1,*[k/255 for k in rgb],0); c.set_source(g); c.arc(x,y,r,0,TAU); c.fill()
# ---------- Runden (t lokal, o = t - Treffer)
def r1(c,t,o):
    fl=1205; w,h=164,312; c.set_source(grad(0,fl,0,fl+420,(0,(255,255,255,.16)),(1,(255,255,255,0)))); c.rectangle(0,fl,W,420); c.fill(); col(c,(255,255,255),.8); c.rectangle(0,fl-2,W,4); c.fill()
    fall=.62; x=540; ang=0; ysw=712
    def low(a): return h/2*abs(math.cos(a))+w/2*abs(math.sin(a))-14*abs(math.sin(a*2))
    if o<-fall: ang=.05*math.sin(t*5)+.012*math.sin(t*55)*io((o+1.6)/.9); y=ysw
    elif o<=0: u=(o+fall)/fall; ang=lerp(0,-.30,u); y=lerp(ysw,fl-low(-.30),u*u)
    else:
        b=max(0,150*math.sin(min(1,o/.42)*math.pi)) if o<.42 else max(0,34*math.sin(min(1,(o-.42)/.2)*math.pi)); ang=lerp(-.30,-1.44,io(o/.42)); y=fl-low(ang)-b
    soft(c,x,fl+10,lerp(80,190,cl((y-650)/420)),26,.55)
    # Greifer
    op=back((o+fall+.05)/.22) if o>-fall-.05 else 0; gy_=0 if o<-fall else -14*io((o+fall)/.5); cxx=x+(math.sin(t*5)*8 if o<-fall else 0)
    c.save(); c.translate(cxx,gy_+170); rr(c,-26,-260,52,560,16); c.set_source(grad(-26,0,26,0,(0,(60,64,84)),(.5,(170,176,200)),(1,(50,54,72)))); c.fill(); rr(c,-120,285,240,64,26); c.set_source(grad(0,285,0,349,(0,(255,150,60)),(1,(235,90,20)))); c.fill(); col(c,(20,16,30)); c.arc(0,317,13,0,TAU); c.fill()
    for s in (-1,1):
        c.save(); c.translate(s*84,335); c.rotate(-s*.62*op); c.move_to(-16,0); c.line_to(16,0); c.line_to(16+s*8,130); c.line_to(-s*4+s*6,190); c.line_to(-s*24,190); c.line_to(-16-s*0,120); c.close_path(); c.set_source(grad(-20,0,20,0,(0,(200,205,225)),(1,(110,115,140)))); c.fill(); c.restore()
    c.restore()
    if -fall<o<=0:
        for i in range(9): u=(o+fall)/fall; xx=x-120+i*30; L=260*u*(.6+.4*math.sin(i*7)); c.set_source(grad(0,y-h/2-L-30,0,y-h/2-10,(0,(255,255,255,0)),(1,(255,255,255,.5)))); c.rectangle(xx,y-h/2-L-30,5,L+20); c.fill()
    c.save(); c.translate(x,y); c.rotate(ang); phone(c,w,h,crack=expo(o/.15) if o>.004 else 0,dead=o>.05 and (o>.5 or int(o*24)%3)); c.restore()
    if o>0: ring(c,x,fl,o/.7,520,(255,255,255),26); ring(c,x,fl,(o-.06)/.8,760,(255,70,150),16); parts(c,x+40,fl-20,o,60,900,[(255,255,255),(150,210,255),(255,120,180)],2,2100,.95,up=420)
def r2(c,t,o):
    p=100*cl(t/3.0)**1.75 if o<=0 else 100+o*42; over=cl(o/.7); bx,by,bw,bh=350,560,380,620; sh=(9*over*math.sin(t*90)) if o>0 else 0; pr=1+.03*math.sin(t*12)*over+.10*over
    c.save(); c.translate(540+sh,870); c.scale(pr,1+.02*over); c.translate(-540,-870); k=(60,255,140) if o<=.02 else tuple(int(lerp(a,b,cl(o/.2))) for a,b in zip((60,255,140),(255,50,60)))
    glow(c,540,870,560,k,.16+.22*cl(p/100)); rr(c,470,510,140,60,20); col(c,(235,240,255)); c.fill(); rr(c,bx,by,bw,bh,84); col(c,(8,14,24),.75); c.fill_preserve(); col(c,(240,244,255)); c.set_line_width(16); c.stroke()
    c.save(); rr(c,bx+24,by+24,bw-48,bh-48,62); c.clip(); lv=by+bh-24-(bh-48)*min(1,p/100)
    for q,al in ((1.6,.45),(0,1)):
        c.move_to(bx,by+bh); 
        for x in range(bx,bx+bw+1,10): am=13*(1-cl((p-94)/6)); c.line_to(x,lv+am*math.sin(x*.022+t*7+q*2)+am*.5*math.sin(x*.041-t*9+q))
        c.line_to(bx+bw,by+bh); c.close_path(); c.set_source(grad(0,by,0,by+bh,(0,(*k,al)),(1,(*[int(v*.45) for v in k],al)))); c.fill()
    r=random.Random(3)
    for i in range(22):
        u=(r.random()+t*r.uniform(.3,.8))%1; yy=by+bh-u*(bh); 
        if yy>lv+8: col(c,(255,255,255),.35); c.arc(bx+40+r.random()*(bw-80)+6*math.sin(t*4+i),yy,r.uniform(3,9),0,TAU); c.fill()
    c.restore(); rr(c,bx+46,by+50,26,bh-190,13); col(c,(255,255,255),.22); c.fill(); text(c,f"{int(p+1e-6)}%",540,905,104,"Black",shadow=.4); bolt(c,540,1030,120,(255,255,255),.95); c.restore()
    if o>0: ring(c,540,870,o/.7,640,(255,80,80),22); parts(c,540,560,o,46,900,[(255,200,60),(255,80,60),(255,255,255)],4,1500,.95)
def usb(c,flip,ok):
    """Stecker, Spitze bei y=0, Koerper nach oben"""
    s=math.cos(flip); c.save(); c.move_to(0,-330); c.curve_to(10,-520,-160,-560,-60,-900); col(c,(20,22,34)); c.set_line_width(44); c.set_line_cap(1); c.stroke_preserve(); col(c,(70,76,104)); c.set_line_width(30); c.stroke(); c.scale(max(.06,abs(s)),1); rr(c,-84,-170,168,170,10); c.set_source(grad(-84,0,84,0,(0,(130,136,155)),(.35,(245,247,255)),(1,(120,126,146)))); c.fill()
    if s>0: col(c,(40,44,60)); [ (c.rectangle(xx,-120,34,34),c.fill()) for xx in (-56,22) ]
    else: col(c,(90,96,116)); c.rectangle(-3,-170,6,170); c.fill()
    rr(c,-122,-380,244,222,34); c.set_source(grad(-122,0,122,0,(0,(34,38,58)),(.4,(78,86,124)),(1,(26,29,46)))); c.fill()
    if s>0: col(c,(80,220,255) if ok else (210,216,235)); c.set_line_width(9); c.move_to(0,-215); c.line_to(0,-325); c.move_to(0,-250); c.line_to(-34,-280); c.line_to(-34,-300); c.move_to(0,-235); c.line_to(34,-265); c.line_to(34,-290); c.stroke(); c.arc(0,-212,13,0,TAU); c.fill(); c.arc(-34,-306,10,0,TAU); c.fill(); c.rectangle(25,-308,18,18); c.fill(); c.move_to(-15,-322); c.line_to(15,-322); c.line_to(0,-348); c.close_path(); c.fill()
    c.restore()
def r3(c,t,o):
    pt=1075; contact=pt-4; up=205; y=contact-up; flip=0; ph=t%1 if t<3 else 0; k=int(t)
    for h in (1,2):
        d=t-h
        if -.24<d<=0: y=contact-up*(1-((d+.24)/.24)**2.2)
        elif 0<d<.16: y=contact-up*io(d/.16)*.9-6*abs(math.sin(d*90))
    if -.24<o<=0: y=contact-up*(1-((o+.24)/.24)**2.2)
    elif o>0: y=contact+126*back(o/.13,1.2)
    flip=math.pi*(io((t-1.28)/.32)+io((t-2.28)/.32))+math.pi*0; flip+=0
    jx=0
    for h in (1,2):
        if 0<t-h<.3: jx+=14*math.sin((t-h)*70)*math.exp(-(t-h)*9)
    ok=o>0; 
    if ok: glow(c,540,pt,620,(60,220,255),.5*math.exp(-o*1.2)+.15)
    c.save(); c.translate(540+jx,y); usb(c,flip,ok); c.restore()
    rr(c,150,pt,780,150,44); c.set_source(grad(0,pt,0,pt+150,(0,(96,104,140)),(.1,(52,58,88)),(1,(22,25,42)))); c.fill(); rr(c,540-100,pt-8,200,34,12); col(c,(8,9,16)); c.fill()
    if ok: c.save(); c.rectangle(440,pt-60,200,66); c.clip(); c.translate(540,y); usb(c,flip,ok); c.restore()
    lk=(70,255,150) if ok else (255,70,80) if any(0<t-h<.45 for h in (1,2)) else (120,126,150); glow(c,850,pt+78,70,lk,.5); col(c,lk); c.arc(850,pt+78,14,0,TAU); c.fill(); text(c,"USB",220,pt+94,44,"ExtraBold",(170,178,210),anchor="l")
    for h in (1,2):
        d=t-h
        if 0<d<.62: q=back(d/.18); c.save(); c.translate(800,800); c.rotate(.12); c.scale(q,q); col(c,(255,60,80)); c.arc(0,0,86,0,TAU); c.fill(); col(c,(255,255,255)); c.set_line_width(24); c.set_line_cap(1); c.move_to(-32,-32); c.line_to(32,32); c.move_to(32,-32); c.line_to(-32,32); c.stroke(); c.restore(); ring(c,540,contact,d/.4,200,(255,80,100),12)
    if ok: ring(c,540,pt,o/.7,700,(80,230,255),24); ring(c,540,pt,(o-.1)/.8,900,(255,255,255),10); parts(c,540,pt-20,o,46,1000,[(80,230,255),(255,255,255),(70,255,150)],6,1300,.95,False,300)
def toast(c,s=1):
    c.save(); c.scale(s,s)
    def sh(g):
        c.new_path(); c.move_to(-120+g,140-g); c.line_to(-120+g,-20); c.curve_to(-185+g,-60,-150+g,-160+g,-60,-150+g); c.line_to(60,-150+g); c.curve_to(150-g,-160+g,185-g,-60,120-g,-20); c.line_to(120-g,140-g); c.close_path(); c.set_line_join(1)
    sh(0); c.set_source(grad(0,-160,0,140,(0,(190,105,40)),(1,(150,76,24)))); c.fill(); sh(20); c.set_source(grad(0,-150,0,130,(0,(255,214,130)),(1,(240,170,80)))); c.fill(); r=random.Random(2)
    for i in range(16): col(c,(190,115,45),.45); c.arc(r.uniform(-85,85),r.uniform(-105,105),r.uniform(3,8),0,TAU); c.fill()
    rr(c,-34,-40,68,62,12); c.set_source(grad(0,-40,0,22,(0,(255,246,170)),(1,(255,222,90)))); c.fill(); c.restore()
def r4(c,t,o):
    top=960; apex=640; La=.46; q=o/La; y=apex+430*q*q if abs(q)<1 else 1070; pre=io((o+1.4)/.9) if o<-La else 0; jig=pre*4*math.sin(t*80); sq=0
    if -La<o<-La+.25: sq=.10*math.sin((o+La)/.25*math.pi)
    if o>La: sq=-.07*math.exp(-(o-La)*9)*math.cos((o-La)*30)
    glow(c,540,top,420,(255,110,20),.25+.35*pre)
    a=cl((o+.9)/.3)
    if a>0: col(c,(255,255,255),.55*a); c.set_line_width(5); c.set_dash([18,16]); c.move_to(250,apex-160); c.line_to(830,apex-160); c.stroke(); c.set_dash([]); 
    rot=.0+ .10*math.sin(q*2) if abs(q)<1 else 0
    for i in range(3):
        if abs(q)<1 and i: q2=(o-.03*i)/La; yy=apex+430*q2*q2; c.push_group(); c.save(); c.translate(540,yy); toast(c); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(.16/i)
    c.save(); c.translate(540,y); c.rotate(rot); toast(c); c.restore()
    c.save(); c.translate(540+jig,1220); c.scale(1-sq*.6,1+sq); c.translate(-540,-1220); rr(c,270,top,540,262,80); c.set_source(grad(270,top,810,top+262,(0,(255,96,70)),(.5,(235,50,60)),(1,(160,20,60)))); c.fill(); rr(c,300,top+22,480,30,15); col(c,(30,8,16)); c.fill(); rr(c,310,top+80,300,22,11); col(c,(255,255,255),.28); c.fill()
    lev=lerp(top+80,top+170,1 if o<-La else 1-back((o+La)/.12)); rr(c,796,lev,56,34,14); col(c,(245,246,255)); c.fill(); col(c,(255,220,120),.35+.65*pre); c.arc(700,top+170,26,0,TAU); c.fill(); rr(c,330,1206,80,24,10); col(c,(30,10,20)); c.fill(); rr(c,670,1206,80,24,10); c.fill(); c.restore()
    if o>-La: parts(c,540,top,o+La,30,620,[(230,160,70),(255,210,120)],8,1500,.9,up=700)
    if o>0: ring(c,540,apex,o/.6,420,(255,220,100),18)
def r5(c,t,o):
    r=random.Random(11)
    for i in range(46): col(c,(255,255,255),.25+.35*abs(math.sin(t*2+i))); c.arc(r.uniform(0,W),r.uniform(420,900),r.uniform(1.5,3.5),0,TAU); c.fill()
    for i in range(3):
        u=(o+.75-.1*i)/.75; x=(230,850,540)[i]; Y=(560,600,500)[i]
        if 0<u<1 and o<=0.0+.1*i: yy=lerp(1250,Y,expo(u*.6)/expo(.6)); c.set_source(grad(0,yy,0,yy+170,(0,(255,220,130,.95)),(1,(255,120,60,0)))); c.rectangle(x-4,yy,8,170); c.fill()
        d=o-.1*i
        if d>0: cs=[((255,90,170),(255,220,120)),((90,220,255),(255,255,255)),((255,200,60),(255,120,60))][i]; parts(c,x,Y,d,80,760,cs,20+i,240,1.0,False); ring(c,x,Y,d/.6,330,cs[0],12); glow(c,x,Y,420,cs[0],.5*math.exp(-d*5))
    s=57+t; z=o>=-1e-6; hh,mm,ss=("00","00",int(s-60+1e-6)) if z else ("23","59",int(s+1e-6)); cs=int(((s+1e-6)%1)*100); lab=[hh,mm,f"{ss:02d}"]; b=1+.05*math.exp(-((t+1e-6)%1)*9); 
    for i,q in enumerate(lab):
        x=540+(i-1)*300; k=b if i==2 or z else 1; fresh=(z and o<.4) ; c.save(); c.translate(x,850); c.scale(k*(1+.03*math.exp(-o*8) if z else 1),k); rr(c,-134,-140,268,280,48); c.set_source(grad(0,-140,0,140,(0,(255,236,190) if z else (58,34,96)),(1,(255,180,60) if z else (26,14,52)))); c.fill_preserve(); col(c,(255,255,255),.35); c.set_line_width(4); c.stroke(); text(c,q,0,70,196,"Black",(60,14,50) if z else (255,255,255)); col(c,(0,0,0),.30); c.rectangle(-134,-3,268,6); c.fill(); c.restore()
    text(c,f",{cs:02d}",540,1085,96,"Black",(255,220,120)); 
    c.move_to(0,1230); r=random.Random(4); x=0
    while x<W: w=r.randint(50,120); h=r.randint(30,120); c.line_to(x,1230-h); c.line_to(x+w,1230-h); x+=w
    c.line_to(W,1230); c.close_path(); col(c,(12,4,26)); c.fill()
    c.rectangle(0,1228,W,700); c.set_source(grad(0,1228,0,1500,(0,(12,4,26,1)),(1,(12,4,26,0)))); c.fill()
def end(c,t):
    pop_text(c,"WIE OFT",540,400,120,t,(255,255,255)); pop_text(c,"PERFEKT?",540,535,150,t-.12,(80,255,150)); 
    rows=[("5×","Reflex-Maschine",(80,255,150)),("3–4×","Richtig stark",(60,200,255)),("1–2×","Geht noch was",(255,190,50)),("0×","Nochmal von vorn!",(255,70,110))]
    for i,(a,b,k) in enumerate(rows):
        q=spring((t-.5-i*.25)*1.25); y=620+i*152
        if q<=.01: continue
        c.save(); c.translate((1-q)*(-900 if i%2 else 900),0); rr(c,110,y,860,128,36); col(c,(255,255,255),.11); c.fill_preserve(); col(c,k,.9); c.set_line_width(4); c.stroke(); rr(c,128,y+16,230,96,26); col(c,k); c.fill(); text(c,a,243,y+88,64,"Black",(14,10,30)); text(c,b,396,y+83,54,"ExtraBold",anchor="l"); c.restore()
    q=spring((t-1.7)*1.3)
    if q>.01: c.save(); c.translate(540,1330); s=q*(1+.03*math.sin(t*9)); c.scale(s,s); rr(c,-420,-62,840,124,62); col(c,(255,212,40)); c.fill(); text(c,"Schreib deinen Score!",0,22,62,"Black",(24,12,40)); c.restore()
    q=io((t-2.1)/.4)
    if q>0: c.save(); c.translate(0,(1-q)*60); rr(c,150,1430,780,122,32); col(c,(10,10,18),.8*q); c.fill_preserve(); col(c,(255,122,26),q); c.set_line_width(4); c.stroke(); text(c,"Meine 3D-Druck-Modelle:",540,1478,31,"SemiBold",(215,218,228),q); text(c,"cults3d.com/@schichtwerkdsgn",540,1526,41,"ExtraBold",(255,150,60),q); c.restore()
DR=[r1,r2,r3,r4,r5]
def verdict(ms):
    a=abs(ms)
    if a<=17: return "PERFEKT!",(70,255,140)
    if a<=50: return "KNAPP!",(190,255,70)
    if a<=150: return "FAST!",(255,210,50)
    return ("ZU FRÜH","ZU SPÄT")[ms>0],((255,140,60),(255,70,90))[ms>0]
def panel(c,k,t,o):
    ms=round(o*1000); v,kc=verdict(ms); ok=abs(ms)<=17; q=1 if k==0 else spring((t-.05)*1.6); x,y,w,h=80,1282,850,236; c.save(); c.translate(0,(1-q)*320); rr(c,x,y,w,h,46); col(c,(8,8,20),.72); c.fill_preserve(); col(c,kc if ok else (255,255,255),1 if ok else .22); c.set_line_width(9 if ok else 3); c.stroke()
    text(c,f"RUNDE {k+1}/5",x+40,y+50,30,"ExtraBold",(180,184,205),anchor="l")
    for i in range(5): col(c,(255,255,255),1 if i==k else .55 if i<k else .2); L=44 if i==k else 14; X=x+w-40-(4-i)*24-(30 if i<k else 0)-(L if i==k else 14); rr(c,X,y+34,L,14,7); c.fill()
    text(c,v,x+40,y+126,74,"Black",kc,anchor="l"); s=("+" if ms>0 else "−" if ms<0 else "")+str(abs(ms)); text(c,"ms",x+w-40,y+124,38,"ExtraBold",(200,204,225),anchor="r"); font(c,"Black",74); X=x+w-108; cw=47
    for ch in reversed(s): col(c,kc); a=adv(c,ch); c.move_to(X-cw/2-a/2,y+126); c.show_text(ch); X-=cw
    # Lineal laeuft unter fester Nadel
    c.save(); rr(c,x+30,y+150,w-60,64,20); c.clip(); col(c,(255,255,255),.07); c.paint(); cx=x+w/2; sc=.62; z=cx-o*1000*sc
    for d,kk in ((150,(255,210,50)),(50,(190,255,70)),(17,(70,255,140))): col(c,kk,.35 if d>17 else 1); c.rectangle(z-d*sc,y+150,2*d*sc,64); c.fill()
    b=int(o*20)
    for i in range(b-14,b+15): X=cx+(i*50-o*1000)*sc; big=i%4==0; col(c,(255,255,255),.8 if big else .35); c.rectangle(X-1.5,y+(166 if big else 178),3,48 if big else 36); c.fill()
    c.restore(); col(c,(255,255,255)); rr(c,cx-5,y+142,10,80,5); c.fill(); c.restore()
def frame(g):
    T=g/FPS; k=int(np.searchsorted(ST,T+1e-6,side="right")-1); k=min(k,5); t=T-ST[k]; D,hit,a,b,base,bl,acc=R[k]; o=t-hit if hit else None
    ten=cl((o+1.1)/1.1)**3 if o is not None and o<=0 else 0; bo=.16*ten
    im=np.zeros((H,W,4),np.uint8); im[...,:3]=bg(base,bl,T,bo)[...,::-1]; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(im.data).cast("B") if False else im,stride=W*4); c=C.Context(sf); c.set_antialias(C.ANTIALIAS_GOOD if hasattr(C,"ANTIALIAS_GOOD") else C.ANTIALIAS_DEFAULT)
    dots(c,T,acc,"?" if o is None else str(k+1))
    if o is not None:
        c.save(); z=1+.07*ten; sx=sy=0
        if o>0: am=26*math.exp(-o*7); sx,sy=am*math.sin(o*95),am*math.cos(o*83); z=1+.07*math.exp(-o*9)
        e=1 if k==0 else spring(t*1.7); z*=lerp(.55,1,e); c.translate(540+sx,870+sy); c.scale(z,z); c.translate(-540,-870); DR[k](c,t,o); c.restore()
        tt=9 if k==0 else t
        if abs(o)>.0175: pop_text(c,a,540,330,74,tt,(255,255,255),"ExtraBold"); pop_text(c,b,540,428,104,tt-.10,acc,maxw=940)
        if k==0 and t<2.2: q=1-io((t-1.9)/.3); text(c,"Tippe aufs Video zum Pausieren",540,1262,36,"SemiBold",(255,255,255),q*(.75+.25*math.sin(t*8)))
        if abs(o)<=.0175:  # genau getroffen: Bild feiert
            col(c,(70,255,140)); c.set_line_width(34); c.rectangle(17,17,W-34,H-34); c.stroke(); c.save(); c.translate(540,366); c.rotate(-.04); rr(c,-440,-112,880,224,56); col(c,(70,255,140)); c.fill(); text(c,"PERFEKT!",0,58,160,"Black",(6,40,24)); c.restore()
        panel(c,k,t,o)
        if .02<o<.14: col(c,(255,255,255),.55*(1-(o-.02)/.12)); c.paint()
    else: end(c,t)
    text(c,"BITWERK",540-22,150,32,"Black",(255,255,255),.75); font(c,"Black",32); w1=adv(c,"BITWERK"); text(c,"AI",518+w1/2+3,150,32,"Black",(255,150,60),.95,"l")
    left=D-t
    if left<.24: # Kreisblende in naechste Farbe
        q=1-left/.24; nb=R[(k+1)%6]; 
        for i,kk in enumerate((nb[6],nb[5][0],nb[4])): c.arc(540,870,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
    if t<.10 and (k>0): col(c,base,1-t/.10); c.paint()
    sf.flush(); im=im[...,:3].copy(); q=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(120,120,120,0)); q=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),7),.55,cv2.GaussianBlur(q,(0,0),24),.65,0); return cv2.add(im,cv2.resize(q,(W,H)))
if __name__=="__main__":
    if sys.argv[1]=="s":
        L=[cv2.resize(frame(round(float(x)*FPS)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(",")]; n=8; rows=[cv2.hconcat(L[i:i+n]) for i in range(0,len(L),n)]; cv2.imwrite("sheet.png",cv2.vconcat(rows))
    else:
        i,m=int(sys.argv[2]),int(sys.argv[3]); a,b=N*i//m,N*(i+1)//m; p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-crf","18","-preset","fast","-maxrate","22M","-bufsize","30M","-g","60","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"p{i}.tmp.mp4"],stdin=subprocess.PIPE)
        for g in range(a,b): p.stdin.write(cv2.cvtColor(frame(g),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); assert p.wait()==0; import os; os.replace(f"p{i}.tmp.mp4",f"p{i}.mp4")
