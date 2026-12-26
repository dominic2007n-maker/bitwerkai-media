import core as K; from core import *
K.R[:]=[(4.0,3.0,"STOPP das Auto,","bevor es kracht!",(8,14,40),((40,110,255),(255,60,80),(120,60,255)),(255,90,90)),
 (4.0,3.0,"STOPP bei","genau 50,00 €",(4,30,24),((0,200,120),(255,190,40),(0,140,200)),(120,255,140)),
 (4.0,3.0,"STOPP, bevor","die Mikrowelle piept",(34,14,6),((255,120,30),(255,60,90),(255,200,60)),(255,180,60)),
 (4.0,3.0,"STOPP, wenn der","Download fertig ist",(18,8,46),((120,50,255),(0,170,255),(255,60,180)),(120,190,255)),
 (4.0,3.0,"STOPP, wenn das","Glas randvoll ist",(4,22,44),((0,170,255),(0,230,200),(90,80,255)),(80,230,255)),K.R[5]]
K.ST=ST=np.cumsum([0]+[r[0] for r in K.R]); K.TOTAL=TOTAL=float(ST[-1]); K.N=N=round(TOTAL*FPS)
def car(c,t,squash=0,brake=0,spin=0):
    """Seitenansicht, Heck zeigt nach rechts, Raeder bei y=0"""
    c.save(); c.scale(1-squash,1)
    c.new_path(); c.move_to(-330,-40); c.curve_to(-345,-120,-300,-150,-215,-160); c.curve_to(-150,-262,-90,-280,30,-280); c.curve_to(150,-280,205,-240,240,-165); c.curve_to(320,-160,335,-130,330,-40); c.close_path(); c.set_source(grad(0,-280,0,-40,(0,(255,150,60)),(.55,(245,90,30)),(1,(170,40,20)))); c.fill()
    for p in (((-185,-165),(-125,-245),(-20,-256),(-20,-165)),((5,-165),(5,-256),(120,-256),(195,-165))):
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_line_join(1); c.set_source(grad(0,-256,0,-165,(0,(190,230,255)),(1,(70,110,170)))); c.fill()
    rr(c,300,-140,30,44,10); col(c,(255,60,60) if brake else (190,30,40)); c.fill(); rr(c,-335,-128,34,34,12); col(c,(255,250,210)); c.fill(); rr(c,-330,-60,660,26,12); col(c,(40,20,30)); c.fill(); c.restore()
    for x in (-205,205):
        c.save(); c.translate(x*(1-squash),-38); c.rotate(spin); c.new_path(); c.arc(0,0,66,0,TAU); col(c,(18,18,28)); c.fill(); c.arc(0,0,36,0,TAU); col(c,(210,214,230)); c.fill(); col(c,(110,114,135)); c.set_line_width(8)
        for i in range(5): a=i*TAU/5; c.move_to(0,0); c.line_to(32*math.cos(a),32*math.sin(a)); c.stroke()
        c.restore()
def a1(c,t,o):
    fl=1190; wall=950; col(c,(255,255,255),.8); c.rectangle(0,fl,W,4); c.fill(); c.set_source(grad(0,fl,0,fl+400,(0,(255,255,255,.16)),(1,(255,255,255,0)))); c.rectangle(0,fl,W,400); c.fill()
    dist=560*(1-cl(t/3))**1.0 if o<=0 else 0; dist=560*(-min(o,0)/3)**1.15; x=wall-334-dist; cr=back(o/.12) if o>0 else 0
    for i in range(9):
        for j in range(2): xx=wall+j*92+(46 if i%2 else 0)-(0); y=fl-62*(i+1); c.save(); d=o if o>0 else 0; fly=(i in(1,2,3,4) and j==0); c.translate(xx+44+(d*(260+i*60) if fly else 0),y+28-(d*420*(i%3+1)*.5-900*d*d if fly else 0)); c.rotate(d*6*(1 if i%2 else -1) if fly else 0); rr(c,-43,-28,86,56,8); c.set_source(grad(0,-28,0,28,(0,(205,95,80)),(1,(140,50,50)))); c.fill(); c.restore()
    if o<=0: # Parksensor
        n=dist; k=(70,255,140) if n>330 else (255,200,50) if n>150 else (255,60,80); per=max(.07,n/1100); on=(t%per)<per*.55 or n<60
        for i in range(4):
            a=1 if on else .35; c.new_path(); c.arc(x+300,fl-120,90+i*52,-.55,.55); col(c,k,a*(1-i*.18)); c.set_line_width(14); c.set_line_cap(1); c.stroke()
        text(c,f"{max(0,n/280):.2f} m".replace(".",","),520,700,96,"Black",k)
    c.save(); c.translate(x+(16*cr if o>0 else 0),fl); c.rotate(-.03*math.exp(-max(o,0)*4)*math.sin(o*30) if o>0 else 0); soft(c,0,4,340,20,.5); car(c,t,squash=.07*cr if o>0 else 0,brake=o>0,spin=(560-dist)/66); c.restore()
    if o>0:
        parts(c,wall,fl-130,o,70,1100,[(255,170,60),(255,255,255),(210,95,80)],3,1900,.95,up=350); ring(c,wall,fl-130,o/.6,560,(255,255,255),26); q=back(o/.16); c.save(); c.translate(500,700); c.rotate(-.08); c.scale(q,q); text(c,"KRACH!",0,40,170,"Black",(255,225,70),shadow=.5); c.restore()
def a2(c,t,o):
    pr=50+o*6 if o<=0 else 50+.01+o*3.1; pr=round(pr+1e-9,2); li=pr/1.789; ok=o<=.0; k=(120,255,140) if o<=.02 else (255,80,80); glow(c,540,820,560,k,.22)
    rr(c,170,520,740,560,60); c.set_source(grad(0,520,0,1080,(0,(245,248,255)),(1,(170,180,205)))); c.fill(); rr(c,206,556,668,300,36); col(c,(6,16,14)); c.fill()
    text(c,"PREIS",246,606,34,"ExtraBold",(150,170,165),anchor="l"); s=f"{pr:.2f}".replace(".",","); font(c,"Black",166); x=738; 
    for ch in reversed(s): w=50 if ch=="," else 104; a=adv(c,ch); col(c,k); c.move_to(x-w/2-a/2,790); c.show_text(ch); x-=w
    text(c,"€",846,790,104,"Black",k,anchor="r"); rr(c,206,880,668,160,30); col(c,(6,16,14)); c.fill(); text(c,"LITER",246,975,34,"ExtraBold",(150,170,165),anchor="l"); text(c,f"{li:.2f}".replace(".",","),834,995,104,"Black",(235,245,255),anchor="r")
    # Zapfsaeule-Leiste + laufender Sprit
    rr(c,170,1110,740,96,40); col(c,(255,255,255),.14); c.fill(); c.save(); rr(c,170,1110,740,96,40); c.clip()
    for i in range(16 if o<=0 else 0): xx=((i*74+t*620)%1180)+60; col(c,(255,200,60),.9 if o<=0 or i%2 else .5); rr(c,xx,1146,46,24,12); c.fill()
    c.restore()
    if o>0: ring(c,540,700,o/.7,720,k,20); q=back(o/.2); c.save(); c.translate(540,1160); c.scale(q,q); text(c,f"+{max(1,round((pr-50)*100))} Cent. Ärgerlich.",0,20,58,"Black",(255,255,255),shadow=.5); c.restore()
def a3(c,t,o):
    glow(c,470,850,520,(255,170,60),.35 if o<=0 else .1); sh=6*math.sin(t*70)*(o>0)*(math.sin(o*20)>0); c.save(); c.translate(sh,0); rr(c,120,560,840,600,56); c.set_source(grad(0,560,0,1160,(0,(92,96,120)),(1,(38,40,58)))); c.fill(); rr(c,160,604,560,512,40); col(c,(16,10,14)); c.fill(); c.save(); rr(c,176,620,528,480,30); c.clip(); c.set_source(grad(0,620,0,1100,(0,(255,190,80) if o<=0 else (70,50,40)),(1,(200,90,20) if o<=0 else (40,28,24)))); c.paint()
    c.save(); c.translate(440,1010); c.scale(1,.26); c.arc(0,0,210,0,TAU); col(c,(255,255,255),.55); c.fill(); c.restore(); a=t*2.4 if o<=0 else 7.2; r=random.Random(3)
    for i in range(3): x=440+110*math.cos(a+i*TAU/3); y=1000+26*math.sin(a+i*TAU/3); c.new_path(); c.arc(x,y-46,50,0,TAU); c.set_source(grad(0,y-96,0,y,(0,(150,70,40)),(1,(90,36,22)))); c.fill(); col(c,(255,220,160),.5); c.arc(x-14,y-62,12,0,TAU); c.fill()
    for i in range(6): u=(t*.6+i/6)%1; col(c,(255,255,255),.25*(1-u)); c.arc(330+i*46+16*math.sin(t*3+i),900-u*230,16+u*20,0,TAU); c.fill()
    for i in range(20):
        for j in range(17): col(c,(0,0,0),.20); c.arc(190+i*27,634+j*28,5,0,TAU); c.fill()
    c.restore(); rr(c,744,620,184,110,18); col(c,(6,14,12)); c.fill(); left=max(0,math.ceil(-o-1e-6)); bl=o>0 and int(o*8)%2; text(c,f"0:{left:02d}",836,700,68,"Black",(255,90,80) if o>0 else (110,255,170),0.25 if bl else 1)
    for i in range(9): c.new_path(); c.arc(776+(i%3)*60,790+(i//3)*62,20,0,TAU); col(c,(255,255,255),.22); c.fill()
    rr(c,760,990,152,100,24); col(c,(255,150,60)); c.fill(); text(c,"START",836,1052,34,"Black",(40,16,8)); rr(c,692,680,16,360,8); col(c,(200,205,225)); c.fill(); c.restore()
    if o>0:
        for i in range(3):
            q=(o-.0-i*.28)/.5
            if 0<q<1: ring(c,836,675,q,420,(255,220,90),18)
        d=o%.28; text(c,"PIEP!",440,840+(int(o/.28)%2)*40,140,"Black",(255,225,80),cl(1.4-d*4),shadow=.5)
def a4(c,t,o):
    p=99*expo(t/1.15*.9)/expo(.9) if t<1.15 else 99; done=o>=-1e-6; p=100 if done else min(p,99); k=(90,255,160) if done else (120,190,255); glow(c,540,830,520,k,.25)
    rr(c,130,560,820,520,56); col(c,(10,8,28),.78); c.fill_preserve(); col(c,(255,255,255),.25); c.set_line_width(4); c.stroke()
    for i,q in enumerate(((255,95,90),(255,200,60),(80,220,120))): c.new_path(); c.arc(186+i*44,616,14,0,TAU); col(c,q); c.fill()
    text(c,"urlaubsfotos_final_final.zip",540,700,42,"Bold",(200,206,230)); text(c,f"{int(p)}%",540,880,170,"Black",(255,255,255) if not done else k); rr(c,190,930,700,54,27); col(c,(255,255,255),.14); c.fill(); c.save(); rr(c,190,930,700,54,27); c.clip(); c.set_source(grad(190,0,890,0,(0,(110,70,255)),(1,k))); c.rectangle(190,930,700*p/100,54); c.fill()
    for i in range(12): xx=190+((i*80+t*160)%960)-80; c.move_to(xx,984); c.line_to(xx+40,930); c.line_to(xx+64,930); c.line_to(xx+24,984); c.close_path(); col(c,(255,255,255),.16); c.fill()
    c.restore()
    if done: q=back((o+.02)/.2); c.save(); c.translate(540,1130); c.scale(q,q); c.new_path(); c.arc(0,0,74,0,TAU); col(c,k); c.fill(); col(c,(8,40,24)); c.set_line_width(18); c.set_line_cap(1); c.set_line_join(1); c.move_to(-32,4); c.line_to(-8,28); c.line_to(34,-24); c.stroke(); c.restore()
    else:
        s="Noch 1 Sekunde" if t>1.1 else "Wird geladen"; n=int(t*3)%4; text(c,s+"."*n,540,1044,38,"SemiBold",(180,188,220))
    if o>0: ring(c,540,830,o/.7,720,k,22); parts(c,540,700,o,70,1000,[k,(255,255,255),(150,90,255)],5,1300,.95,up=300)
def a5(c,t,o):
    x0,x1,top,bot=350,730,600,1180; u=cl(t/3)**1.25; lv=lerp(bot-20,top+4,u); k=(80,220,255); glow(c,540,900,480,k,.22); 
    sx=540+8*math.sin(t*9); on=o<.55; ye=lv if o<=0 else top; 
    rr(c,430,492,220,40,20); c.set_source(grad(0,492,0,532,(0,(225,230,245)),(1,(130,136,160)))); c.fill(); rr(c,500,500,80,62,16); c.fill()
    if on: c.set_source(grad(500,0,580,0,(0,(70,170,220,.95)),(.5,(150,215,240,.95)),(1,(50,140,210,.95)))); c.move_to(518,560); c.curve_to(520,700,sx-16,ye-80,sx-20,ye+10); c.line_to(sx+20,ye+10); c.curve_to(sx+16,ye-80,560,700,562,560); c.close_path(); c.fill()
    def shape(i=0): c.new_path(); c.move_to(x0+i,top); c.line_to(x0+34+i,bot-24); c.curve_to(x0+38+i,bot-i,x0+50,bot-i,x0+70,bot-i); c.line_to(x1-70,bot-i); c.curve_to(x1-50,bot-i,x1-38-i,bot-i,x1-34-i,bot-24); c.line_to(x1-i,top)
    c.save(); shape(12); c.close_path(); c.clip()
    for q,al in ((1.7,.5),(0,1)):
        am=12*(1-cl((u-.9)/.1)) if o<=0 else 7; c.move_to(300,bot+20)
        for x in range(300,781,10): c.line_to(x,lv+am*math.sin(x*.03+t*10+q*2)+(0 if o<=0 else -4))
        c.line_to(780,bot+20); c.close_path(); c.set_source(grad(0,top,0,bot,(0,(50,165,225,al)),(1,(14,80,190,al)))); c.fill()
    r=random.Random(5)
    for i in range(34):
        q=(r.random()+t*r.uniform(.4,1.1))%1; y=bot-q*(bot-lv); col(c,(255,255,255),.5); c.new_path(); c.arc(380+r.random()*320,y,r.uniform(3,9),0,TAU); c.fill()
    c.restore(); shape(); col(c,(240,250,255),.9); c.set_line_width(12); c.set_line_cap(1); c.set_line_join(1); c.stroke(); rr(c,x0+44,top+60,18,360,9); col(c,(255,255,255),.35); c.fill(); col(c,(255,255,255),.6); c.set_line_width(4); c.set_dash([16,14]); c.move_to(230,top); c.line_to(850,top); c.stroke(); c.set_dash([])
    if o>0:
        h=min(1,o/.35)
        for s in (-1,1): X=540+s*196; c.set_source(grad(0,top,0,bot,(0,(80,180,225,.9)),(1,(40,130,215,.7)))); c.move_to(X-s*30,top-10); c.curve_to(X+s*26,top-14,X+s*18,top+60,X-s*2,top+(bot-top)*h); c.line_to(X-s*26,top+(bot-top)*h); c.curve_to(X-s*6,top+80,X-s*4,top+20,X-s*40,top+6); c.close_path(); c.fill()
        c.save(); c.translate(540,bot+14); c.scale(1,.10); c.arc(0,0,190+300*expo(o),0,TAU); c.restore(); col(c,(90,200,255),.75); c.fill(); parts(c,540,top,o,60,760,[(150,235,255),(255,255,255)],9,2200,.95,False,260); ring(c,540,top,o/.6,460,k,16)
K.DR[:]=[a1,a2,a3,a4,a5]; frame=K.frame
def sound():
    import slib as S; from slib import put,ding,boom,click,whoosh,buzz,glass,swp,tm,flt,ns,rise,pop
    S.start(TOTAL); hits=[ST[i]+3 for i in range(5)]; S.beat(TOTAL,.5,[(31,(55,58,62,65)),(27,(51,55,58,62)),(34,(53,58,62,65)),(29,(53,57,60,65))],lambda t:any(h-.52<t<h-.01 for h in hits)); f="f"
    for i in range(1,6): put(f,whoosh(.34),ST[i]-.28,.55); put(f,boom(.7),ST[i],.3)
    for h in hits: put(f,rise(1.0),h-1,.17)
    t=0
    while t<3: d=560*((3-t)/3)**1.15; put(f,np.sin(2*np.pi*1650*tm(.05))*np.minimum(1,(.05-tm(.05))/.01),t,.20); t+=max(.07,d/1100)
    a=0; put(f,flt(np.sign(np.sin(2*np.pi*np.cumsum(np.full(144000,58.))/48000)),300)*.8,0,.10); put(f,boom(),3,1.0); put(f,glass(),3.02,.5); put(f,flt(ns(.5),300,3000)*np.exp(-tm(.5)*9),3,.6); put(f,click(600),3.35,.7)
    a=ST[1]; [put(f,click(3000),a+k*.06,.18) for k in range(50)]; put(f,flt(ns(3.0),300,1400),a,.05); put(f,ding(1568,.9,5),a+3,.35); put(f,boom(.8),a+3,.5); put(f,buzz(),a+3.12,.2); put(f,buzz(),a+3.4,.15)
    a=ST[2]; put(f,np.sin(2*np.pi*100*tm(3))*.6+flt(ns(3),200,700)*.5,a,.10)
    for k in range(3): put(f,np.sin(2*np.pi*2050*tm(.2))*np.minimum(1,(.2-tm(.2))/.02),a+3+k*.28,.30)
    put(f,boom(.6),a+3,.5)
    a=ST[3]; put(f,np.sin(2*np.pi*np.cumsum(np.linspace(200,900,int(1.1*48000)))/48000),a,.07); put(f,buzz(),a+1.15,.18); [put(f,pop(500),a+1.4+k*.33,.22) for k in range(5)]; [put(f,ding(q,.9,5),a+3+j*.08,.24) for j,q in enumerate((784,1047,1568))]; put(f,boom(.8),a+3,.5)
    a=ST[4]; L=3; x=tm(L); put(f,flt(ns(L),500,3500)*.5+np.sin(2*np.pi*np.cumsum(190+520*(x/L)**1.5)/48000)*.35*(1+.4*np.sin(2*np.pi*13*x)),a,.14); put(f,flt(ns(.9),400,6000)*np.exp(-tm(.9)*4),a+3,.5); put(f,boom(.7),a+3,.5); [put(f,pop(300+k*40),a+3.1+k*.09,.2) for k in range(8)]
    a=ST[5]; [put(f,pop(330*2**(k*3/12)),a+.5+k*.25,.42) for k in range(4)]; put(f,ding(1047,.9,5),a+1.72,.26); put(f,ding(1568,.9,5),a+1.8,.2); S.save("stopp2.wav",hits)
