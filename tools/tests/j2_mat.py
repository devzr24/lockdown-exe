import unreal as u
m=u.load_asset('/Game/Characters/Mannequins/Materials/Manny/MI_Manny_01_New')
print('LK parent',m.get_editor_property('parent'))
for f in ('vector_parameter_values','scalar_parameter_values','texture_parameter_values'):
    for v in m.get_editor_property(f):print('LK',f,v.get_editor_property('parameter_info').get_editor_property('name'),v.get_editor_property('parameter_value') if f!='texture_parameter_values' else v.get_editor_property('parameter_value').get_name())
pm=u.load_asset('/Game/Characters/Mannequins/Materials/M_Mannequin')
ml=u.MaterialEditingLibrary
print('LK params',[str(x) for x in ml.get_vector_parameter_names(pm)],[str(x) for x in ml.get_scalar_parameter_names(pm)])
u.SystemLibrary.quit_editor()
