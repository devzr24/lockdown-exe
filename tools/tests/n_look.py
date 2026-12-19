import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
def d(a):
    l=a.get_actor_location();r=a.get_actor_rotation();s=a.get_actor_scale3d()
    m=''
    try:
        c=a.get_components_by_class(u.StaticMeshComponent)
        if c and c[0].static_mesh:m=c[0].static_mesh.get_name()
    except Exception:pass
    return '%s|%s|%s|(%d,%d,%d) yaw%d sc(%.1f,%.1f,%.1f)'%(a.get_actor_label(),a.get_class().get_name(),m,l.x,l.y,l.z,r.yaw,s.x,s.y,s.z)
import os
box=os.environ.get('BOX','900,300,1400,900').split(',');x0,y0,x1,y1=map(float,box)
for a in eas.get_all_level_actors():
    l=a.get_actor_location()
    if x0<=l.x<=x1 and y0<=l.y<=y1:print('LK',d(a))
u.SystemLibrary.quit_editor()
