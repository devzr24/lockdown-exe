import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
F=lambda n:u.find_object(tree,n)
def auto(slot):
    s=u.SlateChildSize();s.set_editor_property('size_rule',u.SlateSizeRule.AUTOMATIC);slot.set_editor_property('size',s)
def fillv(slot):
    s=u.SlateChildSize();s.set_editor_property('value',1.0);s.set_editor_property('size_rule',u.SlateSizeRule.FILL);slot.set_editor_property('size',s)
auto(F('Briefing').get_editor_property('slot'));auto(F('EndingPanel').get_editor_property('slot'));fillv(F('RadioPanel').get_editor_property('slot'))
for n in ('GuideLine0','GuideLine1','GuideLine2','GuideLine3','GuideLine4','GuideCost'):
    w=F(n)
    if w:
        f=w.get_editor_property('font');f.set_editor_property('size',22.0);w.set_editor_property('font',f)
F('MapTitle').set_editor_property('text','PORTES')
t=u.WidgetTransform();t.set_editor_property('scale',u.Vector2D(1.45,1.45));F('MapContents').set_editor_property('render_transform',t)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
