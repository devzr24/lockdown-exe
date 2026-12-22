# Lampe a ramasser, etape 3 : pose BP_LampeSol sur le banc du couloir (assise lue dans le maillage), sous le plafonnier existant. Rejouable. A lancer sur une copie.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem)
A={a.get_actor_label():a for a in S.get_all_level_actors()};k=A['Pro_Banc'].static_mesh_component
if 'Lampe_Couloir' in A:S.destroy_actor(A['Lampe_Couloir'])
T=k.get_world_transform();H={}   # assise : faces tournees vers le haut du maillage, par hauteur (le banc n'a pas de collision)
for i in range(k.get_num_materials()):
    v,t,n,_,_=u.ProceduralMeshLibrary.get_section_from_static_mesh(k.static_mesh,0,i)
    for a in range(0,len(t),3):
        p=[T.transform_location(v[q]) for q in t[a:a+3]];c=(p[1]-p[0]).cross(p[2]-p[0]);A_=c.length()/2
        if A_ and abs(c.z)/c.length()>.9:h=round(p[0].z);H.setdefault(h,[0,0,0]);H[h][0]+=A_;H[h][1]+=A_*sum(q.x for q in p)/3;H[h][2]+=A_*sum(q.y for q in p)/3
R=sorted(((round(a),h,round(x/a),round(y/a)) for h,(a,x,y) in H.items()),reverse=True)[:8];print('LK faces (aire, hauteur, x, y)',R)
z=float(os.environ.get('LZ') or max(h for a,h,_,_ in R if a>2000 and 30<h<75));x,y=float(os.environ.get('LX','112')),float(os.environ.get('LY','-262'))
a=S.spawn_actor_from_class(u.load_class(None,'/Game/Blueprints/BP_LampeSol.BP_LampeSol_C'),u.Vector(x,y,z),u.Rotator(pitch=0,yaw=-55,roll=0));a.set_actor_label('Lampe_Couloir');a.set_folder_path('Prologue');print('LK lampe',x,y,z)
assert L.save_current_level();print('LK PASS torche_step3');u.SystemLibrary.quit_editor()
