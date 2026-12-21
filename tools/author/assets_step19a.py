import unreal as u,os
# Decalque de fuite : textures Leak_01 + materiau M_Leak01 (domaine decalque, translucide, opacite = alpha de l'albedo)
A=u.EditorAssetLibrary;ml=u.MaterialEditingLibrary
SRC=r'C:\Users\6336749\AppData\Local\Temp\claude\s\989928659147\scratchpad\assets\leak'
DEST='/Game/LOCKDOWN/Environment/Decals'
for n in ('Leak_01_Albedo','Leak_01_Normal','Leak_01_Roughness'):
    t=u.AssetImportTask();t.set_editor_property('filename',SRC+'\\'+n+'.png');t.set_editor_property('destination_path',DEST)
    t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True)
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
nm=u.load_asset(DEST+'/Leak_01_Normal');nm.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP);nm.set_editor_property('srgb',False);A.save_loaded_asset(nm)
rg=u.load_asset(DEST+'/Leak_01_Roughness');rg.set_editor_property('srgb',False);A.save_loaded_asset(rg)
p=DEST+'/M_Leak01'
if A.does_asset_exist(p):A.delete_asset(p)
m=u.AssetToolsHelpers.get_asset_tools().create_asset('M_Leak01',DEST,u.Material,u.MaterialFactoryNew())
m.set_editor_property('material_domain',u.MaterialDomain.MD_DEFERRED_DECAL);m.set_editor_property('blend_mode',u.BlendMode.BLEND_TRANSLUCENT)
def ts(tex,y,samp=None):
    e=ml.create_material_expression(m,u.MaterialExpressionTextureSample,-600,y);e.set_editor_property('texture',u.load_asset(DEST+'/'+tex))
    if samp:e.set_editor_property('sampler_type',samp)
    return e
a=ts('Leak_01_Albedo',0);ml.connect_material_property(a,'RGB',u.MaterialProperty.MP_BASE_COLOR);ml.connect_material_property(a,'A',u.MaterialProperty.MP_OPACITY)
n=ts('Leak_01_Normal',250,u.MaterialSamplerType.SAMPLERTYPE_NORMAL);ml.connect_material_property(n,'RGB',u.MaterialProperty.MP_NORMAL)
r=ts('Leak_01_Roughness',500,u.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR);ml.connect_material_property(r,'R',u.MaterialProperty.MP_ROUGHNESS)
ml.recompile_material(m);A.save_loaded_asset(m,False);print('LK step19a OK',m.get_editor_property('material_domain'))
u.SystemLibrary.quit_editor()
