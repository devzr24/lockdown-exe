import unreal as u
SP=r'C:\Users\6336749\AppData\Local\Temp\claude\s\989928659147\scratchpad\assets'
jobs=[(r'C:\Users\6336749\Desktop\lockdownAssetsFinal\05_Archives\steel_frame_shelves_01\steel_frame_shelves_01_2k.fbx','/Game/LOCKDOWN/Environment/Props/Shelves'),
(SP+r'\cabinet\source\SM_filing_cabinet_2_embedded.fbx','/Game/LOCKDOWN/Environment/Props/FilingCabinet'),
(SP+r'\signs\SF_signs.fbx','/Game/LOCKDOWN/Environment/Props/Signs')]
for f,d in jobs:
    t=u.AssetImportTask();t.set_editor_property('filename',f);t.set_editor_property('destination_path',d)
    t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True)
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
    for p in t.get_editor_property('imported_object_paths'):
        a=u.load_asset(p)
        if isinstance(a,u.StaticMesh):
            b=a.get_bounds();print('LK mesh',p,'ext',round(b.box_extent.x,1),round(b.box_extent.y,1),round(b.box_extent.z,1),'org',round(b.origin.x,1),round(b.origin.y,1),round(b.origin.z,1),'tris',a.get_num_triangles(0),'mats',[str(m.material_slot_name) for m in a.static_materials])
        else:print('LK other',p,a.get_class().get_name())
u.SystemLibrary.quit_editor()
