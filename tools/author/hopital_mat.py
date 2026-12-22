# Instance blanc / vert du mur peint du couloir d'hopital (l'original est jaune).
import unreal as u
M=u.MaterialEditingLibrary;D='/Game/LOCKDOWN/Environment/Hospital';N='MI_Hopital_Mur'
if not u.EditorAssetLibrary.does_asset_exist(D+'/'+N):u.AssetToolsHelpers.get_asset_tools().create_asset(N,D,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
i=u.load_asset(D+'/'+N);M.set_material_instance_parent(i,u.load_asset('/Game/HospitalCorridor/Materials/Envionment/MI_WallPainted_01'))
for k in ('Color','Tint Blue'):M.set_material_instance_vector_parameter_value(i,k,u.LinearColor(.20,.31,.25,1))
M.update_material_instance(i);assert u.EditorAssetLibrary.save_loaded_asset(i,False);print('LK PASS hopital_mat',M.get_material_instance_vector_parameter_value(i,'Color'));u.SystemLibrary.quit_editor()
