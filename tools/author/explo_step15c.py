import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from wing_rules import *
from ui import widgetmember,ui,textint
B=u.BlueprintEditorLibrary
# WBP_Hud.Refresh : barre et texte de la commande manuelle, visibles seulement en Exploration et pendant le maintien
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
assert not any(n.get_node_title()=='Get ManualExitRemaining' for n in g.list_all_nodes()),'deja applique'
tail=entry(g)
while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
def vis(name,v):return ui(g,'Widget','SetVisibility',widgetmember(g,name),InVisibility=v)
rem=sv(g,'ManualExitRemaining');tot=calc(g,'FMax',A=sv(g,'ManualExitTotal'),B='1')
pct=calc(g,'Divide_DoubleDouble',A=calc(g,'Subtract_DoubleDouble',A=tot,B=rem),B=tot)
setp=ui(g,'ProgressBar','SetPercent',widgetmember(g,'ManualBar'),InPercent=pct)
txt=ui(g,'TextBlock','SetText',widgetmember(g,'ManualLabel'),InText=textint(g,calc(g,'Round',A=sv(g,'ManualExitRemaining')),'COMMANDE MANUELLE · ',' s'))
seq(tail,setp);seq(setp,txt)
b=branch(g,both(g,sv(g,'ExploActive'),calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')));seq(txt,b)
go(g,b,[vis('ManualBar','Visible'),vis('ManualLabel','Visible')])
go(g,b,[vis('ManualBar','Collapsed'),vis('ManualLabel','Collapsed')],'else')
layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK step15c OK')
u.SystemLibrary.quit_editor()
