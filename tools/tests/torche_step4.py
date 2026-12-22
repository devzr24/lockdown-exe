# B2 plus sombre : zone B2 moins eclairee, exposition abaissee dans B2 seulement, trois reperes faibles sur le passage et une lampe a la porte de B3. Rejouable. A lancer sur une copie. Ne deplace aucun infecte.
import unreal as u,os
E=os.environ.get
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem);V=u.Vector
for a in S.get_all_level_actors():
    if a.actor_has_tag('LK_B2Sombre'):S.destroy_actor(a)
A={a.get_actor_label():a for a in S.get_all_level_actors()}
A['LumZone_B2'].set_editor_property('BaseIntensity',float(E('BASE','60')))
def sp(c,n,p,r=None):
    a=S.spawn_actor_from_class(c,V(*p),r or u.Rotator());a.set_actor_label(n);a.set_folder_path('B2_Sombre');a.set_editor_property('tags',['LK_B2Sombre']);return a
v=sp(u.PostProcessVolume,'Exposition_B2',(1800,600,250));v.set_actor_scale3d(V(5.9,5.9,2.6));v.set_editor_property('unbound',False);v.set_editor_property('priority',5.0);v.set_editor_property('blend_radius',120.0)
s=v.get_editor_property('settings');s.set_editor_property('override_auto_exposure_bias',True);s.set_editor_property('auto_exposure_bias',float(E('BIAIS','-2.0')));v.set_editor_property('settings',s)
def lum(n,p,i,r,c):
    k=sp(u.PointLight,n,p).get_component_by_class(u.PointLightComponent);k.set_mobility(u.ComponentMobility.MOVABLE)
    for a,b in(('intensity_units',u.LightUnits.LUMENS),('intensity',i),('attenuation_radius',r),('cast_shadows',False),('light_color',u.Color(r=c[0],g=c[1],b=c[2],a=255))):k.set_editor_property(a,b)
REP=float(E('REPERE','60'))
for i,x in enumerate((1420,1760,2100)):lum('Repere_B2_%d'%i,(x,600,150),REP,330,(150,200,255))
lum('Repere_B2_Sortie',(2330,600,290),REP*3,420,(255,205,140))
m=sp(u.StaticMeshActor,'Repere_B2_Sortie_Lampe',(2352,600,372),u.Rotator(pitch=0,yaw=180,roll=0));m.static_mesh_component.set_static_mesh(u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Light_Wide'));m.static_mesh_component.set_collision_profile_name('NoCollision')
assert L.save_current_level();print('LK PASS torche_step4');u.SystemLibrary.quit_editor()
