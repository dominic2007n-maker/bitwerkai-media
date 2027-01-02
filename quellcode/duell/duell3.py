from duell import *
n=lambda s:('t',s); a=lambda d,e,g:('a',T2(d,e),g)
frame,_s,N=duell([(T2("Hau, wenn es","Slap when it's"),T2("ÜBER 50 IST!","OVER 50!"),[n("48"),n("37"),n("49"),n("15"),n("51")],.72),
 (T2("Hau, wenn","Slap when"),T2("PFEIL = WORT!","ARROW = WORD!"),[a("LINKS","LEFT",0),a("OBEN","UP",90),a("RECHTS","RIGHT",180),a("UNTEN","DOWN",0),a("LINKS","LEFT",180)],.95),
 (T2("Hau, wenn die","Slap when the"),T2("RECHNUNG STIMMT!","MATH IS RIGHT!"),[n("7+5=13"),n("9+6=14"),n("8+8=18"),n("6×4=24")],1.3),
 (T2("Hau beim","Slap on the"),T2("SCHREIBFEHLER!","TYPO!"),[n(T2("Fahrrad","Bicycle")),n(T2("Pizza","Pizza")),n(T2("Kühlschrank","Calendar")),n(T2("Kalender","Umbrella")),n(T2("Schokoalde","Choclate"))],1.05)],HO_)
def sound(): _s('duell3')
