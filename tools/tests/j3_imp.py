import unreal as u,os
D=r'C:\Users\6336749\Desktop\lockdownAssetsRefonte'
FILES=['crt_monitor','display_terminal','old_computer','90s_stylized_office','modular_industrial_electrical_switchboard','sci-fi_walkie-talkie','portable_radio__walkie_talkie_dual_band']
tasks=[]
for n in FILES:
    t=u.AssetImportTask();t.set_editor_property('filename',os.path.join(D,n+'.glb'));t.set_editor_property('destination_path','/Game/J3Tmp/'+n.replace('-','_'))
    t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True);tasks.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
for t in tasks:
    print('LK file',os.path.basename(t.get_editor_property('filename')),len(t.get_editor_property('imported_object_paths')))
    for p in t.get_editor_property('imported_object_paths'):
        a=u.load_asset(p)
        if isinstance(a,u.StaticMesh):
            b=a.get_bounds();print('LK  mesh',p,'ext',round(b.box_extent.x,1),round(b.box_extent.y,1),round(b.box_extent.z,1),'org',round(b.origin.x,1),round(b.origin.y,1),round(b.origin.z,1),'tris',a.get_num_triangles(0),'mats',len(a.static_materials))
        else:print('LK  other',p,a.get_class().get_name())
u.SystemLibrary.quit_editor()
