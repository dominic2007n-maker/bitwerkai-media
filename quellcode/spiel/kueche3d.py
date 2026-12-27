from drei import *
def fall(bg,fn,z0,cy,h,sw,fr,nach,wort,wx=770,wy=640,sm=True,k=(255,215,80)):
    def z(c,b,t,o):
        b[...,:3]=lade(bg); 
        if o<0: x,y,zz,r=sw*math.sin(o*fr),sw*.6*math.sin(o*fr*.8),z0-o*h,.10*math.sin(o*fr)
        else: x,y,zz,r=nach(o,z0)
        geg(b,fn,x,y,zz,cy,rot=r,gz=min(z0,zz) if o<.15 else .15,hsch=.6); X,Y=proj(0,0,z0); (rauch(c,o,X,Y+20,9,.8) if sm else None); funk(c,o,X,Y,k,26); ruf(c,o-.2,wort,wx,wy)
    return z
def huepf(vx,vy,vz,g=13,rr_=3,d=.08): return lambda o,z0: (vx*max(0,o-d),vy*max(0,o-d),z0+vz*max(0,o-d)-g*max(0,o-d)**2,rr_*max(0,o-d))
SZ=[Sc("wenn der Burger fertig ist",fall('d1','bun',1.32,.62,1.9,.5,2.6,huepf(3.4,1.2,3.4),"HOPPLA!"),gziel('bun',0,0,1.32,.62),1.2,(255,190,110)),
 Sc("wenn das Ei im Becher sitzt",fall('d2','ei',.86,.72,2.0,.6,3.0,huepf(-2.2,-2.6,4.2,13,-4),"BOING!",760,620,k=(255,240,200)),gziel('ei',0,0,.86,.72),1.2,(150,215,225)),
 Sc("wenn der Deckel sitzt",fall('d3','deck',1.49,.62,1.9,.7,2.8,huepf(2.2,-2.0,3.8,13,2.5),"KLAPPER!",600,620,k=(255,110,90)),gziel('deck',0,0,1.49,.62),1.2,(255,214,170)),
 Sc("wenn die Butter liegt",fall('d4','butter',1.95,.5,1.9,.55,3.2,lambda o,z0:(1.1*o*(1+2*o),-.9*o*(1+2*o),z0-(0 if o<.45 else 14*(o-.45)**2),.4*o),"FLUTSCH!",690,640),gziel('butter',0,0,1.95,.5),1.2,(205,180,250))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("kueche3d",3,0)
