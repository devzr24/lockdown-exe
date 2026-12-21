import unreal as u
# Niveau : le levier B3-B6 s'eloigne de la platine du sas (80 cm -> 260 cm) pour que les invites ne se chevauchent plus
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
a=[x for x in ea.get_all_level_actors() if x.get_actor_label()=='Levier_B3-B6'][0]
l=a.get_actor_location();print('LK avant',l)
a.set_actor_location(u.Vector(2470,l.y,l.z),False,False)
ls.save_current_level();print('LK step17e OK',a.get_actor_location())
u.SystemLibrary.quit_editor()
