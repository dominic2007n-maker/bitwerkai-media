import sys; sys.path.insert(0,'/home/claude/stopp'); sys.path.insert(0,'/home/claude/spiel')
from core import *; import core as K; from lib2 import endcard,CH
T_=K.LG.T; BK=(30,20,38); GR=(70,255,140)
SP=(1.,1.12,1.28,1.5); LAB=("LEICHT","MITTEL","SCHWER","TURBO"); LC=((90,235,150),(120,210,255),(255,200,70),(255,90,120)); TE=("Nur bei PERFEKT siehst du den Geheimbuchstaben!","Es wird immer schwerer!","Gleich kommt das TURBO-Level!","Letztes Level: TURBO!")
WI=(255,255,255)
# ---------- Projektion (wie bl.py)
_E=math.radians(52); _c=math.cos(_E); _s=math.sin(_E); Q2=math.sqrt(.5)
def proj(x,y,z=0): return 540+120*Q2*(x+y),960-120*(Q2*_c*(y-x)+_s*z)
_CA={}
def lade(fn):
    if fn not in _CA:
        a=cv2.imread('/home/claude/spiel/r/'+fn+'.png',cv2.IMREAD_UNCHANGED); assert a is not None,fn
        if a.shape[2]==4 and (fn[:4] in('rot_','blau') and '_m' not in fn or fn[-2:]=='_s' or fn=='ente'):
            q=a[...,3].astype(np.float32); h,w=q.shape; yy,xx=np.mgrid[0:h,0:w]; e=np.clip(np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy))/55,0,1); e=e*e*(3-2*e); so=q>235; a[...,3]=np.where(so&(fn[-2:]!='_s'),q,np.clip(q-13,0,255)*1.05*e).clip(0,255).astype(np.uint8)
        if a.shape[2]==4: a=a.astype(np.float32); a[...,:3]*=a[...,3:]/255; a=np.clip(a+.5,0,255).astype(np.uint8)
        _CA[fn]=a
    return _CA[fn]
def blit(im,s,px,py,ax=None,ay=None,sc=1,rot=0,al=1):
    """im BGRx, s vormultipliziert BGRA, Anker (ax,ay) -> (px,py)"""
    h,w=s.shape[:2]; ax=w/2 if ax is None else ax; ay=h/2 if ay is None else ay; co,si=math.cos(rot)*sc,math.sin(rot)*sc; M=np.array([[co,-si,px-co*ax+si*ay],[si,co,py-si*ax-co*ay]],np.float32); P=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]],np.float32)@M.T; x0,y0=np.floor(P.min(0)).astype(int)-1; x1,y1=np.ceil(P.max(0)).astype(int)+1; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0 or al<=0: return
    M[0,2]-=x0; M[1,2]-=y0; q=cv2.warpAffine(s,M,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)); 
    if al<1: q=cv2.convertScaleAbs(q,alpha=al)
    a=cv2.merge([255-q[...,3]]*3); R=im[y0:y1,x0:x1,:3]; im[y0:y1,x0:x1,:3]=cv2.add(cv2.multiply(R,a,scale=1/255),q[...,:3])
def kontur(mask,step=33):
    """Alphamaske -> gleichmaessige Punkte"""
    m=(mask>110).astype(np.uint8); L,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); L=[l for l in L if cv2.contourArea(l)>1500]; O=[]
    for l in L:
        p=l[:,0].astype(float); k=9; p=np.stack([np.convolve(np.r_[p[-k:,i],p[:,i],p[:k,i]],np.ones(2*k+1)/(2*k+1),'valid') for i in (0,1)],1); q=np.r_[p,p[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; n=max(8,round(d[-1]/step)); s=np.arange(n)*d[-1]/n; O.append(np.stack([np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])],1))
    return O
def marke(c):
    A,B=("SCHICHTWERK","DSGN") if __import__("os").environ.get("BW_MARKE")=="sw" else ("BITWERK","AI"); font(c,"Black",32); a=adv(c,A); b=adv(c,B); x=540-(a+b+8)/2; otext(c,A,x+a/2,150,32,WI,8); otext(c,B,x+a+8+b/2,150,32,(255,160,70),8)
def otext(c,s,x,y,size,rgb=WI,lw=15,maxw=940,w="Black",a=1):
    s=T_(s); font(c,w,size); q=adv(c,s)
    if q>maxw: size*=maxw/q; font(c,w,size); q=adv(c,s)
    c.new_path(); c.move_to(x-q/2,y); c.text_path(s); c.set_line_join(1); col(c,BK,a); c.set_line_width(lw); c.stroke_preserve(); col(c,rgb,a); c.fill()
class Sc:
    """zeichne(c,im,t,o): malt Szene; ziel: Liste Konturen; info=Unterzeile"""
    def __init__(s,info,zeichne,ziel,post=1.1,farbe=(255,90,120),vor=3.0): s.info=info; s.z=zeichne; s.ziel=ziel; s.post=post; s.f=farbe; s.vor=vor
def panel2(c,k,t,ms):
    v,kc=verdict(ms); ok=abs(ms)<=17; q=1 if k==0 else spring((t-.05)*1.6); c.save(); c.translate(0,(1-q)*320); x,y,w,h=90,1420,790,136; rr(c,x,y,w,h,44); col(c,BK,.86); c.fill_preserve(); col(c,GR if ok else WI,1 if ok else .9); c.set_line_width(8 if ok else 5); c.stroke()
    s=T_(f"LEVEL {k+1}")+"/4"; font(c,"ExtraBold",30); text(c,s,x+36,y+46,30,"ExtraBold",(205,205,222),anchor="l"); text(c,LAB[k],x+36+adv(c,s)+20,y+46,30,"Black",LC[k],anchor="l"); text(c,v,x+36,y+112,62,"Black",kc,anchor="l"); z=("+" if ms>0 else "−" if ms<0 else "")+str(abs(ms)); text(c,"ms",x+w-34,y+110,34,"ExtraBold",(205,205,222),anchor="r"); font(c,"Black",62); X=x+w-96
    for ch in reversed(z): col(c,kc); c.move_to(X-20-adv(c,ch)/2,y+112); c.show_text(ch); X-=40
    text(c,TE[k],485,1606 if False else 1402,1,"Black",a=0); c.restore()
def spiel(SZ,name,sp=SP):
    m=sys.modules[name] if name in sys.modules else None; HT=[round(s.vor/p*60)/60 for s,p in zip(SZ,sp)]; PF=[s.vor/h for s,h in zip(SZ,HT)]; D=[h+s.post for h,s in zip(HT,SZ)]+[3.9]; ST=np.cumsum([0]+D); TOTAL=float(ST[-1]); N=round(TOTAL*FPS); EB={}
    def frame(g):
        T=g/FPS; k=min(int(np.searchsorted(ST,T+1e-6,side="right")-1),4); t=T-ST[k]; im=np.zeros((H,W,4),np.uint8); im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf)
        if k<4:
            s=SZ[k]; o=t-HT[k]; ms=round(o*1000); ok=abs(o)<=.0175; oo=o*PF[k] if o<0 else o*(.6+.4*PF[k]); z=1+.035*cl((o+.9)/.9)**2 if o<=0 else 1+.035*math.exp(-o*6); sx=sy=0
            if o>0: am=16*math.exp(-o*8); sx,sy=am*math.sin(o*95),am*math.cos(o*83)
            s.z(c,im,t*PF[k],oo); sf.flush()
            if abs(z-1)>1e-4 or sx: M=np.array([[z,0,540*(1-z)+sx],[0,z,940*(1-z)+sy]],np.float32); im[...]=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            sf.mark_dirty(); c=C.Context(sf); al=1 if o<.06 else max(0,1-(o-.06)/.25); kc=GR if ok else (255,225,80) if abs(o)<.15 else WI; pu=1+.10*math.sin(t*9)
            if al>0:
                c.save(); c.translate(540*(1-z)+sx,940*(1-z)+sy); c.scale(z,z)
                for P in s.ziel:
                    for x,y in P: c.new_path(); c.arc(x,y,14*pu,0,TAU); col(c,BK,al); c.fill()
                    for x,y in P: c.new_path(); c.arc(x,y,8.6*pu,0,TAU); col(c,kc,al); c.fill()
                c.restore()
            c.set_source(grad(0,200,0,470,(0,(0,0,0,.0)),(.4,(0,0,0,.16)),(1,(0,0,0,0)))); c.rectangle(0,200,W,270); c.fill()
            if ok: c.save(); c.translate(540,272); c.rotate(-.03); rr(c,-380,-80,760,160,50); col(c,BK); c.set_line_width(16); c.stroke_preserve(); col(c,GR); c.fill(); text(c,"PERFEKT!",0,44,122,"Black",(6,40,24)); c.restore(); K.GH.karte(c,k); col(c,GR); c.set_line_width(34); c.rectangle(17,17,W-34,H-34); c.stroke()
            else: q=1 if k==0 else spring(t*1.7); c.save(); c.translate(540,350); c.scale(max(q,.01),max(q,.01)); otext(c,"PAUSIERE PERFEKT",0,0,104,(255,225,80) if .02<abs(o)<.15 else WI,20); otext(c,s.info,0,78,54,WI,13,"ExtraBold" and 900); c.restore()
            panel2(c,k,t,ms)
            fr=(TE[0] if t>1.3 or o>-.5 else "Tippe aufs Video!") if k==0 else K.GH.frage(k)
            if o<=.2: a_=1 if k==0 else 1-cl((o+.25)/.2) if abs(o)>.0175 else 0
            else: fr=K.GH.frage(k+1) if k<3 else "Letzter Buchstabe! Hast du das Wort?"; a_=cl((o-.2)/.15)
            if a_>0: otext(c,fr,485,1386,44,(255,225,80),11,800,"Black",a_)
            if .02<o<.12: col(c,WI,.45*(1-(o-.02)/.10)); c.paint()
        else:
            if 0 not in EB: q=np.zeros((H,W,4),np.uint8); q[...,3]=255; s2=C.ImageSurface(C.FORMAT_RGB24,W,H,data=q,stride=W*4); SZ[0].z(C.Context(s2),q,0,-2.2); s2.flush(); b=cv2.GaussianBlur(cv2.resize(q[...,:3],(135,240),interpolation=cv2.INTER_AREA),(0,0),6); EB[0]=(cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC)*.32).astype(np.uint8)
            im[...,:3]=EB[0]; sf.mark_dirty(); endcard(c,t,"WIE OFT","PERFEKT?",(("4×","Reflex-Maschine"),("3×","Richtig stark"),("1–2×","Geht noch was"),("0×","Nochmal von vorn!")),"Geheimwort geknackt? Schreib's!")
        marke(c); left=D[k]-t
        if left<.22:
            q=1-left/.22; f=SZ[(k+1)%4].f if k<3 else SZ[0].f if k==4 else (40,24,70)
            for i,kk in enumerate((WI,f,BK)): c.new_path(); c.arc(540,940,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
        if t<.10 and k>0: col(c,BK,1-t/.10); c.paint()
        sf.flush(); return im[...,:3].copy()
    def sound(fn,ch=0,sty=0,bpm=.5):
        import slib as S; from slib import put,ding,boom,click,whoosh,pop,rise,tm
        S.start(TOTAL); H_=[ST[i]+HT[i] for i in range(4)]; S.beat(TOTAL,bpm,CH[ch],lambda t:any(h-.45<t<h-.01 for h in H_),sty); f="f"
        for i in range(1,5): put(f,whoosh(.34),ST[i]-.26,.55); put(f,boom(.6),ST[i],.3)
        for i,h in enumerate(H_):
            L=HT[i]; x=tm(L)/L; put(f,np.sin(2*np.pi*np.cumsum((150+45*i)*2**(1.8*x**1.7))/48000)*x**2,h-L,.07); put(f,rise(.9),h-.9,.16); [put(f,click(1500+400*(j%2)),h-(j+1)*.25,.35) for j in range(int(L/.25))]; [put(f,ding(q*2**([0,2,4,7][i]/12),1.2,3.8),h+j*.05,.2) for j,q in enumerate((523,659,784,1047))]; put(f,boom(.9),h,.6); put(f,S.flt(S.ns(.4),900,6000)*np.exp(-tm(.4)*10),h+.33,.22); put(f,pop(210),h+.36,.45)
        a=ST[4]; [put(f,pop(330*2**(j*3/12)),a+.4+j*.18,.42) for j in range(4)]; put(f,ding(1047,.9,5),a+1.22,.26); put(f,ding(1568,.9,5),a+1.3,.2); S.save(fn+".wav",H_)
    return frame,N,TOTAL,sound
