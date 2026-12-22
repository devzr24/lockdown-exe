# Civils squelettiques : maillage à la pose de Manny (glb_civils_rig.py), poids repris de Manny, squelette SK_Mannequin,
# matériau M_Civil (couleur seule) compatible avec les squelettes. Rejouable. Plugin GeometryScripting requis à la création seulement.
import unreal as u,os
EAL,MEL=u.EditorAssetLibrary,u.MaterialEditingLibrary;AT=u.AssetToolsHelpers.get_asset_tools();D='/Game/LOCKDOWN/Characters/Civils/'
if not EAL.does_asset_exist(D+'M_Civil'):
    m=AT.create_asset('M_Civil',D[:-1],u.Material,u.MaterialFactoryNew())
    t=MEL.create_material_expression(m,u.MaterialExpressionTextureSampleParameter2D,-400,0);t.set_editor_property('parameter_name','Couleur');t.set_editor_property('texture',u.load_asset(D+'Civil_005/Textures/Civil_005_0'))
    r=MEL.create_material_expression(m,u.MaterialExpressionConstant,-400,250);r.set_editor_property('r',.87)
    MEL.connect_material_property(t,'RGB',u.MaterialProperty.MP_BASE_COLOR);MEL.connect_material_property(r,'',u.MaterialProperty.MP_ROUGHNESS)
    MEL.set_material_usage(m,u.MaterialUsage.MATUSAGE_SKELETAL_MESH);MEL.recompile_material(m);assert EAL.save_loaded_asset(m)
parent=u.load_asset(D+'M_Civil')
manny=u.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple');sq=manny.get_editor_property('skeleton')
first=lambda r,c:next(x for x in (r if isinstance(r,tuple) else (r,)) if isinstance(x,c))
src=u.DynamicMesh();u.GeometryScript_AssetUtils.copy_mesh_from_skeletal_mesh(manny,src,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
for k in os.environ.get('CIV','005,006,010,013,012').split(','):
    old=u.load_asset(D+'Civil_%s/StaticMeshes/Civil_%s'%(k,k));mats={}
    for i,s in enumerate(old.static_materials):
        n='MI_Civil_%s_%d'%(k,i);p=D+'Civil_%s/Materials/'%k
        mi=u.load_asset(p+n) if EAL.does_asset_exist(p+n) else AT.create_asset(n,p[:-1],u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
        MEL.set_material_instance_parent(mi,parent);tx=s.material_interface.get_editor_property('texture_parameter_values')[0].parameter_value
        MEL.set_material_instance_texture_parameter_value(mi,'Couleur',tx);assert EAL.save_loaded_asset(mi,False);mats[str(i)]=mi
    t=u.AssetImportTask()
    for a,v in (('filename',os.environ['GLB_DIR']+'/Rig_%s.glb'%k),('destination_path','/Game/_Rig'),('automated',True),('save',False),('replace_existing',True)):t.set_editor_property(a,v)
    AT.import_asset_tasks([t]);st=next(a for a in map(u.load_asset,EAL.list_assets('/Game/_Rig',True,False)) if isinstance(a,u.StaticMesh) and a.get_name()=='Rig_'+k)
    b=st.get_bounding_box();print('LK',k,'boite',[round(x) for x in b.min.to_tuple()],[round(x) for x in b.max.to_tuple()],[s.material_slot_name for s in st.static_materials])
    dm=u.DynamicMesh();u.GeometryScript_AssetUtils.copy_mesh_from_static_mesh(st,dm,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
    dm.weld_mesh_edges(u.GeometryScriptWeldEdgesOptions())
    o=u.GeometryScriptTransferBoneWeightsOptions();o.set_editor_property('transfer_method',u.TransferBoneWeightsMethod.CLOSEST_POINT_ON_SURFACE)   # ne depend que de la position : pas de dechirure entre sommets superposes
    src.transfer_bone_weights_from_mesh(dm,o)
    n=u.GeometryScriptCreateNewSkeletalMeshAssetOptions();n.set_editor_property('materials',{u.Name('Mat%d'%i):mats[str(i)] for i in range(len(mats))})
    P=D+'Civil_%s/SKM_Civil_%s'%(k,k)
    assert not EAL.does_asset_exist(P),'supprimer le .uasset du disque avant : la mise a jour sur place melange les os'
    r=u.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(dm,sq,P,n);sk=first(r,u.SkeletalMesh)
    print('LK',k,r[-1] if isinstance(r,tuple) else '','os',sk.get_editor_property('skeleton')==sq,'mats',[str(x.material_interface.get_name()) for x in sk.materials],'tris',dm.get_triangle_count())
    assert len(sk.materials)==len(mats);sk.set_editor_property('physics_asset',manny.get_editor_property('physics_asset'));assert EAL.save_loaded_asset(sk,False)
print('LK PASS civ_step1');u.SystemLibrary.quit_editor()
