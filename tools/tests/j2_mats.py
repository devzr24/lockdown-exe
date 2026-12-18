import unreal as u
A=u.EditorAssetLibrary;ml=u.MaterialEditingLibrary
par=u.load_asset('/Game/Characters/Mannequins/Materials/Manny/MI_Manny_01_New')
for n,c in (('MI_Surv_G1',(0.95,0.38,0.04)),('MI_Surv_G2',(0.10,0.55,0.95)),('MI_Surv_Dead',(0.12,0.02,0.02))):
    p='/Game/LOCKDOWN/Materials/'+n
    if A.does_asset_exist(p):A.delete_asset(p)
    f=u.MaterialInstanceConstantFactoryNew()
    mi=u.AssetToolsHelpers.get_asset_tools().create_asset(n,'/Game/LOCKDOWN/Materials',u.MaterialInstanceConstant,f)
    mi.set_editor_property('parent',par)
    ml.set_material_instance_vector_parameter_value(mi,'Paint Tint',u.LinearColor(*c,1.0))
    ml.update_material_instance(mi);assert A.save_loaded_asset(mi,False);print('LK mat',n)
u.SystemLibrary.quit_editor()
