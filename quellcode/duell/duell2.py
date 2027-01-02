from duell import *
e=lambda s:('e',s); p=lambda a,b:('p',a,b)
frame,_s,N=duell([(T2("Hau bei","Slap on"),T2("ESSEN!","FOOD!"),[e("🎈"),e("🏀"),e("🌵"),e("🧼"),e("🍕")],.72),
 (T2("Hau, wenn das Tier","Slap if the animal"),T2("FLIEGEN KANN!","CAN FLY!"),[e("🐢"),e("🐘"),e("🐟"),e("🐧"),e("🐇"),e("🦆")],.78),
 (T2("Hau beim","Slap on the"),T2("WÜTENDEN!","ANGRY ONE!"),[e("😀"),e("😴"),e("😳"),e("😂"),e("😭"),e("😡")],.66),
 (T2("Hau, wenn beides","Slap when both"),T2("RÄDER HAT!","HAVE WHEELS!"),[p("🚗","🚁"),p("🛶","🚲"),p("🚀","🚌"),p("⛵","🚂"),p("🚜","🛵")],.95)],HO_)
def sound(): _s('duell2')
