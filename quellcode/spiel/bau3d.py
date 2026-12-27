from drei import *
def runter(o,h=1.55,s=.35): return (-o)*h if o<0 else 0
def c1(c,b,t,o):
    b[...,:3]=lade('c1'); w=.45*math.sin(o*2.2) if o<0 else 0; f=max(0,o-.22); dx=9*f*f
    blit(b,lade('laster'),*proj(dx,0),None,640*.62)
    if o<.22: geg(b,'cont',-.75+w,0,.9+runter(o),.80,gz=.9,hsch=.8)
    else: px,py=proj(-.75+dx,0,.9); s=lade('cont_m'); blit(b,s,px,py,None,s.shape[0]*.80)
    X,Y=proj(-.75,0,.9); rauch(c,o,X,Y+30,14); ruf(c,o-.3,"UND WEG!",560,640)
def c2(c,b,t,o):
    b[...,:3]=lade('c2'); w=.55*math.sin(o*2.6) if o<0 else 0; f=max(0,o-.10); z=2.0+runter(o,1.6)+(math.sin(min(1,f/.45)*math.pi)*.9 if f else 0); geg(b,'dach',w+.5*io(f/.45),-.0-.35*io(f/.45),z,.74,gz=2.0,hsch=.7); X,Y=proj(0,0,2.0); rauch(c,o,X,Y+60,16); ruf(c,f-.4,"SCHIEF!",780,600)
def c3(c,b,t,o):
    b[...,:3]=lade('c3'); x=o*3.6 if o<0 else 3.9*o; y=.9*math.sin(-o*1.5) if o<0 else -.5*o; px,py=proj(-x*-1 if False else x,y); s=lade('deckel_s'); blit(b,s,*proj(x-SHX*.95,y-SHY*.95),None,None,al=.9); blit(b,lade('deckel'),px,py); [disc_(c,px-60-i*24,py-24-i*13,10+i*3,(255,230,140),.35*(1-i/6)) for i in range(6)] if (o<0 or o>.1) else None; ruf(c,o-.25,"VORBEI!",560,650)
def c4(c,b,t,o):
    b[...,:3]=lade('c4'); w=.4*math.sin(o*3) if o<0 else 0; y=.35*math.sin(o*2.3) if o<0 else 0; geg(b,'seg',w,y,1.0+runter(o,1.7),.74,gz=0 if False else 0,hsch=.55) if o<.12 else (lambda s:blit(b,s,*proj(0,0,1.0),None,s.shape[0]*.74))(lade('seg_m'))
    X,Y=proj(0,0,1.2); rauch(c,o,X,Y,12); f=o-.15
    if f>0: auto(b,'rot',-8+11*f,0,0,1.33)
SZ=[Sc("wenn der Container sitzt",c1,gziel('cont_m',-.75,0,.9,.80),1.3,(240,205,150)),Sc("wenn das Dach sitzt",c2,gziel('dach_m',0,0,2.0,.74),1.3,(150,215,140)),Sc("wenn der Deckel zu ist",c3,gziel('deckel',0,0,0,.5),1.2,(150,155,180)),Sc("wenn die Brücke passt",c4,gziel('seg_m',0,0,1.0,.74),1.5,(50,165,225))]
frame,N,TOTAL,_s=spiel(SZ,__name__)
def sound(): _s("bau3d",0,1)
