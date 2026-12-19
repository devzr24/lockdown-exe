import unreal as u
w=u.load_asset('/Game/UI/WBP_Hud')
def mv(n,anchor,pos,align):
    t=u.find_object(w,'WidgetTree.'+n);s=t.slot
    print('LK before',n,s.get_position(),s.get_alignment())
    s.set_anchors(u.Anchors(minimum=u.Vector2D(*anchor),maximum=u.Vector2D(*anchor)));s.set_position(u.Vector2D(*pos));s.set_alignment(u.Vector2D(*align))
mv('ObjectiveText',(.5,1),(0,-112),(.5,1))
mv('TimeText',(1,1),(-36,-24),(1,1))
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False)
for n in ('ObjectiveText','TimeText'):
    s=u.find_object(w,'WidgetTree.'+n).slot;print('LK after',n,s.get_position(),s.get_alignment())
u.SystemLibrary.quit_editor()
