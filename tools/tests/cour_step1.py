# Cour B4 : les arbres en cones laissent la place aux pins du prologue (Pin_A a Pin_D, en instances, meme implantation) ; projecteur de face attenue. Rejouable. Les cones sont masques, pas supprimes. A lancer sur une copie.
import unreal as u,os,random
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem);K=u.get_engine_subsystem(u.SubobjectDataSubsystem)
for a in S.get_all_level_actors():
    if a.actor_has_tag('LK_CourPins'):S.destroy_actor(a)
A={a.get_actor_label():a for a in S.get_all_level_actors()};P={};r=random.Random(4)
for n,a in A.items():
    if n.startswith('Sortie_Pin_'):
        o,e=a.get_actor_bounds(False);q=P.setdefault(n[:13],[0,0,0]);q[0],q[1]=o.x,o.y;q[2]=max(q[2],o.z+e.z);a.set_actor_hidden_in_game(True);a.set_is_temporarily_hidden_in_editor(True)
        for c in a.get_components_by_class(u.StaticMeshComponent):c.set_visibility(False)
X={k:[] for k in 'ABCD'}
for i,(n,(x,y,h)) in enumerate(sorted(P.items())):X['ABCD'[i%4]].append((x,y,h))
for k,Q in X.items():
    m=u.load_asset('/Game/LOCKDOWN/Environment/Exterior/Forest/Pin_%s/StaticMeshes/Pin_%s'%(k,k));b=m.get_bounding_box();H=b.max.z-b.min.z
    a=S.spawn_actor_from_class(u.Actor,u.Vector());a.set_actor_label('Cour_Pins_'+k);a.set_folder_path('Epilogue');a.set_editor_property('tags',['LK_CourPins'])
    K.add_new_subobject(u.AddNewSubobjectParams(parent_handle=K.k2_gather_subobject_data_for_instance(a)[0],new_class=u.HierarchicalInstancedStaticMeshComponent,blueprint_context=None));c=a.get_component_by_class(u.HierarchicalInstancedStaticMeshComponent)
    c.set_static_mesh(m);c.set_collision_profile_name('NoCollision');T=[]
    for x,y,h in Q:s=max(.45,min(1.1,h*1.35/H));T.append(u.Transform(location=u.Vector(x,y,-6),rotation=u.Rotator(pitch=0,yaw=r.uniform(0,360),roll=0),scale=u.Vector(s,s,s)))
    c.add_instances(T,False,True);ch=u.LightingChannels();ch.set_editor_property('channel0',True);ch.set_editor_property('channel1',True);c.set_editor_property('lighting_channels',ch);print('LK pins',k,'hauteur',round(H),c.get_instance_count())
A['Epi_Projecteur_Civils'].get_component_by_class(u.LightComponent).set_editor_property('intensity',float(os.environ.get('FACE','500')))
assert L.save_current_level();print('LK PASS cour_step1');u.SystemLibrary.quit_editor()
