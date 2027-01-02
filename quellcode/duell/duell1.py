from duell import *
w=lambda d,e,k:('w',T2(d,e),k); f=lambda k:('f',k); n=lambda s:('t',s); p=lambda a,b:('p',a,b)
frame,_s,N=duell([(T2("Hau bei","Slap on"),T2("GRÜN!","GREEN!"),[f(GB),f(BU),f(ORA),f(LI),f(GR)],.72),
 (T2("Hau bei einer","Slap on an"),T2("GERADEN ZAHL!","EVEN NUMBER!"),[n("7"),n("23"),n("41"),n("65"),n("89"),n("38")],.72),
 (T2("Hau, wenn","Slap when"),T2("WORT = FARBE!","WORD = COLOR!"),[w("BLAU","BLUE",RO),w("ROT","RED",GR),w("GRÜN","GREEN",LI),w("GELB","YELLOW",BU),w("ROT","RED",RO)],.9),
 (T2("Hau bei","Slap on"),T2("2 GLEICHEN!","2 OF A KIND!"),[p("🍎","🍅"),p("🐶","🐺"),p("⚽","🏀"),p("🚗","🚙"),p("🍓","🍓")],.85)],HO_)
def sound(): _s('duell1')
