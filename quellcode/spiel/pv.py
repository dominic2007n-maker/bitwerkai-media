import sys; sys.path[:0]=["/home/claude/spiel","/home/claude/stopp"]
import importlib,cv2; from spiel import SP
R=[]
for n in sys.argv[2:]:
    m=importlib.import_module(n); T=0;L=[]
    for s,p in zip(m.SZ,SP):
        h=round(s.vor/p*60)/60; L+=[T+h+o for o in (-h*.6,-h*.2,0,s.post*.62)]; T+=h+s.post
    I=[cv2.resize(m.frame(round(x*60)),(324,576),interpolation=cv2.INTER_AREA) for x in L]; R+=[cv2.hconcat(I[:8]),cv2.hconcat(I[8:])]
cv2.imwrite(sys.argv[1],cv2.vconcat(R))
