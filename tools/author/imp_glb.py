# Import de GLB préparés : FILES=nom,nom  DEST=/Game/...
import unreal as u, os
D=os.environ['DEST'];ts=[]
for n in os.environ['FILES'].split(','):
    t=u.AssetImportTask()
    for k,v in (('filename',os.environ['GLB_DIR']+'/'+n+'.glb'),('destination_path',D),('automated',True),('save',True),('replace_existing',True)):t.set_editor_property(k,v)
    ts.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(ts);k=0
for p in u.EditorAssetLibrary.list_assets(D,True,False):
    a=u.load_asset(p)
    if isinstance(a,u.StaticMesh):
        k+=1;b=a.get_bounding_box();print('LK mesh',p.split('.')[0],[round(x) for x in b.min.to_tuple()],[round(x) for x in b.max.to_tuple()],[s.material_interface.get_name() if s.material_interface else None for s in a.static_materials])
print('LK PASS import' if k>=len(ts) else 'LK FAIL import',k);u.SystemLibrary.quit_editor()
