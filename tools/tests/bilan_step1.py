# Bilan plus rapide : GM.SeqArriveSeconds (arrivee dans la cour -> bilan) passe de 6 a 2,5 s. Rien d'autre. A lancer sur une copie. Rejouable.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/GM_Lockdown');d=u.get_default_object(b.generated_class());print('LK avant',d.get_editor_property('SeqArriveSeconds'))
d.set_editor_property('SeqArriveSeconds',2.5);assert B.compile_blueprint(b) is not False;assert u.EditorAssetLibrary.save_loaded_asset(b,False)
v=u.get_default_object(b.generated_class()).get_editor_property('SeqArriveSeconds');print('LK','PASS' if abs(v-2.5)<1e-6 else 'FAIL','bilan_step1',v);u.SystemLibrary.quit_editor()
