import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
path='/Game/UI/WBP_Hud'
if not u.EditorAssetLibrary.does_asset_exist(path):
    f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
    w=u.AssetToolsHelpers.get_asset_tools().create_asset('WBP_Hud','/Game/UI',u.WidgetBlueprint,f)
else:w=u.load_asset(path)
print('LK created',w)
tree=u.find_object(w,'WidgetTree')
if tree is None:
    tree=u.new_object(u.WidgetTree,outer=w,name='WidgetTree');u.get_default_object(u.SystemLibrary).call_method('SetObjectPropertyByName',(w,'WidgetTree',tree))
print('LK tree',tree)
def register(n):
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,n)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
def wid(cls,n,parent=None,var=False):
    v=u.new_object(cls,outer=tree,name=n)
    if parent is None:u.get_default_object(u.SystemLibrary).call_method('SetObjectPropertyByName',(tree,'RootWidget',v))
    else:parent.add_child(v)
    if var:
        register(n);u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
    return v
font=u.find_object(u.load_asset('/Game/UI/WBP_Main3D'),'WidgetTree.EnergyHint').get_editor_property('font')
root=wid(u.CanvasPanel,'Root')
def text(n,txt,size,anchor,pos,align,col):
    t=wid(u.TextBlock,n,root,True);f=u.SlateFontInfo();f=font;t.set_font(f)
    t.set_text(txt);t.set_color_and_opacity(u.SlateColor(u.LinearColor(*col)))
    t.set_shadow_offset(u.Vector2D(2,2));t.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
    s=t.slot;s.set_anchors(anchor);s.set_position(u.Vector2D(*pos));s.set_alignment(u.Vector2D(*align));s.set_auto_size(True)
    return t
text('ObjectiveText','',22,u.Anchors(minimum=u.Vector2D(.5,0),maximum=u.Vector2D(.5,0)),(0,36),(0.5,0),(1,0.9,0.5,1))
text('TimeText','',20,u.Anchors(minimum=u.Vector2D(1,0),maximum=u.Vector2D(1,0)),(-36,24),(1,0),(0.45,1,0.7,1))
text('ChoiceText','',22,u.Anchors(minimum=u.Vector2D(.5,.18),maximum=u.Vector2D(.5,.18)),(0,0),(0.5,0),(1,0.6,0.4,1))
B.compile_blueprint(w);u.EditorAssetLibrary.save_asset(path)
print('LK hud1 done',[x.get_name() for x in tree.get_all_widgets()] if hasattr(tree,'get_all_widgets') else '')
u.SystemLibrary.quit_editor()
