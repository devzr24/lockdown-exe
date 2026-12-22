# Zombie, etape 2 : credit CC BY d'Oscar Creativo dans les panneaux Credits du menu et du bilan. A lancer sur une copie. Rejouable.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
for name in('WBP_MainMenu','WBP_End'):
    T=Tree(name);t=T.get('CreditsText');t.set_text(CREDITS_PANEL)
    if name=='WBP_End':val(next(x for x in graph(T.w,'Refresh').list_all_nodes() if x.get_name()=='K2Node_CallFunction_36'),'InText',CREDITS_PANEL)
    T.save();assert 'Oscar Creativo' in str(t.get_text());print('LK credit',name)
print('LK PASS zom_step2');u.SystemLibrary.quit_editor()
