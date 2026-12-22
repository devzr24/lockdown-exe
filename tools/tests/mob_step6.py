# Infectes mobiles, etape 6 : cadence de la marche lente. A 70 cm/s les pieds allaient trois fois trop vite et patinaient ; la cadence est reduite avec la part de marche, sans rien changer en poursuite. A lancer sur une copie, apres mob_step5. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_Infecte');g=graph(b,'Avancer');assert '-0.226' not in[str(p.get_pin_value()) for n in g.list_all_nodes() for p in n.list_input_pins()],'deja applique'
r=next(n for n in g.list_all_nodes() if inp(n,'Rate').is_valid());l=inp(r,'Rate').list_connected_pins()[0].get_owning_node();p=inp(l,'B');o=p.list_connected_pins()[0];p.break_pin_links()
m=calc(g,'FClamp',Value=calc(g,'Divide_DoubleDouble',A=gval(g,'Vit'),B='150'),Min='0',Max='1');k=calc(g,'FMax',A=calc(g,'Lerp',A='-0.226',B='1',Alpha=m),B='0.15')
q=calc(g,'Multiply_DoubleDouble',A=(o.get_owning_node(),str(o.get_pin_name())),B=k);link(out(*q),p);layout(g,entry(g));assert B.compile_blueprint(b);save(b);print('LK PASS mob_step6');u.SystemLibrary.quit_editor()
