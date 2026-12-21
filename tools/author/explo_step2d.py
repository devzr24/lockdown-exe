import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
from ui import *
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'Root')
nm='HintBanner'
if u.find_object(tree,nm) is None:
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,nm)
    t=u.new_object(u.TextBlock,outer=tree,name=nm);root.add_child(t)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True))
    f=u.find_object(tree,'ObjectiveText').get_editor_property('font');f.set_editor_property('size',26);t.set_font(f)
    t.set_color_and_opacity(u.SlateColor(u.LinearColor(0.55,1,0.65,1)));t.set_shadow_offset(u.Vector2D(2,2));t.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
    t.set_editor_property('justification',u.TextJustify.CENTER)
    s=t.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,.78),maximum=u.Vector2D(.5,.78)));s.set_alignment(u.Vector2D(.5,0));s.set_position(u.Vector2D(0,0));s.set_auto_size(True)
    t.set_text('')
assert B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK widget HintBanner')
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
tail=entry(g)
while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',sv(g,'HintText'))
st=ui(g,'TextBlock','SetText',widgetmember(g,'HintBanner'),InText=src(t,'ReturnValue'))
seq(tail,st);layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK hud banner done')
u.SystemLibrary.quit_editor()
