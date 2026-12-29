for p in ringe:rings wachs:grow krieg:colors klang:sync regen:jars pilinie:pi; do n=${p%%:*}; bash job.sh de f_$n satisfying_$n; done
for p in ringe:rings wachs:grow krieg:colors klang:sync regen:jars pilinie:pi; do n=${p%%:*}; bash job.sh en f_$n satisfying_${p##*:}; done
echo ALLES_FERTIG
