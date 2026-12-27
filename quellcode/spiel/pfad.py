import math,numpy as np
class Weg:
    """Punktliste -> Pose nach Bogenlaenge; Ziel = s0"""
    def __init__(s,P,ziel,rueck=False):
        P=np.array(P,float); d=np.hypot(*np.diff(P,axis=0).T); s.L=np.concatenate([[0],np.cumsum(d)]); s.P=P; s.s0=float(np.interp(ziel,np.arange(len(P)),s.L)); a=np.unwrap(np.arctan2(*np.diff(P,axis=0).T[::-1])); s.A=np.concatenate([a,[a[-1]]])+(math.pi if rueck else 0); s.M=s.L.copy()
    def pos(s,ds):
        q=min(max(s.s0+ds,0),s.L[-1]); return float(np.interp(q,s.L,s.P[:,0])),float(np.interp(q,s.L,s.P[:,1])),float(np.interp(q,s.L,s.A))
def linie(a,b,n=200): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
def bogen(cx,cy,r,a0,a1,n=120): return [(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def naechst(P,p): P=np.array(P); return int(np.argmin(np.hypot(P[:,0]-p[0],P[:,1]-p[1])))
def w(P,z,rueck=False): return Weg(P,naechst(P,z),rueck)
A1=w(linie((-13,0),(3,0)),(0,0))
A2=w(linie((-12,-4.4),(-2.2,-4.4))+bogen(-2.2,-2.2,2.2,-math.pi/2,0)[1:]+linie((0,-2.2),(0,4))[1:],(0,.7))
_x=np.linspace(11,-1.2,500); A3=w([(x,1.2 if x<.35 else 1.2-2.9*(lambda q:q*q*(3-2*q))(min(1,(x-.35)/5.2))) for x in _x],(0,1.2),True)
B1=w(linie((0,-13),(0,3.5)),(0,-1.2)); B2=w(linie((-13,0),(9,0)),(0,0)); B3=w(linie((0,-13),(0,5)),(0,.6))
_x=np.linspace(-12,5,600); B4=w([(x,1.05*math.sin((x+.9)*.52)*(lambda q:q*q*(3-2*q))(min(1,max(0,-(x+.9)/3))) if x<-.9 else 0) for x in _x],(1.2,0))
def wink(W): return sorted({round(math.degrees(a)/2.5)%144 for a in W.A})
STEP=2.5
_x=np.linspace(-12,12,900); E3=w([(x,1.5*math.sin(x*.62)) for x in _x],(0,0))
