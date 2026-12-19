import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D')
for n,t in (('GuideLine5','Le mur se lit seulement : agissez sur les leviers et les talkies.'),):
    o=u.find_object(w,'WidgetTree.'+n)
    print('LK before',n,o.get_editor_property('text') if o else None)
    if o:o.set_text(t)
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False)
print('LK d_guide done')
u.SystemLibrary.quit_editor()
