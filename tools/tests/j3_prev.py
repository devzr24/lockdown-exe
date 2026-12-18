import unreal as u,os,time,traceback
M=os.environ['MODEL'];SC=float(os.environ.get('SCALE','1'));CAM=[float(x) for x in os.environ.get('CAM','300,-300,200').split(',')];TGT=[float(x) for x in os.environ.get('TGT','0,0,80').split(',')]
OUT='C:/Users/6336749/AppData/Local/Temp/lockdown_s4'
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.new_level('/Game/Maps/J3Scratch')
A=u.EditorAssetLibrary
V=u.Vector
for p in A.list_assets('/Game/J3Tmp/'+M,True,False):
    a=u.load_asset(p)
    if isinstance(a,u.StaticMesh):
        s=ea.spawn_actor_from_class(u.StaticMeshActor,V(0,0,0));s.static_mesh_component.set_static_mesh(a);s.set_actor_scale3d(V(SC,SC,SC))
for loc in ((300,300,400),(-300,-300,400),(0,-400,300)):
    l=ea.spawn_actor_from_class(u.PointLight,V(*loc));l.point_light_component.set_editor_property('intensity',8000.0);l.point_light_component.set_editor_property('attenuation_radius',2000.0)
fl=ea.spawn_actor_from_class(u.StaticMeshActor,V(0,0,-2));fl.static_mesh_component.set_static_mesh(u.load_asset('/Engine/BasicShapes/Cube.Cube'));fl.set_actor_scale3d(V(10,10,0.02))
sc=ea.spawn_actor_from_class(u.SceneCapture2D,V(*CAM))
c=sc.get_component_by_class(u.SceneCaptureComponent2D)
w=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
rt=u.RenderingLibrary.create_render_target2d(w,1280,720,u.TextureRenderTargetFormat.RTF_RGBA8)
sc.set_actor_rotation(u.MathLibrary.find_look_at_rotation(V(*CAM),V(*TGT)),False)
c.set_editor_property('texture_target',rt);c.set_editor_property('capture_source',u.SceneCaptureSource.SCS_FINAL_COLOR_LDR);c.set_editor_property('fov_angle',60.0)
n=[0]
def end():
    u.unregister_slate_post_tick_callback(h);u.EditorPythonScripting.set_keep_python_script_alive(False);u.SystemLibrary.quit_editor()
def tick(dt):
    try:
        n[0]+=1
        if n[0]==30:
            c.capture_scene();u.RenderingLibrary.export_render_target(w,rt,OUT,'prev_'+os.environ.get('TAG',M)+'.png');print('LK shot done');end()
    except Exception:
        print('LK FAIL '+traceback.format_exc().replace('\n',' | '));end()
u.EditorPythonScripting.set_keep_python_script_alive(True)
h=u.register_slate_post_tick_callback(tick)
