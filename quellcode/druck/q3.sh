while ! grep -q ALLES_FERTIG q2.log; do sleep 4; done
for i in 1 2 3; do bash job.sh en x_$i stop_print_$i; done; echo ENDE
