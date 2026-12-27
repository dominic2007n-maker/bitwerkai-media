"""Belohnung: nur in den perfekten Bildern sichtbarer Geheimbuchstabe"""
import sys,os
W_={"stopp2":("CRASH","CRASH"),"stopp3":("MAGIE","MAGIC"),"stoppz":("SUPER","SUPER"),"strasse":("AMPEL","TRUCK"),"silvester":("KNALL","SPARK"),"satisfy":("PERLE","SMILE"),"sport":("TITAN","TITAN"),"weltall":("KOMET","COMET"),"kueche":("PASTA","PASTA"),"technik":("LASER","LASER"),"turbo":("BLITZ","FLASH"),
"auto3d_parken":("HUPE","HORN"),"auto3d_fahrt":("ENTE","DUCK"),"bau3d":("KRAN","LIFT"),"kueche3d":("TOPF","COOK"),"satisfying3d":("TURM","CUBE"),"cartoon_silvester":("BOOM","BOOM"),"cartoon_alltag":("BROT","MILK"),"cartoon_werkstatt":("WERK","TOOL"),"cartoon_sport":("TORE","GOAL"),"cartoon_essen":("EIER","CAKE")}
EN=os.environ.get("BW_LANG")=="en"
def wort(): 
    for a in sys.argv: 
        if a in W_: return W_[a][EN]
    return None
def karte(c,k):
    from core import rr,col,text,font
    w=wort()
    if not w: return
    n=len(w); rr(c,64,366,952,150,40); col(c,(14,10,28),.96); c.fill_preserve(); col(c,(255,212,40)); c.set_line_width(7); c.stroke()
    for i in range(n):
        x=88+i*84; on=i==k; rr(c,x,390,76,102,18); col(c,(255,212,40) if on else (255,255,255),1 if on else .13); c.fill(); text(c,w[i] if on else "?",x+38,465,72 if on else 56,"Black",(24,12,40) if on else (255,255,255),1 if on else .55)
    X=88+n*84+14; m=992-X; text(c,"SECRET LETTER" if EN else "GEHEIMBUCHSTABE",X,434,46,"Black",(255,212,40),anchor="l",maxw=m); text(c,(f"All {n} spell a word!" if EN else f"Alle {n} ergeben ein Wort!"),X,482,38,"ExtraBold",(255,255,255),anchor="l",maxw=m)
