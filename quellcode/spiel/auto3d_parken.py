from drei import *
SR=3.3
dr=lambda o: o*SR if o<0 else SR*.18*(1-math.exp(-o/.18))
def z4(c,b,t,o):
    v=3.6; b[...,:3]=lade('a4'); tau=.30; ds=o*v if o<0 else v*tau*(1-math.exp(-o/tau)); x,y=ds,ds*.22 if o<0 else ds*.0; 
    for i in range(9):
        q=o-.09*i; e=q*v if q<0 else v*tau*(1-math.exp(-q/tau)); px,py=proj(e,e*.22 if q<0 else 0); disc_(c,px+math.sin(i*3)*40,py+30,24+i*9,(230,225,255),.20*(1-i/9)) if q<.3 else None
    auto(b,'rot',x,y,dr(o)); 
    if o>.45: ruf(c,o-.45,"DRIFT!",760,660); funk(c,o-.45,540,900,(190,150,255))
SZ=[Sc("genau in der Parklücke",fahr(pfad.A1,'a1','rot',3.4,2.35),autoziel('rot',0,0,0),1.5,(255,196,120)),
 Sc("wenn du richtig einparkst",fahr(pfad.A2,'a2','rot',3.6,.95,vor='a2_f',kn=("RUMMS!",760,600)),autoziel('rot',36,0,.7),1.25,(128,205,235)),
 Sc("rückwärts in die Lücke",fahr(pfad.A3,'a3','rot',3.4,.62,kn=("KRACH!",330,650,-1)),autoziel('rot',0,0,1.2),1.25,(170,220,130)),
 Sc("mitten im Drift",z4,autoziel('rot',0,0,0),1.5,(120,100,200))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("auto3d_parken",2,0)
