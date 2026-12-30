for n in sand steine sortieren labyrinth doppel; do bash job.sh de g_$n satisfying_$n; done
for p in sand:sand steine:bricks sortieren:sorting labyrinth:maze doppel:doubling; do n=${p%%:*}; bash job.sh en g_$n satisfying_${p##*:}; done
echo ALLES_FERTIG
