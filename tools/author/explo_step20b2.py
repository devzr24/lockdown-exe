import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from wing_rules import *
from ui import widgetmember,ui
from radio import strcall
B=u.BlueprintEditorLibrary
# WBP_Hud.Refresh : invite sous le reticule = GS.FocusPrompt, masquee quand elle est vide (placee en tete de Refresh)
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
assert not any(n.get_node_title()=='Get FocusPrompt' for n in g.list_all_nodes()),'deja applique'
e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
def vis(name,v):return ui(g,'Widget','SetVisibility',widgetmember(g,name),InVisibility=v)
tx=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(tx,'InString',sv(g,'FocusPrompt'))
txt=ui(g,'TextBlock','SetText',widgetmember(g,'FocusPrompt'),InText=src(tx,'ReturnValue'))
b=branch(g,strcall(g,'EqualEqual_StrStr',A=sv(g,'FocusPrompt'),B=''))
v_off=vis('FocusPrompt','Collapsed');v_on=vis('FocusPrompt','Visible')
before(g,first,[txt]);txt.find_then_pin().break_pin_links();link(txt.find_then_pin(),inp(b,'execute'))
link(out(b,'then'),inp(v_off,'execute'));link(out(v_off,'then'),inp(first,'execute'))
link(out(b,'else'),inp(v_on,'execute'));link(out(v_on,'then'),inp(first,'execute'))
layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK step20b2 OK')
u.SystemLibrary.quit_editor()
