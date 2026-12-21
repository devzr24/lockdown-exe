import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
# Carte du sas (fiche d'integration B3) : pictogramme E importe + widgets CardBg, CardAccent, CardTitle, CardStatus, CardSub, CardTimeLabel, CardTime, CardBar, CardKey, CardHint (masques)
t=u.AssetImportTask();t.set_editor_property('filename',r'C:\Users\6336749\Desktop\lockdown-exe\docs\assets_ui\b3\kenney-key-e.png');t.set_editor_property('destination_path','/Game/LOCKDOWN/UI')
t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
tex=u.load_asset('/Game/LOCKDOWN/UI/kenney-key-e.kenney-key-e');tex.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_EDITOR_ICON);tex.set_editor_property('mip_gen_settings',u.TextureMipGenSettings.TMGS_NO_MIPMAPS);u.EditorAssetLibrary.save_loaded_asset(tex)
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'Root')
assert u.find_object(tree,'CardBg') is None,'deja applique'
def reg(cls,nm):
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,nm)
    o=u.new_object(cls,outer=tree,name=nm);root.add_child(o)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    base.call_method('SetBoolPropertyByName',(o,'bIsVariable',True));return o
def place(o,pos,size):
    s=o.slot;s.set_anchors(u.Anchors(minimum=u.Vector2D(.5,.39),maximum=u.Vector2D(.5,.39)))
    s.set_alignment(u.Vector2D(0,0));s.set_position(u.Vector2D(*pos));s.set_auto_size(False);s.set_size(u.Vector2D(*size))
font=u.find_object(tree,'G1Line').get_editor_property('font')
def text(nm,pos,size,just,col,fs):
    o=reg(u.TextBlock,nm);place(o,pos,size)
    f=u.find_object(tree,'G1Line').get_editor_property('font');f.set_editor_property('size',fs);o.set_font(f)
    o.set_editor_property('justification',just);o.set_color_and_opacity(u.SlateColor(col));o.set_shadow_offset(u.Vector2D(1,1));o.set_shadow_color_and_opacity(u.LinearColor(0,0,0,1))
    o.set_text('');o.set_visibility(u.SlateVisibility.COLLAPSED);return o
def img(nm,pos,size,col,texture=None):
    o=reg(u.Image,nm);place(o,pos,size);o.set_color_and_opacity(col)
    if texture:o.set_brush_from_texture(texture)
    o.set_visibility(u.SlateVisibility.COLLAPSED);return o
L,R,Cn=u.TextJustify.LEFT,u.TextJustify.RIGHT,u.TextJustify.CENTER
amber=u.LinearColor(1,0.81,0.53,1);white=u.LinearColor(0.93,0.96,0.94,1);sec=u.LinearColor(0.67,0.75,0.72,1)
img('CardBg',(-224,0),(448,172),u.LinearColor(0.063,0.098,0.094,0.94))
img('CardAccent',(-224,0),(448,3),amber)
text('CardTitle',(-208,14),(220,34),L,white,26)
text('CardStatus',(0,14),(208,34),R,amber,26)
text('CardSub',(-208,52),(416,26),L,white,18)
text('CardTimeLabel',(-208,92),(220,22),L,sec,15)
text('CardTime',(0,88),(208,28),R,white,22)
bar=reg(u.ProgressBar,'CardBar');place(bar,(-208,120),(416,8));bar.set_percent(0.0);bar.set_fill_color_and_opacity(amber);bar.set_visibility(u.SlateVisibility.COLLAPSED)
img('CardKey',(-208,136),(28,28),u.LinearColor(1,1,1,1),tex)
text('CardHint',(-172,138),(380,26),L,white,17)
assert B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK step21b OK')
u.SystemLibrary.quit_editor()
