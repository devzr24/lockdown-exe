import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import lib,unreal as u
lib.w=u.load_asset('/Game/UI/WBP_Main3D')
from wing_ui import widget,create,text
w=lib.w
def fs(t,sz):
    f=t.get_editor_property('font');f.set_editor_property('size',sz);t.set_font(f)
br=widget('Briefing')
if not widget('GuideLine5'):
    kids=[br.get_child_at(i) for i in range(br.get_children_count())]
    t=text('GuideLine5','Le terminal et les portes fonctionnent après le départ.',br);t.set_auto_wrap_text(True);fs(t,22.0)
    for k in kids:
        br.add_child(k)
        if k.get_name()=='GuideLine4':br.add_child(t)
rc=widget('RadioContents')
if not widget('RadioHelp'):
    h=text('RadioHelp','AIDE\nTerminal (Tab pour écrire) :\n  etat\n  verrouiller B2 et B3\n  deverrouiller B2 et B3\nPortes : cases à gauche.\nRadio : boutons ci-dessus.\nTout fonctionne après le départ.',rc)
    h.set_auto_wrap_text(True);fs(h,22.0);h.get_editor_property('slot').set_editor_property('padding',u.Margin(0,18,0,0))
    h.set_color_and_opacity(widget('GuideLine0').get_editor_property('color_and_opacity'))
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False)
print('LK guide saved',[br.get_child_at(i).get_name() for i in range(br.get_children_count())])
u.SystemLibrary.quit_editor()
