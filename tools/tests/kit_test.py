import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.new_level('/Game/Maps/L_KitTmp')
V=u.Vector
def sm(path,x,y,z,yaw=0,roll=0):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(x,y,z));a.static_mesh_component.set_static_mesh(u.load_asset('/Game/LOCKDOWN/Environment/Megakit/'+path));a.static_mesh_component.set_mobility(u.ComponentMobility.MOVABLE)
    a.set_actor_rotation(u.Rotator(roll,0,yaw),False);return a
sm('Platforms/Platform_Simple',0,0,0);sm('Platforms/Platform_Simple',400,0,0)
sm('Walls/WallAstra_Straight',0,-200,0,0);sm('Walls/TopSimple_Straight',0,-200,0,0)   # test
sm('Walls/WallAstra_Straight',500,0,0,90)
sm('Platforms/Door_Frame_Square',0,600,0,0);sm('Platforms/Door_Simple',0,600,0,0);sm('Platforms/Door_Simple',0,600,0,180)
for x,y,z in ((200,300,400),(200,-300,400)):
    l=ea.spawn_actor_from_class(u.PointLight,V(x,y,z));l.get_component_by_class(u.PointLightComponent).set_editor_property('intensity',8000.0)
d=ea.spawn_actor_from_class(u.DirectionalLight,V(0,0,800));d.set_actor_rotation(u.Rotator(0,-45,30),False)
c=ea.spawn_actor_from_class(u.SceneCapture2D,V(0,0,0));cap=c.get_component_by_class(u.SceneCaptureComponent2D)
rt=u.RenderingLibrary.create_render_target2d(ls.get_world() if hasattr(ls,'get_world') else u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world(),1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
cap.set_editor_property('texture_target',rt);cap.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);cap.set_editor_property('capture_every_frame',False);cap.set_editor_property('fov_angle',80.0)
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
def shot(name,loc,tgt):
    c.set_actor_location_and_rotation(loc,u.MathLibrary.find_look_at_rotation(loc,tgt),False,False);cap.capture_scene();u.RenderingLibrary.export_render_target(w,rt,'C:/Users/6336749/AppData/Local/Temp/lockdown_s4',name+'.png')
st={'t':0}
def tick(dt):
    st['t']+=1;t=st['t']
    try:
        if t==10:shot('kit_a',V(900,-600,250),V(0,0,150))
        if t==20:shot('kit_b',V(-600,-300,250),V(100,0,150))
        if t==30:shot('kit_c',V(900,700,250),V(0,600,200))
        if t==45:print('LK kit done');u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
    except Exception as e:
        import traceback;print('LK FAIL',traceback.format_exc().replace('\n',' | '));u.SystemLibrary.quit_editor()
u.EditorPythonScripting.set_keep_python_script_alive(True)
h=u.register_slate_post_tick_callback(tick)
