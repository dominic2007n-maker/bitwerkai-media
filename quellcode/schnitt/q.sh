i=0
for p in japan:japan fuchs:fox burger:burger aegypten:egypt pinguin:penguin auto:car niederlande:netherlands schneemann:snowman italien:italy frankreich:france; do n=${p%%:*}; e=${p##*:}; i=$((i+1))
bash job.sh de s_$n schnitt_$(printf %02d $i); bash job.sh en s_$n cut_$(printf %02d $i); done
echo ALLES_FERTIG
