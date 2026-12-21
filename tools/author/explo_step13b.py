import unreal as u
# Platines d'ordre G1/G2 : remontees a hauteur de regard (spec 19). Le texte passe de 88 cm a 143 cm environ.
Z=170.0
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
n=0
for a in ea.get_all_level_actors():
    if a.get_actor_label() in ('Ordre_G1_B3','Ordre_G2_B5'):
        p=a.get_actor_location();print('LK avant',a.get_actor_label(),p.z)
        a.set_actor_location(u.Vector(p.x,p.y,Z),False,False);n+=1
assert n==2
ls.save_current_level();print('LK step13b OK')
u.SystemLibrary.quit_editor()
