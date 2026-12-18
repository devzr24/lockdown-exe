import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro');cdo=u.get_default_object(w.generated_class())
for n in ('is_focusable','b_is_focusable','bIsFocusable'):
    try:print('LK before',n,cdo.get_editor_property(n));cdo.set_editor_property(n,True);print('LK set',n,cdo.get_editor_property(n));break
    except Exception as ex:print('LK no',n)
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_loaded_asset(w,False)
u.SystemLibrary.quit_editor()
