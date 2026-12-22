# BP_ChoiceSwitch : le cube provisoire devient un pupitre (caisson d'acier, dessus incline en tole, bouton, voyant). Logique et textes inchanges. Rejouable.
import unreal as u
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem);L=u.SubobjectDataBlueprintFunctionLibrary;V=u.Vector;BS='/Engine/BasicShapes/'
M=lambda p:u.load_asset(p) or (_ for _ in()).throw(AssertionError(p))
tole,acier,gris,rouge,lampe=[M(p) for p in('/Game/LOCKDOWN/Environment/Exterior/Signs/M_ExtPlaque','/Game/LOCKDOWN/Environment/Exterior/Materials/M_ExtFence_posts','/Game/LOCKDOWN/Materials/M_Gray','/Game/LOCKDOWN/Materials/M_LampRed','/Game/LOCKDOWN/Environment/Exterior/Materials/M_ExtLampNuit')]
b=u.load_asset('/Game/Blueprints/BP_ChoiceSwitch')
def comps():
    C={}
    for h in ss.k2_gather_subobject_data_for_blueprint(b):
        d=ss.k2_find_subobject_data_from_handle(h);o=L.get_object(d)
        if o and isinstance(o,u.SceneComponent):C[str(L.get_variable_name(d))]=(h,o)
    return C
C=comps();root=ss.k2_gather_subobject_data_for_blueprint(b)[0]
def comp(cls,k):
    if k in C:return C[k][1]
    x,f=ss.add_new_subobject(u.AddNewSubobjectParams(parent_handle=root,new_class=cls,blueprint_context=b));assert not str(f),f
    ss.rename_subobject(x,k);return L.get_object(ss.k2_find_subobject_data_from_handle(x))
def part(k,mesh,p,d,m,pitch=0,ombre=True):
    o=comp(u.StaticMeshComponent,k)
    for a,c in(('static_mesh',u.load_asset(BS+mesh)),('relative_location',V(*p)),('relative_rotation',u.Rotator(pitch=pitch,yaw=0,roll=0)),('relative_scale3d',V(*[q/100 for q in d])),('override_materials',[m]),('cast_shadow',ombre)):o.set_editor_property(a,c)
    o.set_collision_profile_name('NoCollision')
import math
A=-26;ca,sa=math.cos(math.radians(26)),math.sin(math.radians(26));T=(2,0,103)      # dessus incline vers le joueur (x local positif)
on=lambda x,y,z:(T[0]+x*ca+z*sa,y,T[2]-x*sa+z*ca)                                 # point donne dans le repere du dessus
body=C['Body'][1];body.set_editor_property('relative_location',V(0,0,48));body.set_editor_property('relative_scale3d',V(.6,.9,.88));body.set_editor_property('override_materials',[gris])
part('Socle','Cube',(0,0,3),(63,93,6),acier)
part('Dessus','Cube',on(0,0,-14),(60,89,28),gris,A)
part('DessusTole','Cube',on(0,0,.6),(56,85,1.2),tole,A,False)
part('Facade','Cube',(30.4,0,46),(1.2,78,62),tole,0,False)
for i,(y,z) in enumerate(((-36,74),(36,74),(-36,18),(36,18))):part('FacadeVis%d'%i,'Sphere',(31,y,z),(1.4,2.6,2.6),acier,0,False)
part('BoutonBague','Cylinder',on(4,0,2.4),(27,27,3.6),acier,A)
part('Bouton','Cylinder',on(4,0,6),(20,20,7),rouge,A)
part('Voyant','Sphere',on(-17,0,2),(5,5,4),lampe,A,False)
hit=comp(u.BoxComponent,'Cible');hit.set_editor_property('box_extent',V(32,46,92));hit.set_editor_property('relative_location',V(0,0,93))   # meme volume vise qu'avec l'ancien cube
hit.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY);hit.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE);hit.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
C['Label'][1].set_editor_property('relative_location',V(-20,0,150))
assert u.BlueprintEditorLibrary.compile_blueprint(b) is not False;assert u.EditorAssetLibrary.save_loaded_asset(b,False);print('LK PASS pup_bp',sorted(comps()));u.SystemLibrary.quit_editor()
