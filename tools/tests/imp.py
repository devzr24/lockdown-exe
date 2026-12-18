import unreal as u,os
D=os.path.expandvars(r'%TEMP%\megakit\Modular SciFi MegaKit[Standard]\FBX')
PIECES={'Walls':['WallAstra_Straight','WallAstra_Straight_Window','WallBand_Straight','WallAstra_Corner_Square_Outer','WallAstra_Corner_Square_Inner','TopSimple_Straight','BottomSimple_Straight','TopCables_Straight','WallWindow_Straight'],
'Platforms':['Door_Frame_Square','Door_Frame_SquareTall','Door_Frame_A','Door_Simple','Door_DarkMetal','Platform_Simple','Platform_Metal','Platform_DarkPlates','Platform_Squares'],
'Props':['Prop_Light_Wide','Prop_Light_Small','Prop_Light_Corner','Prop_Vent_Wide','Prop_Crate3','Prop_Barrel_Large','Prop_Computer','Prop_Cable_1','Prop_AccessPoint','Prop_Fan_Small','Prop_ItemHolder']}
tasks=[]
for cat,names in PIECES.items():
    for n in names:
        t=u.AssetImportTask();t.set_editor_property('filename',os.path.join(D,cat,n+'.fbx'));t.set_editor_property('destination_path','/Game/LOCKDOWN/Environment/Megakit/'+cat)
        t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True);tasks.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
for t in tasks:
    for p in t.get_editor_property('imported_object_paths'):
        a=u.load_asset(p)
        if isinstance(a,u.StaticMesh):
            b=a.get_bounds();print('LK mesh',p.split('/')[-1],'ext',round(b.box_extent.x),round(b.box_extent.y),round(b.box_extent.z),'tris',a.get_num_triangles(0) if hasattr(a,'get_num_triangles') else '?','mats',len(a.static_materials))
        else:print('LK other',p)
u.SystemLibrary.quit_editor()
