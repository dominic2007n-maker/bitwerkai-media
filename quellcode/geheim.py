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

H="Nur bei PERFEKT siehst du den Geheimbuchstaben!"
TE=(H,"Welches Wort wird das wohl?","Ahnst du es schon? Gleich wird's schneller!","Nur noch einer danach … stimmt deine Vermutung?","Letzter Buchstabe! Hast du das Wort?")
# Offene Frage nach jedem Level (zeigt sich ab dem Ende des Levels und im naechsten Level)
FR={"auto3d_parken":(("Und zwischen zwei Autos?","And between two cars?"),("Klappt das auch rückwärts?","Can you do it in reverse?"),("Und was, wenn das Auto driftet?","And what if the car drifts?")),
"auto3d_fahrt":(("Passt das Auto in die Waschanlage?","Will it fit in the car wash?"),("Und wenn danach nur noch Wasser kommt?","And if there's only water ahead?"),("Schaffst du es noch bis ins Ziel?","Will you make it to the finish?")),
"bau3d":(("Sitzt das Dach danach gerade?","Will the roof end up straight?"),("Wer macht das Loch in der Straße zu?","Who closes the hole in the road?"),("Hält die Brücke, wenn ein Auto kommt?","Will the bridge hold a car?")),
"kueche3d":(("Bleibt das Ei im Becher?","Will the egg stay in the cup?"),("Bleibt der Deckel auf dem Topf?","Will the lid stay on?"),("Und wohin rutscht die Butter?","And where will the butter slide?")),
"satisfying3d":(("Welches Teil fehlt hier noch?","Which piece is still missing?"),("Rollt die Kugel durch den Ring?","Will the ball hit the ring?"),("Passt der Würfel ins Loch?","Will the cube fit the hole?")),
"cartoon_silvester":(("Passt der Hut auf diesen Kopf?","Will the hat fit this head?"),("Wo explodiert die Rakete?","Where will the rocket explode?"),("Welche Zahl fehlt hier noch?","Which number is missing?")),
"cartoon_alltag":(("Was passiert, wenn der Stecker drin ist?","What happens when it's plugged in?"),("Überlebt das Handy den Sturz?","Will the phone survive the fall?"),("Bleibt die Tasse auf dem Tisch?","Will the mug stay on the table?")),
"cartoon_werkstatt":(("Trifft der Hammer den Nagel?","Will the hammer hit the nail?"),("Geht die Tür gleich auf?","Will the door open?"),("Bleibt der Akku drin?","Will the battery stay in?")),
"cartoon_sport":(("Landet der Skater auf der Kiste?","Will the skater land on the box?"),("Fängt der Hund die Scheibe?","Will the dog catch the frisbee?"),("Hält der Torwart den letzten Ball?","Will the keeper save the last one?")),
"cartoon_essen":(("Bleibt die Kirsche oben?","Will the cherry stay on top?"),("Hält die Waffel drei Kugeln?","Can the cone hold three scoops?"),("Landet das Ei wirklich auf dem Brot?","Will the egg land on the bread?"))}
def frage(k):
    """Frage, die in Level k offen ist"""
    for a in sys.argv:
        if a in FR: return FR[a][k-1][EN]
    return ""
