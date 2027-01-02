import sys; sys.path[:0]=['/home/claude/satis','/home/claude/spiel','/home/claude/stopp']
from satis import *
from PIL import Image,ImageDraw,ImageFont
_F=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109); _C={}
def emo(c,ch,x,y,s):
    if ch not in _C:
        im=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(im).text((0,0),ch,font=_F,embedded_color=True); im=im.resize((408,384),Image.LANCZOS); a=np.array(im).astype(np.float32); al=a[...,3:]/255; a[...,:3]=np.clip(a[...,:3],0,255)*al; b=np.ascontiguousarray(a[...,[2,1,0,3]].astype(np.uint8)); _C[ch]=(b,C.ImageSurface(C.FORMAT_ARGB32,408,384,data=b,stride=408*4))
    c.save(); c.translate(x,y); s=max(s,2); c.scale(s/408,s/408); c.set_source_surface(_C[ch][1],-204,-192); c.paint(); c.restore()
RO=(240,52,60); GR=(30,196,92); BU=(40,120,250); GB=(255,206,30); ORA=(255,128,20); LI=(165,80,245); DK=(22,18,44); YM=930; HK=2.3; IN=1.55; HO=1.15; RV=.85
# Karten: ('f',Farbe) ('t',Text) ('w',Wort,Farbe) ('e',Emoji) ('p',E1,E2) ('a',Wort,Winkel)
def karte(c,k,q,ok):
    """Karte zentriert bei 0,0 (500x430), q=Zeit seit Erscheinen"""
    s=.86+.14*spring(q*2.2); c.save(); c.scale(s,s); w,h=620,430; rr(c,-w/2+10,-h/2+16,w,h,56); col(c,BK,.35); c.fill(); rr(c,-w/2,-h/2,w,h,56); col(c,k[1] if k[0]=='f' else WI); c.fill_preserve(); col(c,MI if ok else WI); c.set_line_width(22 if ok else 12); c.stroke()
    if k[0]=='t': text(c,k[1],0,62 if len(k[1])<4 else 46,210 if len(k[1])<4 else 130,"Black",DK,maxw=540)
    if k[0]=='w': text(c,k[1],0,56,160,"Black",k[2],maxw=540)
    if k[0]=='e': emo(c,k[1],0,0,330)
    if k[0]=='p': emo(c,k[1],-150,0,250); emo(c,k[2],150,0,250)
    if k[0]=='a':
        c.save(); c.translate(0,-62); c.rotate(k[2]*math.pi/180); c.new_path(); [c.line_to(*p) for p in ((-120,-30),(20,-30),(20,-84),(130,0),(20,84),(20,30),(-120,30))]; c.close_path(); col(c,DK); c.set_line_join(1); c.set_line_width(14); c.stroke_preserve(); c.fill(); c.restore(); text(c,k[1],0,166,108,"Black",DK,maxw=540)
    c.restore()
def duell(R,hook):
    """R: Liste (Zeile1, Zeile2, Karten (letzte = Treffer), Takt)"""
    nr=len(R); D=[IN+len(r[2])*r[3]-r[3]+HO+RV for r in R]; ST=[HK+sum(D[:i]) for i in range(nr)]; TR=[ST[i]+IN+(len(R[i][2])-1)*R[i][3] for i in range(nr)]; TEND=ST[-1]+D[-1]
    ba=grund((34,92,214),(12,22,84),540,1400); bp=grund((226,48,122),(84,8,62),540,460); B=bp.copy(); B[YM:]=ba[YM:]; LK=((90,235,150),(120,210,255),(255,205,70),(255,90,120))
    def half(c,t):
        # lokales System: 0 = Mittellinie, y nach unten zum Spieler
        if t<HK:
            q=spring(t*1.5+.45); c.save(); c.translate(0,0); text(c,T2("1 HANDY, 2 SPIELER","1 PHONE, 2 PLAYERS"),0,128,68,"ExtraBold",GE,maxw=900); otext(c,T2("DUELL!","DUEL!"),0,300,178*(.8+.2*q),WI,26); y=430+ (26*abs(math.sin(t*9))); emo(c,"👊",0,y,170); otext(c,hook[0],0,604,60,WI,14,900); otext(c,hook[1],0,682,66,GE,14,900); c.restore(); return
        i=max(j for j in range(nr) if t>=ST[j]); r=R[i]; q=t-ST[i]
        if q<IN:
            e=spring(q*1.7); text(c,T2(f"RUNDE {i+1} VON {nr}",f"ROUND {i+1} OF {nr}") if i<nr-1 else T2("FINALE: ZÄHLT DOPPELT!","FINAL: DOUBLE POINTS!"),0,150,54,"ExtraBold",LK[i%4],maxw=880); c.save(); c.translate(0,330); c.scale(max(.05,e),max(.05,e)); otext(c,r[0],0,-20,86,WI,18,900); otext(c,r[1],0,110,124,GE,24,920); c.restore()
            if i==0: text(c,T2("Zu früh? Punkt für den anderen!","Too early? Point for your rival!"),0,570,46,"ExtraBold",WI,maxw=880)
            return
        n=min(len(r[2])-1,int((q-IN)/r[3])); ok=t>=TR[i]+HO; text(c,f"{r[0]} {r[1]}",0,112,50,"ExtraBold",WI,.95,maxw=900); c.save(); c.translate(0,362); karte(c,r[2][n],q-IN-n*r[3],ok); c.restore()
        if ok: e=spring((t-TR[i]-HO)*1.8); c.save(); c.translate(0,668); c.scale(max(.05,e),max(.05,e)); otext(c,T2("WER WAR SCHNELLER?","WHO WAS FASTER?"),0,0,70,MI,16,900); c.restore()
    def z(t):
        O=B.copy(); i=max([0]+[j for j in range(nr) if t>=ST[j]])
        for j in range(nr):
            q=t-TR[j]-HO
            if 0<=q<.25: O=cv2.add(O,np.full_like(O,int(60*(1-q/.25))))
        def f(c):
            for s in (0,1):
                c.save(); c.translate(540,YM); c.rotate(math.pi*s); half(c,t); c.restore()
            c.rectangle(0,YM-34,W,68); col(c,BK,.92); c.fill()
            if t>=ST[0]: # Rundenpunkte
                for j in range(nr): a=t>=TR[j]+HO; kreis(c,540+(j-(nr-1)/2)*74,YM,17,MI if a else LK[j%4] if j==i else (70,70,92))
            else: text(c,T2("HANDY IN DIE MITTE LEGEN","PUT THE PHONE BETWEEN YOU"),540,YM+15,40,"Black",WI,maxw=900)
            for j in range(nr):
                for y in (YM-360,YM+360): parts(c,540,y,t-TR[j]-HO,30,900,[MI,WI,GE],j+3,900,.8,up=150)
        return kopf(O,f)
    def ton(S):
        from slib import put,tm,ns,flt,hz,ding,boom,pop,click,whoosh
        b=.5; seq=(40,40,43,40,45,43,40,38)
        for k in range(int(TEND/b)):
            x=tm(.3); put("m",np.sin(2*np.pi*(48*x+7*(1-np.exp(-x*32))))*np.exp(-x*11),k*b,.5); put("m",flt(ns(.05),7000,15000)*np.exp(-tm(.05)*70),k*b+b/2,.10); m=seq[k%8]; y=tm(.34); [put("m",flt(np.sign(np.sin(2*np.pi*hz(m)*y)),60,520)*np.exp(-y*7),k*b+o*b,.16) for o in (0,.5,.75)]
            if k%2: put("m",flt(ns(.14),1200,7000)*np.exp(-tm(.14)*24),k*b,.15)
        put("f",boom(.7),.02,.5); put("f",pop(300),.12,.4)
        for i,r in enumerate(R):
            put("f",whoosh(.3),ST[i]-.14,.45); put("f",ding(660,.5,7),ST[i]+.1,.14)
            for n in range(len(r[2])): a=ST[i]+IN+n*r[3]; put("f",click(1900),a,.45); put("f",pop(430),a,.34)   # Treffer klingt gleich: nichts verraten
            a=TR[i]+HO; [put("f",ding(f,1.,4),a+j*.05,.24) for j,f in enumerate((659,784,1047,1319))]; put("f",boom(.5),a,.4)
    return bau(TEND,z,(T2("WER HAT","WHO"),T2("GEWONNEN?","WON?"),(("5 : 0",T2("Endgegner","Final boss")),("4 : 1",T2("Klarer Sieg","Clear win")),("3 : 2",T2("Revanche!","Rematch!")),("0 : 0",T2("Habt ihr gepennt?","Were you asleep?"))),T2("Schick's deinem Gegner!","Send it to your rival!")),ton,[t+HO for t in TR])
HO_=(T2("Wer zuerst auf den Tisch haut,","First one to slap the table"),T2("kriegt den Punkt!","gets the point!"))
