"""Attribue Quinn à une instance de G1 et une instance de G2."""
import unreal as u

level = u.get_editor_subsystem(u.LevelEditorSubsystem)
editor_actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level("/Game/Maps/L_Night1_3D")
survivor_class = u.load_class(None, "/Game/Blueprints/BP_Survivor.BP_Survivor_C")
quinn = u.load_asset("/Game/Characters/Mannequins/Meshes/SKM_Quinn_Simple")
assert isinstance(quinn, u.SkeletalMesh)

for group, count in (("G1", 2), ("G2", 3)):
    actors = sorted(
        (actor for actor in editor_actors.get_all_level_actors()
         if actor.get_class() == survivor_class and actor.get_editor_property("GroupId") == group),
        key=lambda actor: actor.get_actor_label(),
    )
    assert len(actors) == count, (group, len(actors))
    actor = actors[1]
    actor.modify()
    actor.set_editor_property("MeshAsset", quinn)
    print("LK Quinn", group, actor.get_actor_label())

assert level.save_current_level()
print("LK PASS variantes dans G1 et G2")
u.SystemLibrary.quit_editor()
