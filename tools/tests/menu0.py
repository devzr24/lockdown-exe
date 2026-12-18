import unreal as u
l=u.get_editor_subsystem(u.LevelEditorSubsystem);l.load_level('/Game/Maps/L_MainMenu')
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():print('LK actor',a.get_actor_label(),a.get_class().get_name())
w=l.get_current_level() if hasattr(l,'get_current_level') else None
print('LK gm',u.GameplayStatics.get_game_mode(u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()))
u.SystemLibrary.quit_editor()
