# A lancer sur une copie du projet, puis reporter (deps.py). Infectes A et B : import, poids et squelette de Manny, attente voutee AS_Infecte_Attente, rale. GEO=1. Rejouable apres suppression du dossier Infectes.
import unreal as u,os,math
EAL,MEL=u.EditorAssetLibrary,u.MaterialEditingLibrary;AT=u.AssetToolsHelpers.get_asset_tools();D='/Game/LOCKDOWN/Characters/Infectes/';GD=os.environ['GLB_DIR']
assert not EAL.does_directory_exist(D) or not EAL.list_assets(D),'supprimer le dossier avant'
def imp(f,dest,save):
    t=u.AssetImportTask()
    for a,v in(('filename',GD+'/'+f),('destination_path',dest),('automated',True),('save',save),('replace_existing',True)):t.set_editor_property(a,v)
    AT.import_asset_tasks([t]);return [u.load_asset(p) for p in EAL.list_assets(dest,True,False)]
parent=u.load_asset('/Game/LOCKDOWN/Characters/Civils/M_Civil');manny=u.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple');sq=manny.get_editor_property('skeleton')
first=lambda r,c:next(x for x in(r if isinstance(r,tuple) else(r,)) if isinstance(x,c));GA=u.GeometryScript_AssetUtils
src=u.DynamicMesh();GA.copy_mesh_from_skeletal_mesh(manny,src,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD())
for k in 'AB':
    n_='Infecte_'+k;L=imp(n_+'.glb','/Game/_Inf'+k,False);st=next(a for a in L if isinstance(a,u.StaticMesh));mats=[]
    for i,s in enumerate(st.static_materials):
        tx=next(p.parameter_value for p in s.material_interface.get_editor_property('texture_parameter_values') if p.parameter_value)
        new='%s%s/T_%s_%d'%(D,n_,n_,i);T=EAL.duplicate_asset(tx.get_path_name().split('.')[0],new);assert T and EAL.save_loaded_asset(T,False)
        mi=AT.create_asset('MI_%s_%d'%(n_,i),D+n_,u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew());MEL.set_material_instance_parent(mi,parent)
        MEL.set_material_instance_texture_parameter_value(mi,'Couleur',T);assert EAL.save_loaded_asset(mi,False);mats.append(mi);print('LK',k,i,s.material_slot_name,tx.get_name())
    dm=u.DynamicMesh();GA.copy_mesh_from_static_mesh(st,dm,u.GeometryScriptCopyMeshFromAssetOptions(),u.GeometryScriptMeshReadLOD());dm.weld_mesh_edges(u.GeometryScriptWeldEdgesOptions())
    o=u.GeometryScriptTransferBoneWeightsOptions();o.set_editor_property('transfer_method',u.TransferBoneWeightsMethod.CLOSEST_POINT_ON_SURFACE);src.transfer_bone_weights_from_mesh(dm,o)
    n=u.GeometryScriptCreateNewSkeletalMeshAssetOptions();n.set_editor_property('materials',{u.Name('Mat%d'%i):m for i,m in enumerate(mats)})
    sk=first(u.GeometryScript_NewAssetUtils.create_new_skeletal_mesh_asset_from_mesh(dm,sq,'%s%s/SKM_%s'%(D,n_,n_),n),u.SkeletalMesh)
    assert sk.get_editor_property('skeleton')==sq and len(sk.materials)==2;sk.set_editor_property('physics_asset',manny.get_editor_property('physics_asset'));assert EAL.save_loaded_asset(sk,False)
w=next(a for a in imp('SW_Infecte_Rale.wav',D+'Audio',False) if isinstance(a,u.SoundWave));w.set_editor_property('looping',True)
w.set_editor_property('sound_class_object',u.load_asset('/Game/LOCKDOWN/Audio/Alarms/SW_Alarm').get_editor_property('sound_class_object'));assert EAL.save_loaded_asset(w,False)
print('LK son',w.get_editor_property('duration'),w.get_editor_property('sound_class_object'))
# Attente voutee : MM_Idle + rotations en repere du modele (x lateral, y avant, z haut), periodiques sur la duree
idle='/Game/Characters/Mannequins/Anims/Unarmed/MM_Idle';an=EAL.duplicate_asset(idle,D+'AS_Infecte_Attente');X=u.AnimPoseExtensions
def qm(a,b):
    x,y,z,w=a;p,q,r,s=b;return(w*p+x*s+y*r-z*q,w*q-x*r+y*s+z*p,w*r+x*q-y*p+z*s,w*s-x*p-y*q-z*r)
cj=lambda a:(-a[0],-a[1],-a[2],a[3])
def rot(ax,d):
    h=math.radians(d)/2;s=math.sin(h);return tuple(s if i==ax else 0. for i in range(3))+(math.cos(h),)
N=227;S=lambda f,k,p=0:math.sin(2*math.pi*k*f/(N-1)+p)
def jerk(f):   # deux secousses breves de la tete
    return sum(a*math.exp(-((f-c)/3.5)**2) for a,c in((1,62),(-.7,70),(.8,158),(-.5,165)))
def delta(b,f):
    lean,side,turn=0,0,0
    if b.startswith('spine_0') and b[-1] in '123':lean,side,turn=-8-1.2*S(f,2),2+1.6*S(f,1),1.5*S(f,1,1)
    elif b=='neck_01':lean,side=-8,7+2*S(f,1,2)
    elif b=='head':lean,side,turn=11+3*S(f,2,1)+3*jerk(f),13+3*S(f,1,.5)+4*jerk(f),7*S(f,1)+6*jerk(f)
    elif b=='upperarm_l':lean,side=34+3*S(f,2,.6),0
    elif b=='lowerarm_l':lean,side=26+4*S(f,3),0
    elif b=='hand_l':lean=-38+5*S(f,2)
    elif b=='upperarm_r':lean=10+2*S(f,2,2)
    elif b=='lowerarm_r':lean=8+3*S(f,1)
    elif b=='hand_r':lean=-18
    return qm(rot(2,turn),qm(rot(1,side),rot(0,lean)))
CH=['spine_01','spine_02','spine_03','spine_04','spine_05','neck_01','neck_02','head','clavicle_l','upperarm_l','lowerarm_l','hand_l','clavicle_r','upperarm_r','lowerarm_r','hand_r']
PAR=dict(spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',spine_04='spine_03',spine_05='spine_04',neck_01='spine_05',neck_02='neck_01',head='neck_02',clavicle_l='spine_05',upperarm_l='clavicle_l',lowerarm_l='upperarm_l',hand_l='lowerarm_l',clavicle_r='spine_05',upperarm_r='clavicle_r',lowerarm_r='upperarm_r',hand_r='lowerarm_r')
o=u.AnimPoseEvaluationOptions();K={b:([],[],[]) for b in CH};base=u.load_asset(idle);t4=lambda r:(r.x,r.y,r.z,r.w)
names=[str(b) for b in X.get_bone_names(X.get_anim_pose_at_frame(base,0,o))];assert all(b in names for b in CH),[b for b in CH if b not in names]
for f in range(N):
    p=X.get_anim_pose_at_frame(base,min(f,N-1),o);W={'pelvis':t4(X.get_bone_pose(p,'pelvis',u.AnimPoseSpaces.WORLD).rotation)}
    for b in CH:
        l=X.get_bone_pose(p,b,u.AnimPoseSpaces.LOCAL);P_=W[PAR[b]];W[b]=qm(delta(b,f),qm(P_,t4(l.rotation)));r=qm(cj(P_),W[b])
        K[b][0].append(l.translation);K[b][1].append(u.Quat(*r));K[b][2].append(u.Vector(1,1,1))
c=an.get_editor_property('controller');c.open_bracket('Attente infectee',False)
for b in CH:assert c.set_bone_track_keys(b,K[b][0],K[b][1],K[b][2],False),b
c.close_bracket(False);assert EAL.save_loaded_asset(an,False)
q=X.get_anim_pose_at_frame(an,60,o);print('LK tete',[round(v) for v in X.get_bone_pose(q,'head',u.AnimPoseSpaces.WORLD).translation.to_tuple()],'main g',[round(v) for v in X.get_bone_pose(q,'hand_l',u.AnimPoseSpaces.WORLD).translation.to_tuple()])
print('LK PASS inf_step1',EAL.list_assets(D,True,False));u.SystemLibrary.quit_editor()
