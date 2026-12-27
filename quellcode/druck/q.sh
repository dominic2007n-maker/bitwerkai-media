cd /home/claude/druck; w(){ for n in $*; do while ! grep -q "FERTIG $n" m.log; do sleep 5; done; done; }
w leuchtturm; bash job.sh en r_leuchtturm print_01
w burg rakete torii mond; bash job.sh en x_1 stop_print_1; bash job.sh en r_rakete print_02; bash job.sh en r_burg print_03
w saturn; bash job.sh en x_3 stop_print_3; bash job.sh en r_saturn print_04; bash job.sh en r_torii print_05
w huette pilzhaus; bash job.sh en x_2 stop_print_2; bash job.sh en r_mond print_06; bash job.sh en r_pilzhaus print_07; bash job.sh en r_huette print_08
cd /home/claude/spiel; export BW_MARKE=sw; for p in satisfying3d:pause_satisfying bau3d:pause_crane auto3d_parken:pause_parking kueche3d:pause_burger cartoon_werkstatt:pause_workshop; do bash job_sw.sh en ${p%%:*} sw_${p##*:}; done
echo ALLES_FERTIG
