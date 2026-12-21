import unreal as u
V=u.Vector
# B6 : remonte la plaque de seuil au-dessus du panneau « Restricted Area » (Z 175 -> 230)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts=list(ea.get_all_level_actors())
pl=[a for a in acts if a.get_actor_label()=='Repere_B6_Plaque']
assert len(pl)==1,len(pl)
pl=pl[0];p=pl.get_actor_location()
assert abs(p.z-175)<1,p
pl.set_actor_location(V(p.x,p.y,230),False,False)
ls.save_current_level();print('LK step22a OK',pl.get_actor_location())
u.SystemLibrary.quit_editor()
