import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
font0=u.find_object(u.load_asset('/Game/UI/WBP_Main3D'),'WidgetTree.EnergyHint').get_editor_property('font')
def build(name,title,sub,buttons,dim):
    path='/Game/UI/'+name
    if not u.EditorAssetLibrary.does_asset_exist(path):
        f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
        w=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/UI',u.WidgetBlueprint,f)
    else:w=u.load_asset(path)
    tree=u.find_object(w,'WidgetTree')
    if tree is None:
        tree=u.new_object(u.WidgetTree,outer=w,name='WidgetTree');base.call_method('SetObjectPropertyByName',(w,'WidgetTree',tree))
    def register(n):
        nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,n)
        fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    def wid(cls,n,parent=None,var=False):
        v=u.new_object(cls,outer=tree,name=n)
        if parent is None:base.call_method('SetObjectPropertyByName',(tree,'RootWidget',v))
        else:parent.add_child(v)
        if var:register(n);base.call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
        return v
    def label(n,txt,size,col,parent,var=False):
        t=wid(u.TextBlock,n,parent,var);f=font0;f.set_editor_property('size',size);t.set_font(f);t.set_text(txt)
        t.set_color_and_opacity(u.SlateColor(u.LinearColor(*col)));return t
    root=wid(u.CanvasPanel,'Root')
    bg=wid(u.Border,'Dim',root);bg.set_brush_color(u.LinearColor(0,0,0,dim))
    s=bg.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(0,0),maximum=u.Vector2D(1,1)));s.set_offsets(u.Margin(0,0,0,0))
    box=wid(u.VerticalBox,'Column',root);s=box.slot
    s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,.5),maximum=u.Vector2D(.5,.5)));s.set_alignment(u.Vector2D(.5,.5));s.set_auto_size(True)
    label('Title',title,54,(1,0.85,0.4,1),box)
    if sub:label('Sub',sub,20,(0.6,0.9,0.75,1),box)
    for var,txt in buttons:
        b=wid(u.Button,var,box,True);b.slot.set_padding(u.Margin(0,14,0,0))
        label(var+'Label',txt,28,(1,1,1,1),b,True)
    B.compile_blueprint(w);u.EditorAssetLibrary.save_asset(path);print('LK built',name)
build('WBP_MainMenu','LOCKDOWN.EXE','Une nuit. Deux groupes. Une sortie.',[('PlayButton','JOUER'),('OptionsButton','EFFETS RÉDUITS : NON'),('QuitButton','QUITTER')],1.0)
build('WBP_Pause','PAUSE','',[('ResumeButton','REPRENDRE'),('RestartButton','RECOMMENCER'),('QuitButton','QUITTER')],0.8)
u.SystemLibrary.quit_editor()
