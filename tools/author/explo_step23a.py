import unreal as u
B=u.BlueprintEditorLibrary
# WBP_Hud : marges de la fiche B3 (40 px lateral / 32 px haut a 720p, echelle DPI par defaut 0,666 -> 60 / 48 en unites UMG)
w=u.load_asset('/Game/UI/WBP_Hud');V=u.Vector2D;w.modify()
def mv(n,x,y):
    t=u.find_object(w,'WidgetTree.'+n);assert t,n
    t.modify();t.slot.modify();t.slot.set_position(V(x,y))
mv('ObjectiveText',60,48)
mv('TimeText',-60,48)
mv('SavedText',-60,90);mv('G1Line',-60,90)
mv('EnergyText',-60,118);mv('G2Line',-60,118)
assert B.compile_blueprint(w);print('LK saved',u.EditorAssetLibrary.save_loaded_asset(w));print('LK step23a OK')
u.SystemLibrary.quit_editor()
