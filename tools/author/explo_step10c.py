import unreal as u
w=u.load_asset('/Game/UI/WBP_Hud');tree=u.find_object(w,'WidgetTree')
# lignes G1/G2 : colonne gauche a mi-hauteur, hors de la rangee objectif/sous-titre (bas) et du bandeau (78 %)
for nm,y in (('G1Line',-30),('G2Line',2)):
    s=u.find_object(tree,nm).slot
    s.set_anchors(u.Anchors(minimum=u.Vector2D(0,.5),maximum=u.Vector2D(0,.5)));s.set_position(u.Vector2D(24,y));print('LK',nm,s.get_position())
assert u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Hud');print('LK step10c OK');u.SystemLibrary.quit_editor()
