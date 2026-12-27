import os,re,sys,cairocffi as C
EN=os.environ.get("BW_LANG")=="en"; MISS=set(); SHOW=C.Context.show_text
D={ # gemeinsam
"RUNDE":"ROUND","PERFEKT!":"PERFECT!","KNAPP!":"SO CLOSE!","FAST!":"ALMOST!","ZU FRÜH":"TOO EARLY","ZU SPÄT":"TOO LATE","WIE OFT":"HOW MANY","PERFEKT?":"PERFECT?","Reflex-Maschine":"Reflex machine","Richtig stark":"Really strong","Geht noch was":"Not bad","Nochmal von vorn!":"Try again!","Schreib deinen Score!":"Comment your score!","Meine 3D-Druck-Modelle:":"My 3D print models:","Tippe aufs Video zum Pausieren":"Tap the video to pause",
"LEICHT":"EASY","MITTEL":"MEDIUM","SCHWER":"HARD","SEHR SCHWER":"VERY HARD","TURBO":"TURBO","EXTREM":"EXTREME","Es wird von Runde zu Runde schneller!":"It gets faster every round!","Runde 5 ist richtig fies!":"Round 5 is brutal!","Ab jetzt wird's schneller!":"It speeds up from here!","Nur noch eine danach …":"Only one more after this …","Letzte Runde: TURBO!":"Final round: TURBO!",
# Stopp 1
"STOPP das Video,":"STOP the video","bevor dein Handy aufschlägt!":"before your phone hits!","STOPP bei":"STOP at","genau 100 %":"exactly 100%","STOPP, wenn der":"STOP when the","Stecker endlich passt":"plug finally fits","Toast ganz oben ist":"toast is at the top","STOPP um":"STOP at","Punkt Mitternacht":"exactly midnight"}
import tr2; D.update(tr2.D)
def sw(s): return s.translate(str.maketrans(",.",".,"))
def T(s,miss=1):
    if not EN or not s: return s
    if s in D: return D[s]
    m=re.fullmatch(r"RUNDE (\d/\d)",s)
    if m: return "ROUND "+m[1]
    for p,q in tr2.RX:
        if re.fullmatch(p,s): return re.sub(p,q,s)
    if re.fullmatch(r"[+\-−,]?\d[\d.,]*( ?(%|€|g|m|ms|km/h|°C|×|\+))?",s): return sw(s)
    if miss and re.search(r"[A-Za-zäöüß]{2}",s): MISS.add(s)
    return s
if EN: C.Context.show_text=lambda c,s: SHOW(c,sw(s) if s in ",." else s)
