import unreal as u,os
D=r'C:\Users\6336749\Desktop\lockdownAssetsRefonte'
FILES={'90s_stylized_office':'Office','crt_monitor':'Crt','modular_industrial_electrical_switchboard':'Switchboard','sci-fi_walkie-talkie':'Walkie'}
tasks=[]
for n,d in FILES.items():
    t=u.AssetImportTask();t.set_editor_property('filename',os.path.join(D,n+'.glb'));t.set_editor_property('destination_path','/Game/LOCKDOWN/Environment/Props/'+d)
    t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True);tasks.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
A=u.EditorAssetLibrary
for d in FILES.values():
    for p in A.list_assets('/Game/LOCKDOWN/Environment/Props/'+d,True,False):
        a=u.load_asset(p)
        if isinstance(a,u.StaticMesh):
            b=a.get_bounds();print('LK',p,[round(x,1) for x in (b.origin.x,b.origin.y,b.origin.z,b.box_extent.x,b.box_extent.y,b.box_extent.z)])
u.SystemLibrary.quit_editor()
