import unreal as u
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree');F=lambda n:u.find_object(tree,n)
cb=F('DoorB2B3');cap=F('DoorCaption')
print('LK before',cap.get_editor_property('font').get_editor_property('size'),cb.get_editor_property('slot').get_editor_property('padding'),F('ZoneB3').get_editor_property('text'),F('ZoneB2').get_editor_property('text'))
f=cap.get_editor_property('font');f.set_editor_property('size',14.0);cap.set_editor_property('font',f)
cb.get_editor_property('slot').set_editor_property('padding',u.Margin(14,0,14,0))
F('ZoneB3').set_editor_property('text','B3  Escalier');F('ZoneB2').set_editor_property('text','B2  Couloir')
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),u.EditorAssetLibrary.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
