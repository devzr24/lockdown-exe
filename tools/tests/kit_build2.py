import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
print('LK new',ls.new_level('/Game/Maps/L_KitTmp'))
V=u.Vector
def sm(path,x,y,z,yaw=0,roll=0):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(x,y,z));a.static_mesh_component.set_static_mesh(u.load_asset('/Game/LOCKDOWN/Environment/Megakit/'+path));a.static_mesh_component.set_mobility(u.ComponentMobility.MOVABLE)
    a.set_actor_rotation(u.Rotator(roll,0,yaw),False);return a
sm('Platforms/Platform_Simple',0,0,0);sm('Platforms/Platform_Simple',-400,0,0)
sm('Walls/WallAstra_Straight',0,0,0,0);sm('Walls/TopSimple_Straight',0,0,0,0);sm('Walls/WallAstra_Straight',0,400,0,0)
sm('Platforms/Door_Frame_Square',600,-1000,0,0);sm('Platforms/Door_Simple',600,-1000,0,0);sm('Platforms/Door_Simple',600,-1000,0,180)
for x,y,z in ((300,0,400),(-700,0,400),(600,-800,300)):
    l=ea.spawn_actor_from_class(u.PointLight,V(x,y,z));l.get_component_by_class(u.PointLightComponent).set_editor_property('intensity',400.0)
ppv=ea.spawn_actor_from_class(u.PostProcessVolume,V(0,0,150));ppv.set_editor_property('unbound',True);ss=ppv.get_editor_property('settings')
ss.set_editor_property('override_auto_exposure_bias',True);ss.set_editor_property('auto_exposure_bias',-1.0);ss.set_editor_property('override_auto_exposure_min_brightness',True);ss.set_editor_property('auto_exposure_min_brightness',1.0);ss.set_editor_property('override_auto_exposure_max_brightness',True);ss.set_editor_property('auto_exposure_max_brightness',1.0);ppv.set_editor_property('settings',ss)
c=ea.spawn_actor_from_class(u.SceneCapture2D,V(0,0,0))
ea.spawn_actor_from_class(u.PlayerStart,V(-1500,0,100))
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
w.get_world_settings().set_editor_property('default_game_mode',u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C'))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
