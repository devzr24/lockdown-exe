import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(w,'WidgetTree')
for n in ('TerminalPanel','RadioHelp'):
    x=u.find_object(tree,n);x.set_editor_property('visibility',u.SlateVisibility.COLLAPSED);print('LK set',n,x.get_editor_property('visibility'))
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Main3D');print('LK saved')
u.SystemLibrary.quit_editor()
