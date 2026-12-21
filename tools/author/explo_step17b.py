import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from wing_rules import *
from ui import widgetmember,ui,textint
B=u.BlueprintEditorLibrary
# WBP_Hud.Refresh : « RESERVE : n » en haut a droite, visible seulement en Exploration (placé en tete de Refresh)
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
assert not any(n.get_node_title()=='Get Energy' for n in g.list_all_nodes()),'deja applique'
e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
def vis(name,v):return ui(g,'Widget','SetVisibility',widgetmember(g,name),InVisibility=v)
txt=ui(g,'TextBlock','SetText',widgetmember(g,'EnergyText'),InText=textint(g,calc(g,'Round',A=sv(g,'Energy')),'RÉSERVE : ',''))
v=vis('EnergyText','Collapsed')
b=branch(g,sv(g,'ExploActive'))
vis_on=vis('EnergyText','Visible')
before(g,first,[txt]);txt.find_then_pin().break_pin_links();link(txt.find_then_pin(),inp(b,'execute'))
link(out(b,'then'),inp(vis_on,'execute'));link(out(vis_on,'then'),inp(first,'execute'))
link(out(b,'else'),inp(v,'execute'));link(out(v,'then'),inp(first,'execute'))
layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK step17b OK')
u.SystemLibrary.quit_editor()
