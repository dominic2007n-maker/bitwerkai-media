for p in berg:1 cancan:2 marsch:3; do bash job.sh de t_${p%%:*} fuss_${p##*:}; done
for p in berg:1 cancan:2 marsch:3; do bash job.sh en t_${p%%:*} feet_${p##*:}; done
echo ALLES_FERTIG
