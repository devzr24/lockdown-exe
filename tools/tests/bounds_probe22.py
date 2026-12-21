import unreal as u,os
o=open(os.path.join(os.environ['TEMP'],'bounds22.txt'),'w',encoding='utf-8')
P='/Game/LOCKDOWN/Environment/Props/'
for p in ('Shelves/steel_frame_shelves_01_2k','FilingCabinet/SM_filing_cabinet_2','Signs/pCube1','Signs/pCube1_001'):
    a=u.load_asset(P+p+'.'+p.split('/')[1])
    b=a.get_bounds()
    o.write('%s ext %.1f %.1f %.1f org %.1f %.1f %.1f tris %d mats %s\n'%(p,b.box_extent.x,b.box_extent.y,b.box_extent.z,b.origin.x,b.origin.y,b.origin.z,a.get_num_triangles(0),[(str(m.material_slot_name),m.material_interface.get_name() if m.material_interface else None) for m in a.static_materials]))
o.close();u.SystemLibrary.quit_editor()
