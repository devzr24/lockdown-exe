# GM_Lockdown.UpdateFocusPrompt : le panneau d'un groupe dit ou alimenter le sas. Un seul texte change. A lancer sur une copie.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
OLD='Sas hors tension : alimentez-le d’abord';NEW='Sas hors tension : bouton rouge en B3, à droite de la porte B4'
gm=u.load_asset('/Game/Blueprints/GM_Lockdown');g=graph(gm,'UpdateFocusPrompt')
S_=[n for n in g.list_all_nodes() if any(str(p.get_pin_name())=='bPickA' for p in n.list_input_pins())]
pin=S_[0].list_input_pins()[0];get=next(getattr(type(pin),m) for m in('get_pin_default_value','get_default_value','get_pin_value','get_value') if hasattr(pin,m)) if any(hasattr(pin,m) for m in('get_pin_default_value','get_default_value','get_pin_value','get_value')) else None
if not get:print('LK api',[m for m in dir(pin) if not m.startswith('_')]);raise SystemExit
hit=[n for n in S_ for p in n.list_input_pins() if str(p.get_pin_name())=='B' and str(get(p))==OLD]
assert len(hit)==1,len(hit);put(hit[0],'B',NEW)
assert [str(get(p)) for p in hit[0].list_input_pins() if str(p.get_pin_name())=='B']==[NEW]
assert B.compile_blueprint(gm);save(gm);print('LK PASS msg_step1');u.SystemLibrary.quit_editor()
