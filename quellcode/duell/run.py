import sys; sys.path[:0]=['/home/claude/duell','/home/claude/satis','/home/claude/spiel','/home/claude/stopp']
import sys,importlib,subprocess,os,cv2
from core import W,H,FPS
m=importlib.import_module(sys.argv[1]); nm=sys.argv[1]+("_en" if os.environ.get("BW_LANG")=="en" else "")
if sys.argv[2]=="s":
    L=[cv2.resize(m.frame(round(float(x)*FPS)),(324,576),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(",")]; n=8
    while len(L)%n: L.append(L[-1]*0)
    cv2.imwrite(f"{nm}.png",cv2.vconcat([cv2.hconcat(L[i:i+n]) for i in range(0,len(L),n)]))
elif sys.argv[2]=="r":
    i,k=int(sys.argv[3]),int(sys.argv[4]); N=m.N; a,b=N*i//k,N*(i+1)//k; p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-vf","scale=out_color_matrix=bt709","-c:v","libx264","-crf","18","-preset","fast","-maxrate","22M","-bufsize","30M","-g","60","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f"{nm}{i}.mp4"],stdin=subprocess.PIPE)
    for g in range(a,b): p.stdin.write(cv2.cvtColor(m.frame(g),cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait()==0

import tr
if tr.MISS: print("FEHLT:",sorted(tr.MISS))
