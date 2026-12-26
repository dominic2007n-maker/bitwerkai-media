from core import *; from shell import cta
import numpy as np
def begin(T,base,bl,acc,ghost="",boost=.04):
    im=np.zeros((H,W,4),np.uint8); im[...,:3]=bg(base,bl,T,boost)[...,::-1]; im[...,3]=255; sf=C.ImageSurface(C.FORMAT_RGB24,W,H,data=im,stride=W*4); c=C.Context(sf); dots(c,T,acc,ghost); return c,sf,im
def fin(c,sf,im,left,t,first,nxt,base,bloom=True):
    text(c,"BITWERK",518,150,32,"Black",(255,255,255),.75); font(c,"Black",32); w1=adv(c,"BITWERK"); text(c,"AI",518+w1/2+3,150,32,"Black",(255,150,60),.95,"l")
    if left<.22:
        q=1-left/.22
        for i,kk in enumerate((nxt[2],nxt[1][0],nxt[0])): c.new_path(); c.arc(540,870,max(0,1500*io(q*1.35-i*.17)),0,TAU); col(c,kk); c.fill()
    if t<.08 and not first: col(c,base,1-t/.08); c.paint()
    sf.flush(); o=im[...,:3].copy()
    if not bloom: return o
    q=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); q=cv2.subtract(q,(120,120,120,0)); q=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),7),.55,cv2.GaussianBlur(q,(0,0),24),.65,0); return cv2.add(o,cv2.resize(q,(W,H)))
def pill(c,m,y,T,q=1,hot=True,s=48):
    if q<=.01: return
    z=q*(1+.025*math.sin(T*9)); c.save(); c.translate(540,y); c.scale(z,z); font(c,"Black",s); w_=min(940,adv(c,m)+90); rr(c,-w_/2,-52,w_,104,52); col(c,(255,212,40) if hot else (255,255,255),1 if hot else .16); c.fill(); text(c,m,0,s*.36,s,"Black",(24,12,40) if hot else (255,255,255),maxw=w_-70); c.restore()
KC=[(80,255,150),(60,200,255),(255,190,50),(255,70,110)]
def endcard(c,t,a,b,rows,ct):
    pop_text(c,a,540,370,112,t*1.3,(255,255,255)); pop_text(c,b,540,500,132,t*1.3-.1,(80,255,150),maxw=940)
    for i,(p,q) in enumerate(rows):
        kc=KC[i]; e=spring((t-.4-i*.18)*1.35); y=585+i*152
        if e>.01: c.save(); c.translate((1-e)*(-900 if i%2 else 900),0); rr(c,110,y,860,128,36); col(c,(255,255,255),.11); c.fill_preserve(); col(c,kc,.9); c.set_line_width(4); c.stroke(); rr(c,128,y+16,250,96,26); col(c,kc); c.fill(); text(c,p,253,y+84,56,"Black",(14,10,30),maxw=220); text(c,q,414,y+83,52,"ExtraBold",anchor="l",maxw=530); c.restore()
    cta(c,t-1.2,ct)
def segm(ST,T): k=sum(T+1e-6>=s for s in ST[1:]); k=min(k,len(ST)-2); return k,T-ST[k]
def cum(D): s=[0]; [s.append(s[-1]+d) for d in D]; return s
P1=((14,10,44),((112,40,255),(0,190,255),(255,70,150)),(255,212,40)); P2=((4,28,30),((0,210,130),(0,130,255),(120,255,90)),(80,255,160)); P3=((42,14,6),((255,120,20),(255,50,60),(255,200,40)),(255,180,60)); P4=((38,6,32),((255,40,130),(130,50,255),(255,110,60)),(255,110,170)); P5=((6,16,52),((0,150,255),(90,60,255),(0,230,240)),(80,215,255))
def sfx_end(S,a):
    S.put("f",S.whoosh(.34),a-.26,.5); S.put("f",S.boom(.7),a,.35); [S.put("f",S.pop(330*2**(j*3/12)),a+.4+j*.18,.42) for j in range(4)]; S.put("f",S.ding(1047,.9,5),a+1.22,.26); S.put("f",S.ding(1568,.9,5),a+1.3,.2)
def win(S,t,k=0): [S.put("f",S.ding(x*2**(k/12),1.,4.5),t+j*.065,.24) for j,x in enumerate((784,988,1175,1568))]; S.put("f",S.boom(.9),t,.6)
CH=[[(33,(57,60,64,69)),(29,(53,57,60,65)),(36,(55,60,64,67)),(31,(55,59,62,67))],[(28,(59,64,67,71)),(36,(60,64,67,72)),(31,(59,62,67,71)),(33,(57,60,64,69))],[(31,(55,58,62,65)),(27,(51,55,58,62)),(34,(53,58,62,65)),(29,(53,57,60,65))],[(36,(60,64,67,72)),(33,(57,60,64,69)),(29,(57,60,65,69)),(31,(55,59,62,67))]]
