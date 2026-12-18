import unreal as u
a=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Walls/WallAstra_Straight')
print('LK',[ (str(m.get_editor_property('material_slot_name')),m.get_editor_property('material_interface').get_name()) for m in a.get_editor_property('static_materials')])
print('LK',[x.get_name() if x else None for x in [a.get_material(i) for i in range(5)]])
m=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/M_Mega_Trim01');print('LK expr',len(u.MaterialEditingLibrary.get_used_textures(m)) if hasattr(u.MaterialEditingLibrary,'get_used_textures') else '?')
u.SystemLibrary.quit_editor()
