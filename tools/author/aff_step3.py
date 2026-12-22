# Matériau de lettres sans usure, pour les deux enseignes de porte (le bruit effaçait « SAS B4 · SORTIE »).
import unreal as u
MEL,EAL=u.MaterialEditingLibrary,u.EditorAssetLibrary;n='/Game/LOCKDOWN/Environment/Exterior/Signs/M_ExtPlaqueTexteNet'
if not EAL.does_asset_exist(n):
    m=EAL.duplicate_asset('/Engine/EngineMaterials/DefaultTextMaterialOpaque',n)
    e=MEL.create_material_expression(m,u.MaterialExpressionConstant3Vector,-300,-200);e.set_editor_property('constant',u.LinearColor(.012,.012,.011,1));MEL.connect_material_property(e,'',u.MaterialProperty.MP_BASE_COLOR)
    r=MEL.create_material_expression(m,u.MaterialExpressionConstant,-300,0);r.set_editor_property('r',.62);MEL.connect_material_property(r,'',u.MaterialProperty.MP_ROUGHNESS)
    MEL.recompile_material(m);assert EAL.save_loaded_asset(m)
print('LK PASS aff_step3');u.SystemLibrary.quit_editor()
