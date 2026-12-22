# Infectes mobiles, etape 4 : carte. Les huit infectes prennent le melange attente - marche ; cinq nouveaux, propres a l'Exploration (Explo). Rejouable. A lancer sur une copie.
import unreal as u,os,math
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem);D='/Game/LOCKDOWN/Characters/Infectes/';BS=u.load_asset(D+'BS_Infecte')
for a in S.get_all_level_actors():
    if a.actor_has_tag('LK_Infectes_Mob'):S.destroy_actor(a)
def anim(a,i):
    m=a.get_component_by_class(u.SkeletalMeshComponent);d=m.get_editor_property('animation_data');d.set_editor_property('anim_to_play',BS);d.set_editor_property('saved_position',(i*.37)%1);m.set_editor_property('animation_data',d)
V=sorted((a for a in S.get_all_level_actors() if a.actor_has_tag('LK_Infectes')),key=lambda a:a.get_actor_label());assert len(V)==8
for i,a in enumerate(V):
    anim(a,i);a.set_editor_property('Rayon',{'Infecte_B1':110.0,'Infecte_B2_Foyer':100.0}.get(a.get_actor_label(),280.0))
# nom, zone, seuil, x, y, point regarde, modele, rayon. Seuil 0 : present des le debut de la nuit
P=[('B2_Milieu','B2',1,1700,250,(1300,600),'A',220),('B3_Fond','B3',1,2800,220,(2900,600),'B',220),('B4_Entree','B4',0,3400,1400,(3000,1500),'C',180),('B5_Fond','B5',1,1650,1400,(1800,1700),'C',200),('B6_Entree','B6',0,700,1700,(1100,1800),'A',320)]
C=u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C')
for i,(n,z,s,x,y,(tx,ty),k,r) in enumerate(P):
    a=S.spawn_actor_from_class(C,u.Vector(x,y,0),u.Rotator(pitch=0,yaw=math.degrees(math.atan2(ty-y,tx-x)),roll=0));a.set_actor_label('Infecte_'+n);a.set_folder_path('Infectes');a.set_editor_property('tags',['LK_Infectes','LK_Infectes_Mob'])
    for q,v in(('ZoneId',z),('Seuil',s),('Explo',True),('Rayon',float(r))):a.set_editor_property(q,v)
    a.get_component_by_class(u.SkeletalMeshComponent).set_editor_property('skeletal_mesh_asset',u.load_asset(D+'Infecte_%s/SKM_Infecte_%s'%(k,k)));anim(a,i+8);a.get_component_by_class(u.AudioComponent).set_editor_property('pitch_multiplier',(1.05,.92,.97,1.1,.88)[i])
assert L.save_current_level();print('LK PASS mob_step4',len([a for a in S.get_all_level_actors() if a.actor_has_tag('LK_Infectes')]));u.SystemLibrary.quit_editor()
