from zeig import *
D=[("💡","überall das Licht","anlässt"),("🛋️","vor dem Fernseher","einschläft"),("🥛","die leere Packung","zurückstellt"),("🔑","ständig was","sucht"),("🗣️","am Telefon am","lautesten redet"),("🫶","alles","zusammenhält")]
E_=[("💡","leaves all the","lights on"),("🛋️","falls asleep","watching TV"),("🥛","puts back the","empty carton"),("🔑","is always looking","for something"),("🗣️","is the loudest","on the phone"),("🫶","keeps everyone","together")]
frame,_s,N=zeig(E_ if EN else D,T2("DEINER FAMILIE!","YOUR FAMILY!"),(T2("WIE OFT WURDE AUF","HOW OFTEN DID THEY"),T2("DICH GEZEIGT?","POINT AT YOU?"),(("0",T2("Engel","Angel")),("1–2",T2("Ganz normal","Totally normal")),("3–4",T2("Verdächtig","Suspicious")),("5–6",T2("Alles du!","It's all you!"))),T2("Schick's in die Familiengruppe!","Send it to the family chat!")),.02)
def sound(): _s('zeig2')
