import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
# WBP_Hud : widget EnergyText (réserve d'énergie), haut droite sous le compteur, masque par defaut
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'Root')
nm='FocusPrompt'
assert u.find_object(tree,nm) is None
nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,nm)
t=u.new_object(u.TextBlock,outer=tree,name=nm);root.add_child(t)
fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True))
f=u.find_object(tree,'G1Line').get_editor_property('font');t.set_font(f)
t.set_color_and_opacity(u.SlateColor(u.LinearColor(1,1,1,1)));t.set_shadow_offset(u.Vector2D(2,2));t.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
t.set_editor_property('justification',u.TextJustify.CENTER)
s=t.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,.5),maximum=u.Vector2D(.5,.5)));s.set_alignment(u.Vector2D(.5,0));s.set_position(u.Vector2D(0,44));s.set_auto_size(False);s.set_size(u.Vector2D(700,30))
t.set_text('');t.set_visibility(u.SlateVisibility.COLLAPSED)
assert B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK step20b1 OK')
u.SystemLibrary.quit_editor()
