# suite.ps1 : toutes les regressions, 7 instances nullrhi au plus
param([int]$Part=1)
$O=$PSScriptRoot
$J=@{1=@('seq_pro_test.py','seq_pro_test.py C=direct','seq_pro_test.py C=seen','seq_pro_test.py C=walk','court_test.py','seq_epi_test.py C=all','seq_epi_test.py C=g1','seq_epi_test.py C=g2','seq_epi_test.py C=miss','seq_epi_test.py C=cour');
2=@('exit_walk_test.py S=explo','exit_walk_test.py S=night1','explo_test17.py S=explo','explo_test17.py S=night1','explo_test18.py','explo_test20.py','menu25_test.py SC=menu','menu25_test.py SC=night','survivor_quinn_test.py');
3=@('b_test.py SCN=passive','b_test.py SCN=early','b_test.py SCN=early3','b_test.py SCN=early_low','b_test.py SCN=early_g1','b_test.py SCN=choice_sac','b_test.py SCN=choice_timeout','b_test.py SCN=relay');
4=@('end_texts_test.py C=miss','end_texts_test.py C=g1','end_texts_test.py C=g2','end_texts_test.py C=early','end_texts_test.py C=all','end_texts_test.py C=dead','inf_test.py');
5=@('mob_test.py C=marche','mob_test.py C=suite','mob_test.py C=fuite','mob_test.py C=garde','course_test.py C=nuit','course_test.py C=hors','seq_pro_test.py C=walk COURSE=1','att_test.py C=base','att_test.py C=garde','att_test.py C=zero','att_test.py C=zero1','att_test.py C=dist','coeur_test.py','plan_test.py')}[$Part]
& "$O\go.ps1" -Jobs $J -Max 7 -Timeout 110 | ?{$_ -notmatch 'LK ok'}
