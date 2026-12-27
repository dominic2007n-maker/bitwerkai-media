import sys; sys.argv=['x','none']
exec(open('modelle.py').read().split("if __name__=='__main__':")[0])
import time
S=szene('w'); burg(); rand(S,*BOX)
def go(lbl):
    for q in (.5,.8):
        for m in ZN: m.inputs[1].default_value=6.2*q
        t=time.time(); render(S,f'd/zt_{lbl}.png'); print(lbl,q,round(time.time()-t,1),flush=True)
go('a'); S.cycles.max_bounces=3; S.cycles.diffuse_bounces=1; S.cycles.glossy_bounces=1; S.cycles.transparent_max_bounces=12; go('b'); S.cycles.samples=8; S.cycles.adaptive_min_samples=4; S.cycles.adaptive_threshold=.1; go('c')
rand(S,250,480,850,1440); go('d')
