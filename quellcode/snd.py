import numpy as np, subprocess
from scipy.signal import butter,sosfilt
from reel import ST,R,TOTAL
SR=48000; NS=int(TOTAL*SR); mus=np.zeros((NS,2)); fx=np.zeros((NS,2)); r=np.random.default_rng(7)
tm=lambda L:np.arange(int(L*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def flt(x,a,b=None,t="low"): return sosfilt(butter(2,[a,b] if b else a,"band" if b else t,fs=SR,output="sos"),x)
def ns(L): return r.normal(0,1,int(L*SR))
def put(tr,c,t,g=1,pan=0):
    i=int(round(t*SR)); 
    if i<0: c=c[-i:]; i=0
    c=c[:max(0,NS-i)]; tr[i:i+len(c),0]+=c*g*(1-max(0,pan)); tr[i:i+len(c),1]+=c*g*(1+min(0,pan))
def swp(f0,f1,L,k=5): t=tm(L); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*k))/SR)
def kick(): t=tm(.34); return swp(165,46,.34,34)*np.exp(-t*9)
def boom(L=1.1): t=tm(L); return np.tanh(2*swp(130,34,L,14)*np.exp(-t*4.2))+.3*flt(ns(L),1200)*np.exp(-t*14)
def ding(f,L=1.0,k=5): t=tm(L); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.2*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*k)
def pop(f=420): t=tm(.09); return np.sin(2*np.pi*np.cumsum(f*(1+9*t))/SR)*np.exp(-t*38)
def click(f=2500): return flt(ns(.03),f*.6,min(f*2,20000))*np.exp(-tm(.03)*150)
def whoosh(L=.3): n=ns(L); x=np.linspace(0,1,len(n)); return (flt(n,900)*(1-x)+flt(n,1200,8000)*x)*np.sin(np.pi*x**1.6)
def rise(L): t=tm(L); x=t/L; return (np.sin(2*np.pi*np.cumsum(180+900*x**2.5)/SR)*.35+flt(ns(L),700,7000)*.8)*x**2.6
def glass():
    x=flt(ns(.9),2500,14000)*np.exp(-tm(.9)*16)
    for _ in range(34): i=int(abs(r.normal(0,.22))*SR); g=ding(r.uniform(2400,7800),.22,26)*r.uniform(.1,.5); g=g[:max(0,len(x)-i)]; x[i:i+len(g)]+=g
    return x
def buzz(): t=tm(.22); return np.tanh(3*(np.sign(np.sin(2*np.pi*118*t))+np.sign(np.sin(2*np.pi*125*t))))*.5*np.minimum(1,(.22-t)/.03)
b=.5; bars=[(33,(57,60,64,67)),(29,(53,57,60,64)),(36,(55,60,64,67)),(31,(55,59,62,67))]
hits=[(ST[i]+R[i][1]) for i in range(5)]
def quiet(t): return any(h-.52<t<h-.01 for h in hits)   # Pause vor jedem Treffer
for q in range(int(TOTAL/b)):
    t0=q*b; root,cd=bars[(q//4)%4]
    if not quiet(t0+.01): put(mus,kick(),t0,.62)
    if q%2 and not quiet(t0+.01): put(mus,flt(ns(.2),1100,7000)*np.exp(-tm(.2)*22),t0,.16); put(mus,flt(ns(.05),1500,5000)*np.exp(-tm(.05)*60),t0+.012,.12)
    for s in range(4):
        ts=t0+s*b/4
        if quiet(ts): continue
        put(mus,flt(ns(.045),8000,t="high")*np.exp(-tm(.045)*(50 if s==2 else 95)),ts,.10 if s==2 else .05,.35*(-1)**s)
        if s: # pumpender Bass auf den Offbeats
            t=tm(.12); put(mus,flt(np.sign(np.sin(2*np.pi*hz(root)*t))+np.sin(2*np.pi*hz(root)*t),620)*np.exp(-t*9),ts,.17)
        n=cd[(q*4+s*3)%4]+12; t=tm(.22); v=flt(sum(np.sign(np.sin(2*np.pi*hz(n)*d*t)) for d in(.996,1.004)),2600)*np.exp(-t*17); 
        put(mus,v,ts,.035,.4*(-1)**s); put(mus,v,ts+.1875,.014,-.5*(-1)**s)
for i in range(1,6): put(fx,whoosh(.34),ST[i]-.28,.55); put(fx,boom(.7),ST[i],.30); [put(fx,pop(380+60*k),ST[i]+.05+k*.05,.10) for k in range(4)]
put(fx,boom(.8),0,.45)
for i,h in enumerate(hits):
    put(fx,rise(1.0),h-1.0,.20)
    for k,d in enumerate((1.0,.75,.5,.375,.25,.1875,.125,.0625)): put(fx,ding(880+90*k,.06,60),h-d,.13)
# 1 Handy
a=ST[0]+3; put(fx,click(1800),a-.67,.9); put(fx,np.sin(2*np.pi*np.cumsum(np.linspace(1500,480,int(.6*SR)))/SR)*np.linspace(.2,1,int(.6*SR)),a-.61,.10); put(fx,boom(),a,.95); put(fx,glass(),a+.006,.62); put(fx,click(900),a+.42,.8); put(fx,boom(.3),a+.42,.25)
# 2 Akku
a=ST[1]; t=tm(3.0); p=(t/3)**1.75; put(fx,np.sin(2*np.pi*np.cumsum(160+620*p)/SR)*(.3+.7*p)*.5+.12*np.sign(np.sin(2*np.pi*np.cumsum(80+310*p)/SR)),a,.085); put(fx,ding(1319,.9,5),a+3,.34); put(fx,ding(1760,.9,5),a+3.07,.26); put(fx,boom(),a+3,.6)
for k in range(5): put(fx,buzz(),a+3.14+k*.15,.13)
# 3 USB
a=ST[2]
for h in (1,2): put(fx,click(700),a+h,1.0); put(fx,boom(.25),a+h,.35); put(fx,buzz(),a+h+.03,.30); put(fx,whoosh(.26),a+h+.28,.22)
put(fx,click(3200),a+3,1.0); put(fx,click(1500),a+3.05,1.1); put(fx,boom(),a+3,.75)
for k,f in enumerate((659,988,1319)): put(fx,ding(f,.8,6),a+3.08+k*.09,.24)
# 4 Toast
a=ST[3]; [put(fx,click(3800),a+.1*k,.22) for k in range(15)]; t=tm(.5); put(fx,np.sin(2*np.pi*(210*t+3.2*np.sin(2*np.pi*31*t)))*np.exp(-t*7),a+1.54,.42); put(fx,click(1200),a+1.54,1.0); put(fx,ding(2093,1.1,4),a+2,.36); put(fx,boom(.6),a+2,.45); put(fx,boom(.25),a+2.46,.4)
# 5 Mitternacht
a=ST[4]; [put(fx,click(2100),a+k,1.0) or put(fx,ding(523,.35,14),a+k,.25) for k in range(3)]
for m,f in enumerate((262,523,659,784)): put(fx,ding(f,1.6,2.2),a+3,.17)
for k in range(3): t=tm(.75); put(fx,np.sin(2*np.pi*np.cumsum(np.linspace(700,2100,len(t)))/SR)*np.linspace(0,1,len(t))**2,a+2.25+.1*k,.05,(-.6,.6,0)[k]); put(fx,boom(1.0),a+3+.1*k,.6,(-.4,.4,0)[k]); [put(fx,click(r.uniform(1800,5000)),a+3.1+.1*k+abs(r.normal(0,.28)),r.uniform(.15,.5),r.uniform(-.8,.8)) for _ in range(26)]
# Ende
a=ST[5]
for k in range(4): put(fx,pop(330*2**(k*3/12)),a+.5+k*.25,.42); put(fx,whoosh(.22),a+.38+k*.25,.16)
put(fx,ding(1047,.9,5),a+1.72,.26); put(fx,ding(1568,.9,5),a+1.80,.20); put(fx,boom(.5),a+1.7,.35)
tt=np.arange(NS)/SR; duck=np.ones(NS)
for h in hits: duck*=1-.75*np.exp(-np.clip(tt-h,0,None)*5)*(tt>=h)
m=np.tanh((mus*duck[:,None]*.85+fx*.85)*1.05)
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar",str(SR),"s.wav"],input=m.astype(np.float32).tobytes(),check=True); print("ok",TOTAL)
