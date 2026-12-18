import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree')
if u.find_object(tree,'SubtitleText') is None:
    root=u.find_object(tree,'Root')
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,'SubtitleText')
    t=u.new_object(u.TextBlock,outer=tree,name='SubtitleText');root.add_child(t)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True))
    f=u.find_object(tree,'ObjectiveText').get_editor_property('font');f.set_editor_property('size',20);t.set_font(f)
    t.set_color_and_opacity(u.SlateColor(u.LinearColor(0.75,1,0.85,1)));t.set_shadow_offset(u.Vector2D(2,2));t.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
    s=t.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,1),maximum=u.Vector2D(.5,1)));s.set_alignment(u.Vector2D(.5,1));s.set_position(u.Vector2D(0,-70));s.set_auto_size(True)
    t.set_text('')
B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK sub widget')
# logique
from ui import *
import lib
w=u.load_asset('/Game/UI/WBP_Hud')
g=graph(w,'Refresh')
if not any(n.get_node_title()=='SetText (Text)' and 'Subtitle' in str(n.get_name()) for n in g.list_all_nodes()):
    last=[n for n in g.list_all_nodes() if n.get_node_title()=='SetVisibility' ][-1]
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText') if False else None
    sub=ui(g,'TextBlock','SetText',widgetmember(g,'SubtitleText'),InText=sv(g,'RadioMessage'))
    # inserer apres le dernier noeud de la chaine
    tail=entry(g)
    while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
    seq(tail,sub);layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK hud4 done')
u.SystemLibrary.quit_editor()
