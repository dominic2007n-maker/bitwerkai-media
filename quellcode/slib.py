import numpy as np, subprocess
from scipy.signal import butter,sosfilt
SR=48000; r=np.random.default_rng(7)
tm=lambda L:np.arange(int(L*SR))/SR; hz=lambda m:440*2**((m-69)/12)
def flt(x,a,b=None,t="low"): return sosfilt(butter(2,[a,b] if b else a,"band" if b else t,fs=SR,output="sos"),x)
def ns(L): return r.normal(0,1,int(L*SR))
NS=0; mus=fx=None
def start(T):
    global NS,mus,fx
    NS=int(T*SR); mus=np.zeros((NS,2)); fx=np.zeros((NS,2))
def put(tr,c,t,g=1,pan=0):
    tr=mus if tr=="m" else fx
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

def beat(T,b,bars,quiet=lambda t:False,style=0):
    for q in range(int(T/b)):
        t0=q*b; root,cd=bars[(q//4)%len(bars)]
        if not quiet(t0+.01): put("m",kick(),t0,.62)
        if q%2 and not quiet(t0+.01): put("m",flt(ns(.2),1100,7000)*np.exp(-tm(.2)*22),t0,.16)
        for s in range(4):
            ts=t0+s*b/4
            if quiet(ts): continue
            put("m",flt(ns(.045),8000,t="high")*np.exp(-tm(.045)*(50 if s==2 else 95)),ts,.10 if s==2 else .05,.35*(-1)**s)
            if (s if style==0 else s in(0,3)):
                t=tm(.12 if style==0 else .2); put("m",flt(np.sign(np.sin(2*np.pi*hz(root)*t))+np.sin(2*np.pi*hz(root)*t),620)*np.exp(-t*(9 if style==0 else 6)),ts,.17)
            n=cd[(q*4+s*(3 if style!=1 else 1))%len(cd)]+12; t=tm(.22); w=np.sign if style!=2 else (lambda x:np.sin(x*1.0)*1.6)
            v=flt(sum(w(np.sin(2*np.pi*hz(n)*d*t)) for d in(.996,1.004)),2600)*np.exp(-t*17); put("m",v,ts,.035 if style!=2 else .06,.4*(-1)**s); put("m",v,ts+b*.375,.014,-.5*(-1)**s)
def save(fn,hits=()):
    tt=np.arange(NS)/SR; duck=np.ones(NS)
    for h in hits: duck*=1-.75*np.exp(-np.clip(tt-h,0,None)*5)*(tt>=h)
    m=np.tanh((mus*duck[:,None]*.85+fx*.85)*1.05); subprocess.run(["ffmpeg","-y","-loglevel","error","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar",str(SR),fn],input=m.astype(np.float32).tobytes(),check=True)
