# Import de l'auvent « Corrugated Metal Shelter » (reisskerr, CC BY 4.0) et de ses textures, rien d'autre.
import unreal as u
DEST = '/Game/LOCKDOWN/Environment/Exterior/Shelter'
t = u.AssetImportTask()
for k, v in (('filename', r'C:\Users\6336749\Desktop\assets\corrugated_metal_shelter.glb'), ('destination_path', DEST),
             ('automated', True), ('save', True), ('replace_existing', True)):
    t.set_editor_property(k, v)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
n = 0
for p in u.EditorAssetLibrary.list_assets(DEST, True, False):
    a = u.load_asset(p)
    if isinstance(a, u.StaticMesh):
        n += 1
        b = a.get_bounds()
        print('LK mesh', p, 'ext', b.box_extent.to_tuple(), 'org', b.origin.to_tuple(), 'tris', a.get_num_triangles(0), 'mats', len(a.static_materials))
    else:
        print('LK asset', p, a.get_class().get_name())
print('LK PASS' if n == 1 else 'LK FAIL', n)
u.SystemLibrary.quit_editor()
