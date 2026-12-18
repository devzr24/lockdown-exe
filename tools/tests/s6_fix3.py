import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
F=lambda n:u.find_object(tree,n)
F('RadioPanel').get_editor_property('slot').set_padding(u.Margin(0,0,0,0))
F('RadioHelp').get_editor_property('slot').set_padding(u.Margin(0,4,0,0))
w=F('RadioReadout');f=w.get_editor_property('font');f.set_editor_property('size',24.0);w.set_editor_property('font',f)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
