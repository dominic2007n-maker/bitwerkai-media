from zeig import *
D=[("⏰","immer zu","spät kommt"),("📱","nie auf Nachrichten","antwortet"),("🍟","bei anderen vom","Teller klaut"),("😂","im falschen","Moment lacht"),("🧭","sich sogar mit","Navi verfährt"),("❤️","man nachts um 3","anrufen kann")]
E_=[("⏰","is always","late"),("📱","never texts","back"),("🍟","steals your","fries"),("😂","laughs at the","worst moment"),("🧭","gets lost even","with GPS"),("❤️","you can call","at 3 a.m.")]
frame,_s,N=zeig(E_ if EN else D,T2("DEINEN FREUNDEN!","YOUR FRIENDS!"),(T2("WIE OFT WURDE AUF","HOW OFTEN DID THEY"),T2("DICH GEZEIGT?","POINT AT YOU?"),(("0",T2("Unschuldig","Innocent")),("1–2",T2("Ganz normal","Totally normal")),("3–4",T2("Verdächtig","Suspicious")),("5–6",T2("Du bist das Problem","You're the problem"))),T2("Schick's in eure Gruppe!","Send it to the group chat!")),.58)
def sound(): _s('zeig1')
