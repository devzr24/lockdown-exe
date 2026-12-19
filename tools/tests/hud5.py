import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
from ui import *
from morale import get as gget
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree')
root=u.find_object(tree,'Root')
for k,(nm,y) in enumerate((('G1Line',24),('G2Line',54))):
    if u.find_object(tree,nm) is None:
        nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,nm)
        t=u.new_object(u.TextBlock,outer=tree,name=nm);root.add_child(t)
        fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
        base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True))
        f=u.find_object(tree,'ObjectiveText').get_editor_property('font');f.set_editor_property('size',20);t.set_font(f)
        t.set_color_and_opacity(u.SlateColor(u.LinearColor(0.75,1,0.85,1)));t.set_shadow_offset(u.Vector2D(2,2));t.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
        s=t.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(0,0),maximum=u.Vector2D(0,0)));s.set_alignment(u.Vector2D(0,0));s.set_position(u.Vector2D(24,y));s.set_auto_size(True)
        t.set_text('')
assert B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK widgets')
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
tail=entry(g)
while tail.find_then_pin().list_connected_pins():tail=tail.find_then_pin().list_connected_pins()[0].get_owning_node()
def line(tag,gid,widget):
    d=gget(g,gid)
    def st(k):return calc(g,'EqualEqual_ByteByte',A=d['Status'],B=str(k))
    waits=calc(g,'SelectString',A='Attend un ordre',B='Attend · B4 fermée',bPickA=calc(g,'GreaterEqual_ByteByte',A=sv(g,'Phase'),B='2'))
    lbl=calc(g,'SelectString',A='Contact perdu',B=calc(g,'SelectString',A='À B4 · arrivée confirmée',B=calc(g,'SelectString',A='En route vers B4',B=waits,bPickA=st(1)),bPickA=st(3)),bPickA=st(2))
    n=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');val(n,'Prefix',tag+' · ');val(n,'Suffix',' pers. · ');put(n,'InInt',d['Size'])
    cat=call(g,'/Script/Engine.KismetStringLibrary:Concat_StrStr');put(cat,'A',src(n,'ReturnValue'));put(cat,'B',lbl)
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',src(cat,'ReturnValue'))
    return ui(g,'TextBlock','SetText',widgetmember(g,widget),InText=src(t,'ReturnValue'))
a=line('G1','G1','G1Line');b=line('G2','G2','G2Line')
seq(tail,a);seq(a,b);layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK hud5 done')
u.SystemLibrary.quit_editor()
