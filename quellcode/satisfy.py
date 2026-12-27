from st import *; import st
def cell(c,x,y,s,k): b=tuple(int(v*.6) for v in k); box(c,x+2,y+2,s-4,s-4,14,k,b); rr(c,x+12,y+10,s-24,14,7); col(c,WH,.35); c.fill()
def z1(c,t,o):
    s=92; x0=540-4*s; y0=1210-7*s; box(c,x0-14,y0-14,8*s+28,7*s+28,24,(14,12,34),(8,8,22)); [ (c.rectangle(x0+i*s+1,y0+j*s+1,s-2,s-2),col(c,WH,.035),c.fill()) for i in range(8) for j in range(7)]; PK=[(255,90,120),(90,170,255),(255,200,70),(100,240,150),(190,120,255)]; r=random.Random(8); g=[[r.randrange(5) for _ in range(8)] for _ in range(4)]
    fl_=cl(o/.35) if o>0 else 0
    for j in range(4):
        for i in range(8):
            if i in(5,): continue
            if j==0 and i in(0,1): continue
            Y=y0+(3+j)*s; c.push_group(); cell(c,x0+i*s,Y,s,PK[(i//2+j)%5] if True else 0); 
            if fl_ and (j>0 or 0): rr(c,x0+i*s+2,Y+2,s-4,s-4,14); col(c,WH,.9*math.sin(fl_*math.pi)); c.fill()
            c.pop_group_to_source(); c.paint_with_alpha(1 if j==0 else 1-cl((o-.3)/.25))
    dy=(3*s+260)*cl(-o/3)**1.0 if o<=0 else 0; al=1-cl((o-.3)/.25) if o>0 else 1
    c.save(); c.rectangle(x0-14,y0-90,8*s+28,2000); c.clip(); [cell(c,x0+5*s,y0+(3+j)*s-dy,s,(80,230,255)) for j in range(4) if al>0 or j==0]; c.restore()
    if o<0: rr(c,x0+5*s+4,y0+3*s+4,s-8,4*s-8,14); col(c,(80,230,255),.5+.3*math.sin(t*9)); c.set_line_width(5); c.set_dash([18,14]); c.stroke(); c.set_dash([])
    win(c,o,x0+5.5*s,y0+5*s,(120,235,255),70)
def z2(c,t,o):
    cx,cy=540,870; KS=((255,90,140),(255,170,60),(255,225,90),(100,240,160),(90,190,255)); q=o if o<=0 else 0; glow(c,cx,cy,420,(190,120,255),.3)
    if o>0: c.set_source(grad(0,cy-420,0,cy,(0,(255,255,220,0)),(1,(255,255,220,.85*math.exp(-o*1.5))))); poly_=((cx-26,cy),(cx+26,cy),(cx+60,cy-420),(cx-60,cy-420)); c.new_path(); [c.line_to(*p) for p in poly_]; c.close_path(); c.fill()
    for i,(w,k) in enumerate(zip((1.7,-1.25,.95,-1.5,.72),KS)):
        R=110+i*52; g=.26-.028*i; a=-TAU/4+q*w; c.set_line_cap(1); c.new_path(); c.arc(cx,cy,R,a+g+30/R*.5,a+TAU-g-30/R*.5); col(c,k); c.set_line_width(30); c.stroke(); c.new_path(); c.arc(cx,cy,R-5,a+g+.2,a+TAU-g-.2); col(c,WH,.3); c.set_line_width(6); c.stroke()
    y=cy-(0 if o<=0 else min(1200,2600*o*o+200*o)); ball(c,cx,y,44*(1+.05*math.sin(t*8)),WH,(170,180,220)); poly(c,((cx-22,cy-400),(cx+22,cy-400),(cx,cy-366)),(255,225,90)) ; win(c,o,cx,cy,(255,225,120),50,300,0)
def z3(c,t,o):
    fl=1150; floor(c,fl); n=11; H_=300; gap=70; x0=110; KS=[(255,90,120),(255,160,60),(255,220,80),(110,240,140),(80,210,255),(130,140,255),(220,120,255)]
    def ang(i): st_=-.40-(n-1-i)*.2; u=cl((o-st_)/.40); lim=TAU/4 if i==n-1 else 1.27; return min(lim*u*u,lim)
    for i in range(n):
        a=ang(i); X=x0+i*gap; k=KS[i%7]; soft(c,X+100*math.sin(a),fl+6,60+90*math.sin(a),12,.4); c.save(); c.translate(X+13,fl); c.rotate(a); box(c,-26,-H_,26,H_,7,tuple(min(255,v+40) for v in k),tuple(int(v*.6) for v in k)); c.restore()
    c.save(); c.translate(x0+(n-1)*gap+13+H_*.55,fl-22); c.restore(); 
    if o>0: sm=[disc(c,x0+(n-1)*gap+13+200+(i-5)*30*(1+o*2),fl-10-30*o*(i%3),(20+10*(i%3))*(1-cl(o/.8)),WH,.4) for i in range(11)]
    win(c,o,940,fl-20,(255,220,100),50,1200,300)
def z4(c,t,o):
    box(c,120,490,840,34,14,(225,230,245),(130,136,165)); n=9
    for i in range(n):
        L=250+i*44; a=.62*math.sin(o*(2.05+.24*i)); X=180+i*90; k=tuple(int(lerp(p,q,i/(n-1))) for p,q in zip((255,90,170),(80,220,255))); x,y=X+L*math.sin(a),510+L*math.cos(a); line(c,((X,512),(x,y)),WH,3,.5)
        for j in range(1,6): a2=.62*math.sin((o-.03*j)*(2.05+.24*i)); disc(c,X+L*math.sin(a2),510+L*math.cos(a2),28*(1-j/7),k,.25*(1-j/6))
        ball(c,x,y,33,tuple(min(255,v+60) for v in k),k)
    if abs(o)<.0175 or 0<o<.35: line(c,((180,760),(900,1112)),(255,230,110),7,.8*(1-cl(o/.35)))
    win(c,o,540,900,(255,150,220),50)
def z5(c,t,o):
    r=random.Random(4); d=(cl(-o/3)**1.05) if o<=0 else 0; b=1+.10*math.exp(-max(o,0)*5)*math.sin(o*26) if o>0 else 1; glow(c,540,860,460,(255,60,110),.15+.45*math.exp(-abs(o)*4)); n=230
    for i in range(n):
        if i<150: a=i/150*TAU; s=1
        else: a=r.uniform(0,TAU); s=r.uniform(.15,.86)
        hx=16*math.sin(a)**3*19*s; hy=-(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))*19*s-10; an=r.uniform(0,TAU); R=r.uniform(240,700); sw=d*r.uniform(-2.5,2.5); x,y=hx*math.cos(sw)-hy*math.sin(sw)+math.cos(an)*R*d,hx*math.sin(sw)+hy*math.cos(sw)+math.sin(an)*R*d*.62; q=i%5; k=((255,60,110),(255,110,150),(255,40,80),(255,160,180),(230,30,90))[q]; disc(c,540+x*b,870+y*b,r.uniform(9,17) if i<150 else r.uniform(12,26),k,.95)
    win(c,o,540,870,(255,110,150),70,500,150)
make([("STOPP, wenn die","Lücke GESCHLOSSEN ist",0,(120,230,255),z1),("STOPP, wenn der","Weg FREI ist",5,(255,225,110),z2),("STOPP, wenn der","letzte Stein LIEGT",2,(255,190,90),z3),("STOPP, wenn ALLE","gerade hängen",4,(255,165,225),z4),("STOPP, wenn das","Herz FERTIG ist",1,(255,140,170),z5)]); TOTAL,N,frame=K.TOTAL,K.N,K.frame
def sound(): st.sound("satisfy",1,2)
