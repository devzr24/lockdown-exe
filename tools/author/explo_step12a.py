import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
n=0
for a in ea.get_all_level_actors():
    l=a.get_actor_label()
    t={'EcranMural':'MurEcran','AideMurale':'MurAide'}.get(l)
    if t:
        a.tags=[u.Name(t)];n+=1;print('LK tag',l,t)
assert n==2
ls.save_current_level();print('LK step12a OK')
u.SystemLibrary.quit_editor()
