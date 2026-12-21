"""Importe le maillage Quinn de la galerie Niagara sur le squelette du projet."""
import os
import tempfile
import unreal as u

MANNEQUINS = "/Game/Characters/Mannequins/Meshes/"
SOURCE = "/Game/NiagaraExamples/Gallery/SkeletalMesh/Mannequins/Meshes/SKM_Quinn_Simple"
TARGET = MANNEQUINS + "SKM_Quinn_Simple"

source = u.load_asset(SOURCE)
manny = u.load_asset(MANNEQUINS + "SKM_Manny_Simple")
assert isinstance(source, u.SkeletalMesh) and isinstance(manny, u.SkeletalMesh)
assert not u.EditorAssetLibrary.does_asset_exist(TARGET), TARGET

with tempfile.TemporaryDirectory(prefix="lockdown_quinn_") as folder:
    fbx = os.path.join(folder, "SKM_Quinn_Simple.fbx")
    export = u.AssetExportTask()
    export.object = source
    export.filename = fbx
    export.automated = True
    export.prompt = False
    export.options = u.FbxExportOption()
    assert u.Exporter.run_asset_export_task(export), list(export.errors)

    options = u.FbxImportUI()
    options.set_editor_property("automated_import_should_detect_type", False)
    options.set_editor_property("mesh_type_to_import", u.FBXImportType.FBXIT_SKELETAL_MESH)
    options.set_editor_property("import_animations", False)
    options.set_editor_property("import_materials", False)
    options.set_editor_property("import_textures", False)
    options.set_editor_property("create_physics_asset", False)
    options.set_editor_property("skeleton", manny.get_editor_property("skeleton"))
    options.set_editor_property("physics_asset", manny.get_editor_property("physics_asset"))
    task = u.AssetImportTask()
    task.filename = fbx
    task.destination_path = MANNEQUINS.rstrip("/")
    task.destination_name = "SKM_Quinn_Simple"
    task.automated = True
    task.options = options
    u.SystemLibrary.execute_console_command(None, "Interchange.FeatureFlags.Import.FBX 0")
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([task])

quinn = u.load_asset(TARGET)
assert isinstance(quinn, u.SkeletalMesh), task.get_editor_property("imported_object_paths")
assert quinn.get_editor_property("skeleton") == manny.get_editor_property("skeleton")

# BP_Survivor peint les deux matériaux avec la couleur du groupe en jeu.
# Les matériaux locaux évitent des références de rendu vers la galerie.
slots = list(quinn.get_editor_property("materials"))
local_slots = manny.get_editor_property("materials")
assert len(slots) == len(local_slots) == 2
for index, slot in enumerate(slots):
    slot.set_editor_property("material_interface", local_slots[index].get_editor_property("material_interface"))
quinn.set_editor_property("materials", slots)

assert u.EditorAssetLibrary.save_loaded_asset(quinn, only_if_is_dirty=False), TARGET
print("LK PASS Quinn prête sur le squelette local")
u.SystemLibrary.quit_editor()
