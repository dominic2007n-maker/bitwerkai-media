# job.sh SPRACHE MODUL ZIELNAME [Tonquelle]
L=$1; M=$2; O=$3; A=$4; R=/home/claude/bitwerkai-media; export BW_LANG=$L; S=$M; [ $L = en ] && S=${M}_en
if [ -z "$A" ]; then A=$M.wav; [ -f $A ] || python3 -c "import sys;sys.path[:0]=['/home/claude/spiel','/home/claude/stopp'];import $M;$M.sound()"; fi
python3 run.py $M r 0 2 >lg_$S 2>&1 & X=$!; python3 run.py $M r 1 2 >>lg_$S 2>&1 & Y=$!; wait $X; wait $Y
printf "file ${S}0.mp4\nfile ${S}1.mp4\n">l_$S.txt; mkdir -p fertig_sw/$L
if [[ $A == *.mp4 ]]; then C="-c:a copy"; else C="-af aresample=192000,alimiter=limit=0.75:level=false:attack=2:release=40,aresample=48000 -c:a aac -b:a 192k"; fi
ffmpeg -y -loglevel error -f concat -safe 0 -i l_$S.txt -i $A -map 0:v -map 1:a -c:v copy $C -movflags +faststart fertig_sw/$L/$O.mp4
F=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 fertig_sw/$L/$O.mp4); N=$(python3 -c "import sys;sys.path[:0]=['/home/claude/spiel','/home/claude/stopp'];import $M;print($M.N)" | tail -1)
[ "$F" = "$N" ] && cp fertig_sw/$L/$O.mp4 $R/schichtwerk/ && rm -f ${S}0.mp4 ${S}1.mp4; echo "$(date +%H:%M) $L $O $F/$N $(grep -hE 'Error|FEHLT' lg_$S | sort -u | tr '\n' ' ')"
