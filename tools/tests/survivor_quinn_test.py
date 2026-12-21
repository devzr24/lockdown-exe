"""Vérifie les deux variantes sur les instances et leurs animations dans PIE."""
import time
import traceback
import unreal as u

levels = u.get_editor_subsystem(u.LevelEditorSubsystem)
editor = u.get_editor_subsystem(u.UnrealEditorSubsystem)
survivor_class = u.load_class(None, "/Game/Blueprints/BP_Survivor.BP_Survivor_C")
defaults = u.get_default_object(survivor_class)
assert levels.load_level("/Game/Maps/L_Night1_3D")

start = time.monotonic()
animation_properties = ("IdleAnim", "WalkAnim", "DeathAnim")
groups = {"G1": ["SKM_Manny_Simple", "SKM_Quinn_Simple"],
          "G2": ["SKM_Manny_Simple", "SKM_Manny_Simple", "SKM_Quinn_Simple"]}


def finish():
    levels.editor_request_end_play()
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


def check(world):
    actual = {"G1": [], "G2": []}
    for actor in u.GameplayStatics.get_all_actors_of_class(world, survivor_class):
        group = actor.get_editor_property("GroupId")
        mesh = actor.get_component_by_class(u.SkeletalMeshComponent)
        active = mesh.get_editor_property("skeletal_mesh_asset")
        expected = actor.get_editor_property("MeshAsset")
        assert active == expected, (actor.get_actor_label(), active, expected)
        assert mesh.get_bone_index("pelvis") >= 0
        actual[group].append(active.get_name())
        for name in animation_properties:
            animation = actor.get_editor_property(name)
            assert animation and animation == defaults.get_editor_property(name), (group, name)
            assert animation.get_editor_property("skeleton") == active.get_editor_property("skeleton")
            # Jouer la même séquence sur les deux variantes dans ce test uniquement.
            mesh.play_animation(animation, name != "DeathAnim")
            assert mesh.is_playing(), (group, active.get_name(), name)
        print("LK", group, active.get_name(), "attente/marche/chute jouables")

    assert {group: sorted(names) for group, names in actual.items()} == groups, actual
    print("LK PASS modèles et animations des cinq survivants", actual)


def tick(_delta):
    try:
        if time.monotonic() - start > 45:
            raise RuntimeError("Le monde PIE n'est pas prêt")
        world = editor.get_game_world()
        if not world:
            return
        state = u.GameplayStatics.get_game_state(world)
        if not state or not state.get_editor_property("Ready"):
            return
        check(world)
    except Exception:
        print("LK FAIL", traceback.format_exc())
    finish()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
levels.editor_request_begin_play()
