# Infectes mobiles, etape 5 : BS_Infecte. Les echantillons poses par script n'etaient pas compiles (segments vides) : le jeu affichait la pose de reference et l'infecte glissait. Recalcul par le moteur, puis controle. Reperage a la lampe : 400 cm. A lancer sur une copie, apres mob_step2. Rejouable.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/LOCKDOWN/Characters/Infectes/BS_Infecte')
fn('Engine',exp('Engine','?ValidateSampleData@UBlendSpace@@'),None,P)(native(b));fn('Engine',exp('Engine','?ResampleData@UBlendSpace@@'),None,P)(native(b));b.modify();assert u.EditorAssetLibrary.save_loaded_asset(b,False);print('LK duree',b.get_play_length())
d=u.get_default_object(gm.generated_class());d.set_editor_property('SpotLampDistance',400.0);assert B.compile_blueprint(gm);save(gm);assert u.get_default_object(gm.generated_class()).get_editor_property('SpotLampDistance')==400
print('LK PASS mob_step5');u.SystemLibrary.quit_editor()
