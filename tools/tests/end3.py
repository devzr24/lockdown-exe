import unreal as u
w=u.load_asset('/Game/UI/WBP_End');tree=u.find_object(w,'WidgetTree')
for n,sz in (('TitleWin',48),('TitleLose',48),('StatsText',20),('CreditsText',12)):
    t=u.find_object(tree,n);f=t.get_editor_property('font');print('LK before',n,f.get_editor_property('size'));f.set_editor_property('size',sz);t.set_font(f)
for n in ('TitleWin','TitleLose','StatsText','CreditsText'):print('LK after',n,u.find_object(tree,n).get_editor_property('font').get_editor_property('size'))
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_End')
u.SystemLibrary.quit_editor()
