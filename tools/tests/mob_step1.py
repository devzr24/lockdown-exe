# Infectes mobiles, etape 1 : AS_Infecte_Marche (marche du mannequin sur place, dos voute, bras ballants) et BS_Infecte (melange attente 0 - marche 1). A lancer sur une copie. Rejouable.
import unreal as u,os,math
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
EAL=u.EditorAssetLibrary;D='/Game/LOCKDOWN/Characters/Infectes/';X=u.AnimPoseExtensions;WALK='/Game/Characters/Mannequins/Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd'
for n in('BS_Infecte','AS_Infecte_Marche'):
    if EAL.does_asset_exist(D+n):EAL.delete_asset(D+n)
base=u.load_asset(WALK);an=EAL.duplicate_asset(WALK,D+'AS_Infecte_Marche');L=an.get_play_length();N=u.AnimationLibrary.get_num_frames(an)+1
print('LK marche',L,'s',N,'cles, root motion',an.get_editor_property('enable_root_motion'))
def qm(a,b):
    x,y,z,w=a;p,q,r,s=b;return(w*p+x*s+y*r-z*q,w*q-x*r+y*s+z*p,w*r+x*q-y*p+z*s,w*s-x*p-y*q-z*r)
cj=lambda a:(-a[0],-a[1],-a[2],a[3])
def rot(ax,d):
    h=math.radians(d)/2;s=math.sin(h);return tuple(s if i==ax else 0. for i in range(3))+(math.cos(h),)
S=lambda f,k,p=0:math.sin(2*math.pi*k*f/(N-1)+p)
def delta(b,f):   # penche, incline, tourne (degres), periodique sur la duree
    lean,side,turn=0,0,0
    if b.startswith('spine_0') and b[-1] in '123':lean,side,turn=-9,2+2.5*S(f,1),2*S(f,1,1)
    elif b=='neck_01':lean,side=-8,7
    elif b=='head':lean,side,turn=12+2*S(f,2,1),13+3*S(f,1,.5),6*S(f,1)
    elif b=='upperarm_l':lean=36+3*S(f,1,.6)
    elif b=='lowerarm_l':lean=28+4*S(f,2)
    elif b=='hand_l':lean=-38
    elif b=='upperarm_r':lean=16
    elif b=='lowerarm_r':lean=10
    elif b=='hand_r':lean=-18
    return qm(rot(2,turn),qm(rot(1,side),rot(0,lean)))
CH=['spine_01','spine_02','spine_03','spine_04','spine_05','neck_01','neck_02','head','clavicle_l','upperarm_l','lowerarm_l','hand_l','clavicle_r','upperarm_r','lowerarm_r','hand_r']
PAR=dict(spine_01='pelvis',spine_02='spine_01',spine_03='spine_02',spine_04='spine_03',spine_05='spine_04',neck_01='spine_05',neck_02='neck_01',head='neck_02',clavicle_l='spine_05',upperarm_l='clavicle_l',lowerarm_l='upperarm_l',hand_l='lowerarm_l',clavicle_r='spine_05',upperarm_r='clavicle_r',lowerarm_r='upperarm_r',hand_r='lowerarm_r')
o=u.AnimPoseEvaluationOptions();K={b:([],[],[]) for b in CH+['root']};t4=lambda r:(r.x,r.y,r.z,r.w)
R=[]
for f in range(N):
    p=X.get_anim_pose_at_frame(base,min(f,N-1),o);W={'pelvis':t4(X.get_bone_pose(p,'pelvis',u.AnimPoseSpaces.WORLD).rotation)};R.append((X.get_bone_pose(p,'root',u.AnimPoseSpaces.WORLD).translation,X.get_bone_pose(p,'pelvis',u.AnimPoseSpaces.WORLD).translation,X.get_bone_pose(p,'foot_l',u.AnimPoseSpaces.WORLD).translation))
    r0=X.get_bone_pose(X.get_anim_pose_at_frame(base,0,o),'root',u.AnimPoseSpaces.LOCAL)
    K['root'][0].append(r0.translation);K['root'][1].append(r0.rotation);K['root'][2].append(u.Vector(1,1,1))
    for b in CH:
        l=X.get_bone_pose(p,b,u.AnimPoseSpaces.LOCAL);P_=W[PAR[b]];W[b]=qm(delta(b,f),qm(P_,t4(l.rotation)));r=qm(cj(P_),W[b])
        K[b][0].append(l.translation);K[b][1].append(u.Quat(*r));K[b][2].append(u.Vector(1,1,1))
c=an.get_editor_property('controller');c.open_bracket('Marche infectee',False)
for b in K:assert c.set_bone_track_keys(b,*K[b],False),b
c.close_bracket(False);an.set_editor_property('enable_root_motion',False);an.set_editor_property('force_root_lock',True);assert EAL.save_loaded_asset(an,False)
dr=(R[-1][0]-R[0][0]).length();fy=[(q[2]-q[1]) for q in R];amp=max(max(v.x for v in fy)-min(v.x for v in fy),max(v.y for v in fy)-min(v.y for v in fy))
print('LK deplacement racine',round(dr),'cm ; amplitude du pied',round(amp),'cm ; vitesse naturelle estimee',round(max(dr/L,2*amp/L)),'cm/s')
f=u.BlendSpaceFactory1D();f.set_editor_property('target_skeleton',an.get_editor_property('skeleton'))
bs=u.AssetToolsHelpers.get_asset_tools().create_asset('BS_Infecte',D[:-1],u.BlendSpace1D,f);print('LK bs',[x for x in dir(bs) if 'sample' in x or 'blend' in x or 'axis' in x])
for a in('blend_parameters','sample_data','interpolation_param'):
    try:print('LK',a,str(bs.get_editor_property(a))[:700])
    except Exception as e:print('LK non',a,str(e)[:200])
try:
    S_=[]
    for a,v in((u.load_asset(D+'AS_Infecte_Attente'),0.),(an,100.)):
        q=u.BlendSample();q.set_editor_property('animation',a);q.set_editor_property('sample_value',u.Vector(v,0,0));q.set_editor_property('rate_scale',1.0);S_.append(q)
    bs.set_editor_property('sample_data',S_);EAL.save_loaded_asset(bs,False);print('LK echantillons',len(bs.get_editor_property('sample_data')))
except Exception as e:print('LK non sample',str(e)[:300])
print('LK PASS mob_step1');u.SystemLibrary.quit_editor()
