# Plan de l'aile, etape 3 : meme sens que le briefing, B6 B5 B4 en haut, B1 B2 B3 en bas. Seules les positions verticales des cases sont echangees. Rejouable. A lancer sur une copie.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
T=Tree('WBP_Hud');V=lambda n,k:T.get('Plan%s%d'%(n,k)).slot
for n in('Zone','Ici','But'):
    ys=sorted({V(n,k).get_offsets().top for k in range(1,7)});assert len(ys)==2,ys
    for k in range(1,7):s=V(n,k);o=s.get_offsets();o.top=ys[0] if k>3 else ys[1];s.set_offsets(o)
    print('LK',n,{k:(V(n,k).get_offsets().left,V(n,k).get_offsets().top) for k in range(1,7)})
T.save();print('LK PASS plan_step3');u.SystemLibrary.quit_editor()
