import unreal as u
t=u.AssetImportTask();t.set_editor_property('filename',r'C:\Users\6336749\Desktop\lockdownAssetsFinal\04_Evacuation\hospital_trolley.glb');t.set_editor_property('destination_path','/Game/LOCKDOWN/Environment/Props/HospitalTrolley')
t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
for p in t.get_editor_property('imported_object_paths'):
    a=u.load_asset(p)
    if isinstance(a,u.StaticMesh):
        b=a.get_bounds();print('LK mesh',p,'ext',round(b.box_extent.x,1),round(b.box_extent.y,1),round(b.box_extent.z,1),'org',round(b.origin.x,1),round(b.origin.y,1),round(b.origin.z,1),'tris',a.get_num_triangles(0) if hasattr(a,'get_num_triangles') else '?')
    else:print('LK other',p,a.get_class().get_name())
u.SystemLibrary.quit_editor()
