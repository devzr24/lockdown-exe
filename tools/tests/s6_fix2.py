import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
F=lambda n:u.find_object(tree,n)
def auto(slot):
    s=u.SlateChildSize();s.set_editor_property('size_rule',u.SlateSizeRule.AUTOMATIC);slot.set_editor_property('size',s)
F('RadioPanel').remove_from_parent()
sl=F('Left3D').add_child(F('RadioPanel'));auto(sl);sl.set_padding(u.Margin(0,14,0,0))
sl=F('InboxPanel').get_editor_property('slot');sl.set_padding(u.Margin(0,0,0,0))
w=F('RadioReadout');f=w.get_editor_property('font');f.set_editor_property('size',26.0);w.set_editor_property('font',f)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
