import unreal as u
# WBP_Hud : disposition sans chevauchement a 920 px (spec 19, HUD)
#  - objectif : haut gauche, retour a la ligne a 420 px
#  - chrono : haut droite, aligne a droite
#  - lignes G1/G2 : haut droite, sous le chrono (le compteur « n sur 5 » les remplacera dans une etape separee)
#  - sous-titre : bandeau bas centre, 640 px, retour a la ligne
w=u.load_asset('/Game/UI/WBP_Hud')
V2=u.Vector2D
def place(n,anchor,pos,align,size=None,wrap=None,just=None):
    t=u.find_object(w,'WidgetTree.'+n);assert t,n
    s=t.slot
    s.set_anchors(u.Anchors(minimum=V2(*anchor),maximum=V2(*anchor)))
    s.set_position(V2(*pos));s.set_alignment(V2(*align))
    if size:
        s.set_auto_size(False);s.set_size(V2(*size))
    if wrap:
        t.set_editor_property('auto_wrap_text',True);t.set_editor_property('wrap_text_at',wrap)
    if just is not None:
        t.set_editor_property('justification',just)
    print('LK',n,s.get_position(),s.get_alignment())
J=u.TextJustify
place('ObjectiveText',(0,0),(24,24),(0,0),size=(420,64),wrap=420,just=J.LEFT)
place('TimeText',(1,0),(-24,24),(1,0),size=(300,34),just=J.RIGHT)
place('G1Line',(1,0),(-24,66),(1,0),size=(300,26),just=J.RIGHT)
place('G2Line',(1,0),(-24,94),(1,0),size=(300,26),just=J.RIGHT)
place('SubtitleText',(0.5,1),(0,-40),(0.5,1),size=(640,56),wrap=640,just=J.CENTER)
assert u.BlueprintEditorLibrary.compile_blueprint(w) and u.EditorAssetLibrary.save_loaded_asset(w,False)
print('LK step13a OK')
u.SystemLibrary.quit_editor()
