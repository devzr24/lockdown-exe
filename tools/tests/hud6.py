import unreal as u
w=u.load_asset('/Game/UI/WBP_Hud')
for n,y in (('G1Line',-124),('G2Line',-96)):
    s=u.find_object(w,'WidgetTree.'+n).slot
    s.set_anchors(u.Anchors(minimum=u.Vector2D(0,1),maximum=u.Vector2D(0,1)));s.set_alignment(u.Vector2D(0,1));s.set_position(u.Vector2D(24,y))
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False);print('LK hud6 done')
u.SystemLibrary.quit_editor()
