import unreal as u,os
A=u.EditorAssetLibrary;ml=u.MaterialEditingLibrary
TD=os.path.expandvars(r'%TEMP%\megakit\Modular SciFi MegaKit[Standard]\Textures')
DEST='/Game/LOCKDOWN/Environment/Megakit/Textures'
NEED=['T_PaddedWall_BaseColor','T_PaddedWall_Normal','T_PaddedWall_ORM','T_PaddingWall_Emissive','T_Trim_01_BaseColor','T_Trim_01_Normal','T_Trim_01_ORM','T_Trim_01_Emissive','T_Trim_02_BaseColor','T_Trim_02_Normal','T_Trim_02_ORM','T_Trim_03_BaseColor','T_Trim_03_Normal','T_Trim_03_ORM']
tasks=[]
for n in NEED:
    t=u.AssetImportTask();t.set_editor_property('filename',os.path.join(TD,n+'.png'));t.set_editor_property('destination_path',DEST);t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True);tasks.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
for n in NEED:
    tx=u.load_asset(DEST+'/'+n)
    if '_Normal' in n:tx.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP);tx.set_editor_property('srgb',False)
    if '_ORM' in n:tx.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_MASKS);tx.set_editor_property('srgb',False)
    A.save_loaded_asset(tx)
def master(name,base,norm,orm,emi=None,emi_mul=2.0,tint=None):
    p='/Game/LOCKDOWN/Environment/Megakit/'+name
    if A.does_asset_exist(p):A.delete_asset(p)
    m=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/LOCKDOWN/Environment/Megakit',u.Material,u.MaterialFactoryNew())
    def ts(tex,y,sampler=None):
        e=ml.create_material_expression(m,u.MaterialExpressionTextureSample,-600,y);e.set_editor_property('texture',u.load_asset(DEST+'/'+tex))
        if sampler:e.set_editor_property('sampler_type',sampler)
        return e
    b=ts(base,0);ml.connect_material_property(b,'RGB',u.MaterialProperty.MP_BASE_COLOR)
    n=ts(norm,250,u.MaterialSamplerType.SAMPLERTYPE_NORMAL);ml.connect_material_property(n,'RGB',u.MaterialProperty.MP_NORMAL)
    o=ts(orm,500,u.MaterialSamplerType.SAMPLERTYPE_MASKS)
    ml.connect_material_property(o,'R',u.MaterialProperty.MP_AMBIENT_OCCLUSION);ml.connect_material_property(o,'G',u.MaterialProperty.MP_ROUGHNESS);ml.connect_material_property(o,'B',u.MaterialProperty.MP_METALLIC)
    if emi:
        e=ts(emi,750);mul=ml.create_material_expression(m,u.MaterialExpressionMultiply,-300,750);k=ml.create_material_expression(m,u.MaterialExpressionConstant,-450,900);k.set_editor_property('r',emi_mul)
        ml.connect_material_expressions(e,'RGB',mul,'A');ml.connect_material_expressions(k,'',mul,'B');ml.connect_material_property(mul,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
    ml.recompile_material(m);A.save_loaded_asset(m,False);return m
master('M_Mega_Padded','T_PaddedWall_BaseColor','T_PaddedWall_Normal','T_PaddedWall_ORM','T_PaddingWall_Emissive')
master('M_Mega_Trim01','T_Trim_01_BaseColor','T_Trim_01_Normal','T_Trim_01_ORM','T_Trim_01_Emissive')
master('M_Mega_Trim02','T_Trim_02_BaseColor','T_Trim_02_Normal','T_Trim_02_ORM')
master('M_Mega_Trim03','T_Trim_03_BaseColor','T_Trim_03_Normal','T_Trim_03_ORM')
def flat(name,col,emi=0.0,opac=None):
    p='/Game/LOCKDOWN/Environment/Megakit/'+name
    if A.does_asset_exist(p):A.delete_asset(p)
    m=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/LOCKDOWN/Environment/Megakit',u.Material,u.MaterialFactoryNew())
    c=ml.create_material_expression(m,u.MaterialExpressionConstant3Vector,-300,0);c.set_editor_property('constant',u.LinearColor(*col));ml.connect_material_property(c,'',u.MaterialProperty.MP_BASE_COLOR)
    if emi:
        e=ml.create_material_expression(m,u.MaterialExpressionConstant3Vector,-300,200);e.set_editor_property('constant',u.LinearColor(col[0]*emi,col[1]*emi,col[2]*emi,1));ml.connect_material_property(e,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
    ml.recompile_material(m);A.save_loaded_asset(m,False)
flat('M_Mega_Light',(0.7,0.95,1.0,1),emi=6.0);flat('M_Mega_Dark',(0.02,0.02,0.025,1));flat('M_Mega_Decal',(0.35,0.05,0.04,1),emi=0.8)
# affectation des emplacements
MAP={'MI_Trim_03_Dark':'M_Mega_Trim03','MI_Trim_02_Floor':'M_Mega_Trim02','MI_Trim_03_Cables':'M_Mega_Trim03','MI_Trim_03_Cables_Blue':'M_Mega_Trim03','M_Decal_Screen':'M_Mega_Light','M_LightFade_Red':'M_Mega_Decal','MI_PaddedWall':'M_Mega_Padded','MI_Trim_01':'M_Mega_Trim01','MI_Trim_02':'M_Mega_Trim02','MI_Trim_03':'M_Mega_Trim03','M_Light':'M_Mega_Light','M_Black':'M_Mega_Dark','M_Glass':'M_Mega_Dark','M_Decal_Red':'M_Mega_Decal','MI_Decal_Red':'M_Mega_Decal','M_Decal_White':'M_Mega_Decal'}
for path in A.list_assets('/Game/LOCKDOWN/Environment/Megakit',recursive=True):
    a=u.load_asset(path)
    if not isinstance(a,u.StaticMesh):continue
    sm=a.get_editor_property('static_materials');ch=False
    for i,m in enumerate(sm):
        mi=m.get_editor_property('material_interface');nm=mi.get_name() if mi else ''
        tgt=MAP.get(nm) or MAP.get(str(m.get_editor_property('material_slot_name')))
        if tgt:
            m.set_editor_property('material_interface',u.load_asset('/Game/LOCKDOWN/Environment/Megakit/'+tgt));ch=True
        else:print('LK unmapped',a.get_name(),i,nm,str(m.get_editor_property('material_slot_name')))
    if ch:a.set_editor_property('static_materials',sm);A.save_loaded_asset(a,False)
print('LK mats done');u.SystemLibrary.quit_editor()
