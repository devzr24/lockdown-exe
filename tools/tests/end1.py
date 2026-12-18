import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'ChooseEnding')
ep=[n for n in g.list_all_nodes() if n.get_name()=='K2Node_VariableSet_3'][0]
sel=call(g,'/Script/Engine.KismetMathLibrary:SelectString')
val(sel,'A','SERVEUR SAUVÉ · Les preuves quittent l’aile. La relève prend en charge les survivants à B4. L’aile reste isolée pour l’enquête.')
val(sel,'B','ÉVACUATION · La relève prend en charge les survivants à B4. Vous conservez le serveur et son journal. L’aile reste isolée pour l’enquête.')
put(sel,'bPickA',calc(g,'GreaterEqual_IntInt',A=sv(g,'RelayCount'),B=sv(g,'RequiredSignals')))
t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',src(sel,'ReturnValue'))
put(ep,'Epilogue',src(t,'ReturnValue'))
assert B.compile_blueprint(gm);save(gm);print('LK end1 done')
u.SystemLibrary.quit_editor()
