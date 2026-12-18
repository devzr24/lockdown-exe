import unreal as u
t=u.AssetImportTask();t.set_editor_property('filename',r'C:\Users\6336749\Desktop\lockdownAssetsFinal\06_Servers\server_rack.glb');t.set_editor_property('destination_path','/Game/LOCKDOWN/Environment/Props/ServerRack')
for k in ('automated','save','replace_existing'):t.set_editor_property(k,True)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
A=u.EditorAssetLibrary
for p in A.list_assets('/Game/LOCKDOWN/Environment/Props/ServerRack',True,False):
    a=u.load_asset(p);print('LK',p,a.get_class().get_name())
    if isinstance(a,u.StaticMesh):
        b=a.get_bounds();print('LK bounds',[round(x,1) for x in (b.origin.x,b.origin.y,b.origin.z,b.box_extent.x,b.box_extent.y,b.box_extent.z)],'mats',a.get_num_sections(0))
u.SystemLibrary.quit_editor()
