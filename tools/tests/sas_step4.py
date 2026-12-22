# Invite de paiement, etape 2 : WBP_Hud.Refresh remonte FocusFrame au-dessus des deux plaques et efface l'aide du bas tant que GS.FocusHigh est vrai. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh');assert not any(n.get_node_title()=='Get FocusHigh' for n in g.list_all_nodes()),'deja applique'
e=entry(g);t=e.find_then_pin();z=t.list_connected_pins()[0];t.break_pin_links()
m=call(g,UMG+'Widget:SetRenderTranslation');put(m,'self',widgetmember(g,'FocusFrame'));put(m,'Translation',calc(g,'MakeVector2D',X='0',Y=calc(g,'SelectFloat',A=os.environ.get('DY','-330'),B='0',bPickA=sv(g,'FocusHigh'))))
o=call(g,UMG+'Widget:SetRenderOpacity');put(o,'self',widgetmember(g,'SubtitleFrame'));put(o,'InOpacity',calc(g,'SelectFloat',A='0',B='1',bPickA=sv(g,'FocusHigh')))
go(g,e,[m,o]);link(o.find_then_pin(),z);layout(g,e);assert B.compile_blueprint(w);save(w);print('LK PASS sas_step4');u.SystemLibrary.quit_editor()
