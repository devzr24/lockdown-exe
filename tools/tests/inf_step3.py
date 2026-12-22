# A lancer sur une copie du projet, puis reporter (deps.py). Pose les infectes (LK_Infectes). Rejouable. Sauvegarde avec INF_SAVE=1. Signale le decor visible trop proche.
import unreal as u,os,math
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem)
for a in S.get_all_level_actors():
    if a.actor_has_tag('LK_Infectes'):S.destroy_actor(a)
C=u.load_class(None,'/Game/Blueprints/BP_Infecte.BP_Infecte_C');D='/Game/LOCKDOWN/Characters/Infectes/'
# nom, zone, seuil, x, y, point regarde, modele
P=[('B2_Foyer','B2',1,2200,1000,(1200,600),'A'),('B1','B1',3,820,170,(400,760),'B'),('B2','B2',3,1420,190,(1500,700),'B'),('B3','B3',3,3380,200,(2700,700),'A'),('B4','B4',3,2580,2180,(2950,1700),'B'),('B5','B5',3,2160,2180,(1700,1500),'A'),('B6','B6',3,280,2160,(900,1750),'B'),('B2_Zombie','B2',1,2050,170,(1200,600),'C')]
for i,(n,z,s,x,y,(tx,ty),k) in enumerate(P):
    a=S.spawn_actor_from_class(C,u.Vector(x,y,0),u.Rotator(pitch=0,yaw=math.degrees(math.atan2(ty-y,tx-x)),roll=0));a.set_actor_label('Infecte_'+n);a.set_folder_path('Infectes');a.set_editor_property('tags',['LK_Infectes'])
    a.set_editor_property('ZoneId',z);a.set_editor_property('Seuil',s);m=a.get_component_by_class(u.SkeletalMeshComponent);m.set_editor_property('skeletal_mesh_asset',u.load_asset(D+'Infecte_%s/SKM_Infecte_%s'%(k,k)))
    d=m.get_editor_property('animation_data');d.set_editor_property('saved_position',(i*1.7)%7);d.set_editor_property('saved_play_rate',.8+.06*(i%4));m.set_editor_property('animation_data',d)
    a.get_component_by_class(u.AudioComponent).set_editor_property('pitch_multiplier',(1.,.9,1.06,.94)[i%4])
    near=[]
    for b in S.get_all_level_actors():
        if b==a or not isinstance(b,(u.StaticMeshActor,u.DecalActor)) and not b.get_class().get_name().startswith('BP_'):continue
        for q in b.get_components_by_class(u.StaticMeshComponent):
            o,e,_=u.SystemLibrary.get_component_bounds(q)
            if max(e.x,e.y)<500 and abs(o.x-x)<e.x+42 and abs(o.y-y)<e.y+42 and o.z+e.z>12 and o.z-e.z<185:near.append((b.get_actor_label(),[round(v) for v in o.to_tuple()],[round(v) for v in e.to_tuple()]))
    print('LK',n,(x,y),'proche',near[:6])
if os.environ.get('INF_SAVE')=='1':assert L.save_current_level()
print('LK PASS inf_step3');u.SystemLibrary.quit_editor()
