# Lecture seule : acteurs au sud et à l'ouest de B1 dans la nuit.
import unreal as u
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
mn = [1e9] * 3
for a in actors.get_all_level_actors():
    o, e = a.get_actor_bounds(False)
    c = a.get_class().get_name()
    mesh = ''
    if isinstance(a, u.StaticMeshActor) and a.static_mesh_component.static_mesh:
        mesh = a.static_mesh_component.static_mesh.get_name()
    near = (o.y - e.y < 60 and o.x - e.x < 1150) or c in ('PlayerStart', 'PostProcessVolume', 'SkyLight', 'DirectionalLight', 'ExponentialHeightFog') or 'FPPawn' in c
    if near:
        print('LK %s|%s|%s|o %d %d %d|e %d %d %d' % (a.get_actor_label(), c.replace('_C', ''), mesh, o.x, o.y, o.z, e.x, e.y, e.z))
p = [a for a in actors.get_all_level_actors() if 'FPPawn' in a.get_class().get_name()]
for a in p:
    print('LK PAWN', a.get_actor_location(), a.get_actor_rotation())
u.SystemLibrary.quit_editor()
