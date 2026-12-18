import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);level.load_level('/Game/Maps/L_Night1_3D')
ea=u.get_editor_subsystem(u.EditorActorSubsystem)
import collections
cnt=collections.Counter()
for a in ea.get_all_level_actors():
    c=a.get_class().get_name();l=a.get_actor_label()
    if l.startswith('K_') or l.startswith('Mur') or l.startswith('Cloison'):cnt[c]+=1;continue
    if 'Door' in c and 'Lever' not in c:continue
    lo=a.get_actor_location();s=a.get_actor_scale3d()
    print('LK',c,'|',l,round(lo.x),round(lo.y),round(lo.z),'yaw',round(a.get_actor_rotation().yaw),'sc',round(s.x,2),round(s.y,2),round(s.z,2))
print('LK counts',dict(cnt))
u.SystemLibrary.quit_editor()
