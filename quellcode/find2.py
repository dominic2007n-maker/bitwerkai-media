import find as F; from find import *
CHR=[("A","V"),("M","N"),("O","Q"),("B","8"),("O","0")]
F.LV[:]=[(4,3,2.6,"Ein V statt A!"),(5,4,3.0,"Ein N statt M!"),(6,5,3.4,"Ein Q statt O!"),(7,6,4.0,"Eine 8 statt B!"),(8,7,4.8,"Eine Null statt O!")]
F.ODD[:]=[9,7,22,17,44]; F.PAL[:5]=[PAL[4],PAL[2],PAL[0],PAL[1],PAL[3]]
F.ST[:]=[0]; [F.ST.append(F.ST[-1]+l[2]+RV) for l in F.LV]; F.DU[:]=[l[2]+RV for l in F.LV]+[END]; F.TOTAL=TOTAL=F.ST[-1]+END; F.N=N=round(TOTAL*FPS)
F.TEASE[:]=[("Es wird immer schwerer!","Gleich wird's schwerer!"),("Level 5 ist fies!","Das nächste ist kniffliger!"),("Bleib dran!","Jetzt wird's richtig schwer!"),("Nur noch eins danach!","Letztes Level: O oder 0?"),("Eine NULL unter lauter O!","Respekt, wenn ja!")]
def icon(c,k,odd):
    s=CHR[k][1 if odd else 0]; font(c,"Black",.92); e=c.text_extents(s); c.move_to(-e[0]-e[2]/2,-e[1]-e[3]/2); col(c,(255,255,255)); c.show_text(s)
F.icon=icon; frame=F.frame
def sound(): F.sound(); import os; os.replace("find.wav","find2.wav")
