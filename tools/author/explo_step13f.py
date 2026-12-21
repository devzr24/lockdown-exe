import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
from ui import *
B=u.BlueprintEditorLibrary
# WBP_Hud.Refresh : en Exploration, « n sur 5 sauvés » remplace les lignes G1/G2 ; sinon l'ancien affichage
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
assert not any(n.get_node_title()=='Get ExploActive' for n in g.list_all_nodes()),'deja applique'
tail=entry(g)
while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
def vis(name,v):return ui(g,'Widget','SetVisibility',widgetmember(g,name),InVisibility=v)
cnt=ui(g,'TextBlock','SetText',widgetmember(g,'SavedText'),InText=textint(g,sv(g,'ArrivedCount'),'',' sur 5 sauvés'))
seq(tail,cnt)
b=branch(g,sv(g,'ExploActive'));seq(cnt,b)
go(g,b,[vis('SavedText','Visible'),vis('G1Line','Collapsed'),vis('G2Line','Collapsed')])
go(g,b,[vis('SavedText','Collapsed'),vis('G1Line','Visible'),vis('G2Line','Visible')],'else')
layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK step13f OK')
u.SystemLibrary.quit_editor()
