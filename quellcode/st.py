import core as K; from core import *; from lib2 import CH
SP=(1.,1.08,1.2,1.35,1.55); LAB=("LEICHT","MITTEL","SCHWER","SEHR SCHWER","TURBO"); LC=((90,235,150),(120,210,255),(255,205,70),(255,140,60),(255,80,120))
TE=("Nur bei PERFEKT siehst du den Geheimbuchstaben!","Runde 5 ist richtig fies!","Ab jetzt wird's schneller!","Nur noch eine danach …","Letzte Runde: TURBO!")
def pal(i): return [((14,10,46),((112,40,255),(0,190,255),(255,70,150))),((6,26,40),((0,180,230),(0,110,255),(90,255,190))),((44,14,6),((255,120,20),(255,50,70),(255,200,40))),((8,32,20),((0,210,120),(0,140,220),(190,255,80))),((38,6,34),((255,40,150),(120,50,255),(255,120,60))),((8,12,50),((70,90,255),(0,180,255),(180,60,255)))][i]
def make(S,sp=SP):
    """S: 5x (zeile1,zeile2,palette,akzent,zeichenfunktion)"""
    e=K.R[5]; sp=[3/(round(180/s)/60) for s in sp]; K.R[:]=[(3/s+1.,3/s,a,b,*pal(p),k) for (a,b,p,k,f),s in zip(S,sp)]+[e]; K.ST=np.cumsum([0]+[r[0] for r in K.R]); K.TOTAL=float(K.ST[-1]); K.N=round(K.TOTAL*FPS)
    K.DR[:]=[(lambda c,t,o,f=f,s=s: f(c,t*s,o*s if o<0 else o)) for (_,_,_,_,f),s in zip(S,sp)]
    if K.panel.__name__!="pan2":
        old=K.panel
        def pan2(c,k,t,o):
            old(c,k,t,o); q=1 if k==0 else spring((t-.05)*1.6); c.save(); c.translate(0,(1-q)*320); font(c,"ExtraBold",30); w=adv(c,K.LG.T(f"RUNDE {k+1}/5")); text(c,LAB[k],120+w+22,1332,30,"Black",LC[k],anchor="l"); text(c,TE[k],505,1566,34,"ExtraBold",(255,225,80) if k==0 else (255,255,255),.95,maxw=820); c.restore()
        K.panel=pan2
def sound(name,ch,sty=0,bpm=.5):
    import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise,tm
    S.start(K.TOTAL); H_=[K.ST[i]+K.R[i][1] for i in range(5)]; S.beat(K.TOTAL,bpm,CH[ch],lambda t:any(h-.5<t<h-.01 for h in H_),sty); f="f"
    for i in range(1,6): put(f,whoosh(.34),K.ST[i]-.28,.55); put(f,boom(.7),K.ST[i],.3)
    for i,h in enumerate(H_):
        L=K.R[i][1]; x=tm(L)/L; put(f,np.sin(2*np.pi*np.cumsum((140+45*i)*2**(2*x**1.6))/48000)*x**2*(1+.3*np.sin(2*np.pi*(4+14*x)*tm(L))),h-L,.09); put(f,rise(1),h-1,.18); n=int(L/.25); [put(f,click(1500+400*(j%2)),h-(j+1)*.25,.4) for j in range(n)]; [put(f,ding(q*2**([0,2,4,5,7][i]/12),1.3,3.6),h+j*.05,.2) for j,q in enumerate((523,659,784,1047))]; put(f,boom(.9),h,.65); put(f,S.flt(S.ns(.5),900,6000)*np.exp(-tm(.5)*9),h,.12)
    a=K.ST[5]; [put(f,pop(330*2**(k*3/12)),a+.5+k*.25,.42) for k in range(4)]; put(f,ding(1047,.9,5),a+1.72,.26); put(f,ding(1568,.9,5),a+1.8,.2); S.save(name+".wav",H_)
WH=(255,255,255)
def oval(c,x,y,rx,ry): c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,TAU); c.restore()
def disc(c,x,y,r,k,a=1): c.new_path(); c.arc(x,y,r,0,TAU); col(c,k,a); c.fill()
def ball(c,x,y,r,a,b):
    g=C.RadialGradient(x-r*.35,y-r*.4,r*.1,x,y,r*1.05); g.add_color_stop_rgb(0,*[v/255 for v in a]); g.add_color_stop_rgb(1,*[v/255 for v in b]); c.new_path(); c.arc(x,y,r,0,TAU); c.set_source(g); c.fill()
def box(c,x,y,w,h,r,a,b,vert=True): rr(c,x,y,w,h,r); c.set_source(grad(0,y,0,y+h,(0,a),(1,b)) if vert else grad(x,0,x+w,0,(0,a),(.4,b),(1,a))); c.fill()
def poly(c,P,k,a=1): c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); col(c,k,a); c.fill()
def line(c,P,k,w,a=1): c.new_path(); [c.line_to(*p) for p in P]; col(c,k,a); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.stroke()
def floor(c,y,k=WH): col(c,k,.8); c.rectangle(0,y,W,4); c.fill(); c.set_source(grad(0,y,0,y+300,(0,(*k,.15)),(1,(*k,0)))); c.rectangle(0,y,W,300); c.fill()
def stars(c,t,n=70,sp=0):
    r=random.Random(9)
    for i in range(n): x,y=r.uniform(0,W),(r.uniform(440,1280)+sp*t*r.uniform(.4,1)-440)%840+440; disc(c,x,y,r.uniform(1.4,4),WH,.3+.4*abs(math.sin(t*2+i)))
def win(c,o,x,y,k,n=60,g=1300,up=250):
    if o>0: ring(c,x,y,o/.7,640,k,22); parts(c,x,y,o,n,950,[k,WH,(255,215,80)],7,g,.95,up=up)
def steam(c,x,y,t,n=5,a=.22,w=60):
    for i in range(n): u=(t*.5+i/n)%1; disc(c,x+(i-(n-1)/2)*w*.6+18*math.sin(t*3+i),y-u*190,14+u*26,WH,a*(1-u)*min(1,u*5))
