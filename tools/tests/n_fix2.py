import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro');ch=u.find_object(w,'WidgetTree.Body0')
t=str(ch.get_text());print('LK before',t)
ch.set_text("Visez un levier : E verrouille sa porte 25 s et coûte 10 d'énergie. L'infection part de B2 : fermez d'abord B2-B3 et B1-B5.")
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False)
print('LK after',str(u.find_object(w,'WidgetTree.Body0').get_text()));u.SystemLibrary.quit_editor()
