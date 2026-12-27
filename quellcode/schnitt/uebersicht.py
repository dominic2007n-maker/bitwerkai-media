import sys; sys.path.insert(0,'/home/claude/schnitt'); import schnitt as s,cv2
R=[]
for n in "aegypten niederlande italien frankreich fuchs pinguin burger auto schneemann".split():
    f,_=s.machen(n); R.append(cv2.vconcat([cv2.resize(f(int(t*60)),(270,480),interpolation=cv2.INTER_AREA) for t in (7,s.TC[28]+.1,s.TZ+.7)]))
cv2.imwrite('U.png',cv2.hconcat(R))
