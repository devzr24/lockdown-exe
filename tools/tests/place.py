import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
cls=u.load_class(None,'/Game/Blueprints/BP_DoorLever.BP_DoorLever_C')
for a in ea.get_all_level_actors():
    if a.get_class()==cls:ea.destroy_actor(a)
V=u.Vector
spec=[('b1 b2','B1-B2',1170,420,180),('b1 b5','B1-B5',1130,1130,-135),('b2 b3','B2-B3',2330,420,180),('b3 b4','B3-B4',2800,1170,-90),
('b3 b6','B3-B6',2470,1130,-45),('b4 b5','B4-B5',2470,1650,0),('b5 b6','B5-B6',1270,1650,0)]
for did,nm,x,y,yaw in spec:
    a=ea.spawn_actor_from_class(cls,V(x,y,0));a.set_actor_label('Levier_'+nm)
    a.set_actor_rotation(u.Rotator(0,0,yaw),False)
    a.set_editor_property('DoorId',did);a.set_editor_property('DoorName',nm)
    print('LK lever',a.get_actor_label(),a.get_editor_property('DoorId'),a.get_actor_location())
print('LK saved',ls.save_current_level())
u.SystemLibrary.quit_editor()
