# A lancer sur une copie du projet, puis reporter. Infecte C : zombie d'Oscar Creativo (glb/Infecte_C.glb fait par tools/assets/zom_make.py), allege, poids et squelette de Manny, relief. GEO=1. TRI : triangles vises.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
EAL,MEL=u.EditorAssetLibrary,u.MaterialEditingLibrary;AT=u.AssetToolsHelpers.get_asset_tools();D='/Game/LOCKDOWN/Characters/Infectes/';DC=D+'Infecte_C';GD=os.environ['GLB_DIR']
if EAL.does_directory_exist(DC):EAL.delete_directory(DC)
def imp(f,dest):
    t=u.AssetImportTask()
    for a,v in(('filename',GD+'/'+f),('destination_path',dest),('automated',True),('save',False),('replace_existing',True)):t.set_editor_property(a,v)
    AT.import_asset_tasks([t]);return [u.load_asset(p) for p in EAL.list_assets(dest,True,False)]
if not EAL.does_asset_exist(D+'M_Infecte_C'):
    m=EAL.duplicate_asset(D+'M_Infecte',D+'M_Infecte_C');n=MEL.create_material_expression(m,u.MaterialExpressionTextureSampleParameter2D,-700,-400);n.set_editor_property('parameter_name','Relief')
    n.set_editor_property('texture',u.load_asset('/Engine/EngineMaterials/DefaultNormal'));n.set_editor_property('sampler_type',u.MaterialSamplerType.SAMPLERTYPE_NORMAL);assert MEL.connect_material_property(n,'RGB',u.MaterialProperty.MP_NORMAL)
    MEL.recompile_material(m);assert EAL.save_loaded_asset(m,False)
parent=u.load_asset(D+'M_Infecte_C');manny=u.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple');sq=manny.get_editor_property('skeleton')
first=lambda r,c:next(x for x in(r if isinstance(r,tuple) else(r,)) if isinstance(x,c));GA=u.GeometryScript_AssetUtils
src=u.DynamicMesh();GA.copy_mesh_from_skeletal_mesh(manny,src,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
L=imp('Infecte_C.glb','/Game/_InfC');st=next(a for a in L if isinstance(a,u.StaticMesh));mats=[]
for i,s in enumerate(st.static_materials):
    tx=next(p.parameter_value for p in s.material_interface.get_editor_property('texture_parameter_values') if p.parameter_value)
    k=int(str(s.material_slot_name)[-1]) if str(s.material_slot_name)[-1] in '01' else i
    T=EAL.duplicate_asset(tx.get_path_name().split('.')[0],DC+'/T_Infecte_C_%d'%i);assert T and EAL.save_loaded_asset(T,False)
    N=next(a for a in imp('T_Infecte_C_%d_N.png'%k,DC+'/N%d'%i) if isinstance(a,u.Texture2D));N.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP);N.set_editor_property('srgb',False);N.set_editor_property('lod_group',u.TextureGroup.TEXTUREGROUP_CHARACTER_NORMAL_MAP)
    assert EAL.save_loaded_asset(N,False)
    mi=AT.create_asset('MI_Infecte_C_%d'%i,DC,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew());MEL.set_material_instance_parent(mi,parent)
    for a,v in(('Couleur',T),('Relief',N)):MEL.set_material_instance_texture_parameter_value(mi,a,v)
    MEL.update_material_instance(mi);assert EAL.save_loaded_asset(mi,False);mats.append(mi);print('LK mat',i,s.material_slot_name,tx.get_name(),T.blueprint_get_size_x(),N.get_name())
dm=u.DynamicMesh();GA.copy_mesh_from_static_mesh(st,dm,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD());dm.weld_mesh_edges(u.GeometryScriptWeldEdgesOptions());a0=dm.get_triangle_count()
dm.apply_simplify_to_triangle_count(int(os.environ.get('TRI','24000')),u.GeometryScriptSimplifyMeshOptions());print('LK triangles',a0,'->',dm.get_triangle_count())
o=u.GeometryScriptTransferBoneWeightsOptions();o.set_editor_property('transfer_method',u.TransferBoneWeightsMethod.CLOSEST_POINT_ON_SURFACE);src.transfer_bone_weights_from_mesh(dm,o)
n=u.GeometryScriptCreateNewSkeletalMeshAssetOptions();n.set_editor_property('materials',{u.Name('Mat%d'%i):m for i,m in enumerate(mats)})
sk=first(u.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(dm,sq,DC+'/SKM_Infecte_C',n),u.SkeletalMesh)
assert sk.get_editor_property('skeleton')==sq and len(sk.materials)==2;sk.set_editor_property('physics_asset',manny.get_editor_property('physics_asset'));assert EAL.save_loaded_asset(sk,False)
b=sk.get_bounds();print('LK taille',[round(x) for x in b.box_extent.to_tuple()]);print('LK PASS zom_step1',EAL.list_assets(DC,True,False));u.SystemLibrary.quit_editor()
