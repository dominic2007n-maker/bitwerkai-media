from st import *; import st
def flame(c,x,y,L,w,t): poly(c,((x-w,y),(x+w,y),(x,y+L*(1+.15*math.sin(t*60)))),(255,130,40),.9); poly(c,((x-w*.55,y),(x+w*.55,y),(x,y+L*.6)),(255,235,130))
def w1(c,t,o):
    stars(c,t); y=870; d=520*max(0,-o/3)**1.15 if o<=0 else 0; v=26*math.sin(t*2.2)*cl(-o/2); px=600; ok=o>=0
    for s in (-1,1): box(c,770,y+(-330 if s<0 else 130),70,200,8,(120,126,160),(70,74,104)); [box(c,690+j*78,y+(-350 if s<0 else 150)+i*68,70,60,6,(50,110,230),(20,40,130)) for i in range(3) for j in range(3)]
    box(c,px+60,y-110,400,220,60,(245,247,255),(150,156,184)); box(c,px,y-64,70,128,14,(200,205,225),(110,116,144)); disc(c,800,y,46,(30,50,90)); disc(c,790,y-10,18,(140,210,255),.7); k=(80,255,150) if ok else (255,70,80); [ (glow(c,px+34,y+s*92,50,k,.7),disc(c,px+34,y+s*92,11,k)) for s in (-1,1)]
    c.save(); c.translate(px-d,y+v); poly(c,((-40,-58),(-210,-104),(-210,104),(-40,58)),(230,234,248)); box(c,-44,-50,44,100,10,(255,170,60),(220,100,30)); box(c,-420,-104,214,208,26,(250,251,255),(165,170,196)); box(c,-360,-104,36,208,4,(255,90,80),(200,40,50)); box(c,-470,-60,54,120,14,(90,96,120),(44,48,66)); 
    if o<0: c.save(); c.translate(-470,0); c.rotate(math.pi/2); flame(c,0,0,70+50*cl(-o/3),34,t); c.restore()
    disc(c,-150,-10,24,(40,90,160)); c.restore()
    if o<=0 and d>8: line(c,((px-d+4,y+210),(px-4,y+210)),WH,4,.6); text(c,f"{d/52:.1f} m".replace(".",","),px-max(60,d/2),y+268,46,"Black")
    win(c,o,px,y,(90,255,170),50,200,0)
def w2(c,t,o):
    stars(c,t); cx,cy=540,900; [ (c.new_path(),c.arc(cx,cy,R,0,TAU),col(c,WH,.22),c.set_line_width(3),c.stroke()) for R in (145,245,345)]; line(c,((cx,cy),(cx,cy-390)),(255,220,90),5,.5); glow(c,cx,cy,230,(255,180,40),.8); ball(c,cx,cy,74,(255,240,150),(255,140,20))
    for R,w,r,a,b in ((145,2.1,30,(180,215,255),(50,90,210)),(245,-1.45,42,(255,170,120),(190,60,30)),(345,.95,34,(150,255,190),(20,130,110))):
        an=-TAU/4+(o if o<=0 else o*1.2)*w; x,y=cx+R*math.cos(an),cy+R*math.sin(an); [disc(c,cx+R*math.cos(an-(.06*i)*(1 if w>0 else -1)),cy+R*math.sin(an-(.06*i)*(1 if w>0 else -1)),r*.35*(1-i/9),a,.4*(1-i/9)) for i in range(1,9)]; ball(c,x,y,r,a,b)
        if R==245: c.save(); c.translate(x,y); c.rotate(-.4); oval(c,0,0,72,18); c.restore(); col(c,(255,225,180),.9); c.set_line_width(6); c.stroke()
    if 0<o<.6: line(c,((cx,cy),(cx,cy-430)),(255,240,150),22*(1-o/.6)); 
    win(c,o,cx,cy-245,(255,220,100),50,200,0)
def w3(c,t,o):
    gy=1150; stars(c,t); ball(c,850,600,90,(130,200,255),(20,60,170)); disc(c,830,590,30,(80,200,120),.7); c.new_path(); c.move_to(-80,1330); c.line_to(-80,gy+30); [c.line_to(x,gy+(0 if 330<x<750 else 26*math.sin(x*.012)+14)) for x in range(-80,1161,20)]; c.line_to(1160,1330); c.close_path(); c.set_source(grad(0,gy,0,1330,(0,(205,208,222)),(1,(90,94,116)))); c.fill(); [ (oval(c,x,gy+q,w,w*.22),col(c,(110,114,138),.7),c.fill()) for x,q,w in ((180,60,70),(900,70,90),(520,60,50))]
    h=500*(max(0,-o)/3)**1.3; x=540+50*math.sin(t*1.8)*cl(-o/2); y=gy-h; th=.35+.65*cl(1-h/300)
    if o<0: flame(c,x,y-58,60+70*th,34,t); glow(c,x,y,220,(255,150,60),.5*th)
    q=(1-cl(h/260)); [disc(c,540+(i-5.5)*(40+60*q)+math.sin(t*9+i)*8,gy+4-10*(i%3),(20+12*(i%3))*q*(1 if o<0 else max(0,1-o)),(220,222,234),.5) for i in range(12)]
    c.save(); c.translate(x,y-4*0); b=.10*math.exp(-max(o,0)*7)*math.cos(o*24) if o>0 else 0; c.scale(1+b,1-b)
    for s in (-1,1): line(c,((s*70,-120),(s*150,-6)),(215,220,240),13); line(c,((s*90,-60),(s*150,-6)),(215,220,240),8); box(c,s*150-34,-10,68,12,6,(240,243,255),(160,166,190))
    box(c,-100,-150,200,92,18,(255,205,90),(205,130,30)); poly(c,((-46,-58),(46,-58),(28,-84),(-28,-84)),(90,96,120)); rr(c,-84,-290,168,146,56); c.set_source(grad(-84,0,84,0,(0,WH),(1,(165,170,196)))); c.fill(); disc(c,-20,-222,34,(30,50,90)); disc(c,-30,-232,12,(150,215,255)); line(c,((50,-280),(74,-340)),(215,220,240),6); disc(c,76,-344,12,(255,80,80)); c.restore(); win(c,o,540,gy-30,(255,230,150),50,600,200)
def rocket(c,s=1):
    c.save(); c.scale(s,s); [poly(c,((sd*70,-20),(sd*140,60),(sd*130,90),(sd*60,60)),(240,60,70)) for sd in (-1,1)]; c.new_path(); c.move_to(0,-420); c.curve_to(100,-320,92,-60,66,60); c.line_to(-66,60); c.curve_to(-92,-60,-100,-320,0,-420); c.set_source(grad(-90,0,90,0,(0,(200,205,225)),(.4,WH),(1,(150,156,184)))); c.fill(); c.save(); c.new_path(); c.move_to(0,-420); c.curve_to(100,-320,92,-60,66,60); c.line_to(-66,60); c.curve_to(-92,-60,-100,-320,0,-420); c.clip(); c.rectangle(-110,-430,220,120); col(c,(240,60,70)); c.fill(); c.restore(); disc(c,0,-220,44,(255,190,60)); disc(c,0,-220,34,(30,60,120)); disc(c,-10,-232,12,(150,215,255)); box(c,-46,58,92,28,8,(90,96,120),(44,48,66)); c.restore()
def w4(c,t,o):
    fl=1210; stars(c,t,50); floor(c,fl); y=fl-90; L=0; sh=0
    if o<0: sh=3*cl((o+1)/1)*math.sin(t*90)
    else: y-=1500*o*o+60*o; L=260
    [ (line(c,((760,fl),(760,620)),(255,120,60),14),line(c,((830,fl),(830,620)),(255,120,60),14)) ]; [line(c,((760,1190-i*80),(830,1120-i*80)),(255,120,60),6) for i in range(7)]; 
    if o<.1: line(c,((760,800),(640+(60*cl(o/.1) if o>0 else 0),800)),(200,206,226),12)
    r=random.Random(3); a=cl((o+1.0)/1); [disc(c,540+r.uniform(-1,1)*(130+420*max(o,0)),fl-10-r.uniform(0,40+80*max(0,o)),r.uniform(20,50)*(a*.7+max(0,o)*2),(235,238,250),.5*a) for _ in range(26)]
    if L or a>0: flame(c,540+sh,y+84,L or 60*a,44,t)
    c.save(); c.translate(540+sh,y); rocket(c,1.0); c.restore(); n=max(0,math.ceil(-o-1e-6)); q=(-o)%1 if o<0 else 0; s=1+.35*max(0,(q-.75)/.25); c.save(); c.translate(230,850); c.scale(s,s); text(c,str(n) if o<0 else "0",0,90,270,"Black",(255,215,80) if o<0 else (90,255,160),shadow=.4); c.restore(); win(c,o,540,fl-60,(255,170,70),40,900,300)
def w5(c,t,o):
    stars(c,t); ex,ey,er=540,1500,520; glow(c,ex,ey,er+130,(70,160,255),.7); ball(c,ex,ey,er,(90,190,255),(10,50,150)); c.save(); c.new_path(); c.arc(ex,ey,er,0,TAU); c.clip(); [ (oval(c,x,y,a,b),col(c,(70,200,110),.95),c.fill()) for x,y,a,b in ((330,1130,150,70),(480,1190,130,60),(760,1110,170,60),(860,1230,140,80))]; [ (oval(c,x+20*math.sin(t*.5),y,a,14),col(c,WH,.6),c.fill()) for x,y,a in ((420,1060,120),(680,1160,150),(250,1230,120))]; c.restore()
    hx,hy=590,985; u=1+o/3; u=cl(u)**1.7; x,y=lerp(1010,hx,u),lerp(500,hy,u); an=math.atan2(hy-500,hx-1010); s=lerp(.55,1,u)
    if o<=0:
        for i in range(26): d=i*17*s; disc(c,x-math.cos(an)*d+math.sin(t*30+i)*5,y-math.sin(an)*d,(74-i*2.7)*s,((255,235,140),(255,150,50),(240,60,40))[min(2,i//8)],.5)
        c.save(); c.translate(x,y); c.rotate(t*2); r=random.Random(5); c.new_path(); [c.line_to(74*s*r.uniform(.82,1.08)*math.cos(i*TAU/12),74*s*r.uniform(.82,1.08)*math.sin(i*TAU/12)) for i in range(12)]; c.close_path(); c.set_source(grad(-70,-70,70,70,(0,(170,130,110)),(1,(70,45,45)))); c.fill(); [disc(c,p*s,q*s,w*s,(60,38,40),.8) for p,q,w in ((-24,-14,17),(26,20,13),(10,-34,9))]; c.restore()
    else: glow(c,hx,hy,520*expo(o*2),(255,190,90),max(0,.9-o)); ring(c,hx,hy,o/.6,520,(255,240,190),40); ring(c,hx,hy,(o-.08)/.8,800,(255,120,50),24); parts(c,hx,hy,o,80,1100,[(255,200,80),(255,100,40),WH],3,500,.95,False,350)
make([("STOPP, wenn das","Raumschiff ANDOCKT",5,(120,215,255),w1),("STOPP, wenn alle Planeten","in EINER REIHE stehen",0,(255,215,90),w2),("STOPP bei der","MONDLANDUNG",1,(190,230,255),w3),("STOPP genau beim","RAKETENSTART",2,(255,190,90),w4),("STOPP, bevor der","Asteroid EINSCHLÄGT",4,(255,150,110),w5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("weltall",2)
