import unreal as u
l=u.get_editor_subsystem(u.LevelEditorSubsystem);assert l.load_level('/Game/Maps/L_Night1_3D')
cls=u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C')
for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors():
    if a.get_class()==cls or a.get_class().get_name()=='BP_DoorLever_C':
        old=str(a.get_editor_property('DoorName'));new=old.replace('\u2194','-').replace('\u2013','-').replace(' ','');new=new.replace('-',' - ')
        a.set_editor_property('DoorName',new);print('LK name',a.get_actor_label(),old,'->',new)
l.save_current_level();print('LK saved')
u.SystemLibrary.quit_editor()
