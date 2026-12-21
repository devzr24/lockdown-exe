import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
# WBP_Hud : barre ManualBar et texte ManualLabel, place fixe au centre (62 % de la hauteur), masques par defaut
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'Root')
assert u.find_object(tree,'ManualBar') is None
def reg(cls,nm):
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,nm)
    t=u.new_object(cls,outer=tree,name=nm);root.add_child(t)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True));return t
def place(t,pos,align,size):
    s=t.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,.62),maximum=u.Vector2D(.5,.62)))
    s.set_alignment(u.Vector2D(*align));s.set_position(u.Vector2D(*pos));s.set_auto_size(False);s.set_size(u.Vector2D(*size))
bar=reg(u.ProgressBar,'ManualBar');place(bar,(0,0),(.5,.5),(320,16))
bar.set_percent(0.0);bar.set_fill_color_and_opacity(u.LinearColor(0.47,0.91,0.66,1));bar.set_visibility(u.SlateVisibility.COLLAPSED)
lab=reg(u.TextBlock,'ManualLabel');place(lab,(0,-14),(.5,1),(320,26))
lab.set_font(u.find_object(tree,'G1Line').get_editor_property('font'));lab.set_editor_property('justification',u.TextJustify.CENTER)
lab.set_color_and_opacity(u.SlateColor(u.LinearColor(0.75,1,0.85,1)));lab.set_shadow_offset(u.Vector2D(2,2));lab.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
lab.set_text('');lab.set_visibility(u.SlateVisibility.COLLAPSED)
assert B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK step15b OK')
u.SystemLibrary.quit_editor()
