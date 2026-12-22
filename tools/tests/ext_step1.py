# Import du décor extérieur du menu (béton, asphalte, grillage, interphone, pluie).
# N'écrit que sous /Game/LOCKDOWN/Environment/Exterior.
import unreal as u, os
S = r'C:\Users\6336749\Desktop\lockdownAssetsFinal\00_Exterior'
DEST = '/Game/LOCKDOWN/Environment/Exterior'


def task(path, sub):
    t = u.AssetImportTask()
    t.set_editor_property('filename', os.path.join(S, path))
    t.set_editor_property('destination_path', DEST + '/' + sub)
    t.set_editor_property('automated', True)
    t.set_editor_property('save', True)
    t.set_editor_property('replace_existing', True)
    return t


files = []
for n in ('asphalt_01', 'concrete_wall_001'):
    for k in ('diff', 'nor_dx', 'rough', 'ao'):
        files.append(('%s/%s_%s_2k.png' % (n, n, k), 'Textures'))
for part, kinds in (('posts', ('diff', 'metal', 'nor_gl', 'rough')), ('wire', ('alpha', 'diff', 'metal', 'nor_gl', 'rough'))):
    for k in kinds:
        files.append(('modular_chainlink_fence/textures/modular_chainlink_fence_%s_%s_2k.png' % (part, k), 'Textures'))
files.append(('rain_overlay.png', 'Textures'))
files.append(('modular_chainlink_fence/modular_chainlink_fence_2k.fbx', 'Fence'))
files.append(('eltis_intercom_-_processed_scan.glb', 'Intercom'))

tasks = [task(p, sub) for p, sub in files]
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)

for t in tasks:
    name = os.path.basename(t.get_editor_property('filename'))
    paths = t.get_editor_property('imported_object_paths')
    print('LK file', name, len(paths))
    for p in paths:
        a = u.load_asset(p)
        if isinstance(a, u.StaticMesh):
            b = a.get_bounds()
            print('LK  mesh', p, 'ext', round(b.box_extent.x, 1), round(b.box_extent.y, 1), round(b.box_extent.z, 1),
                  'org', round(b.origin.x, 1), round(b.origin.y, 1), round(b.origin.z, 1),
                  'tris', a.get_num_triangles(0), 'mats', len(a.static_materials))
        elif isinstance(a, u.Texture2D):
            normal = '_nor_' in name
            data = any(k in name for k in ('_rough_', '_ao_', '_metal_', '_alpha_'))
            if normal:
                a.set_editor_property('compression_settings', u.TextureCompressionSettings.TC_NORMALMAP)
                a.set_editor_property('srgb', False)
                a.set_editor_property('flip_green_channel', '_nor_gl_' in name)
            elif data:
                a.set_editor_property('compression_settings', u.TextureCompressionSettings.TC_MASKS)
                a.set_editor_property('srgb', False)
            u.EditorAssetLibrary.save_loaded_asset(a)
        else:
            print('LK  other', p, a.get_class().get_name() if a else None)
print('LK PASS')
u.SystemLibrary.quit_editor()
