# Etiquettes des Blueprints sur une tole usee : composants attaches a Label (toujours alimente par le Blueprint, texte et logique inchanges).
# BP=nom1,nom2 ; sans BP : les six. Rejouable : les composants existants sont seulement regles.
import unreal as u,os
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem);L=u.SubobjectDataBlueprintFunctionLibrary;V=u.Vector
SG='/Game/LOCKDOWN/Environment/Exterior/Signs/';BS='/Engine/BasicShapes/'
tole,encre,acier=[u.load_asset(p) for p in(SG+'M_ExtPlaque',SG+'M_ExtPlaqueTexteNet','/Game/LOCKDOWN/Environment/Exterior/Materials/M_ExtFence_posts')];assert tole and encre and acier
# nom : largeur et hauteur de la tole, taille du texte, place de Label, supports (centre et dimensions, repere de Label : x vers le lecteur)
R={'BP_RescuePoint':(96,15,8,V(0,-3,-31),[(-7.5,0,-54,7,7,170),(-7.5,0,-137,34,34,4)]),
'BP_ExitCounter':(76,20,12,V(0,-8,-32),[(-10,-20,0,18,4,8),(-10,20,0,18,4,8)]),
'BP_RadioHandset':(100,14,6,V(0,63,95),[(-8,-35,0,14,4,8),(-8,35,0,14,4,8)]),
'BP_ChoiceSwitch':(108,25,7,V(-20,0,150),[(-4,-34,-26,3,5,56),(-4,34,-26,3,5,56)]),
'BP_Pickup':(62,11,5.4,V(0,15,39),[(-2.6,-22,-19,1.6,1.6,40),(-2.6,22,-19,1.6,1.6,40)]),
'BP_DoorLever':(110,11,5.2,V(17.6,0,48),[(-2.4,-33,0,2,36,3),(-2.4,33,0,2,36,3)])   # largeur du plus long refus
}
def comps(b):
    C={}
    for h in ss.k2_gather_subobject_data_for_blueprint(b):
        d=ss.k2_find_subobject_data_from_handle(h);o=L.get_object(d)
        if o and isinstance(o,u.SceneComponent):C[str(L.get_variable_name(d))]=(h,o)
    return C
for n in os.environ.get('BP',','.join(R)).split(','):
    w,h,size,loc,sup=R[n];b=u.load_asset('/Game/Blueprints/'+n);C=comps(b);lh,lab=C['Label'];v=min(2.4,h*.1)
    P=[('Tole','Cube',(-.8,0,0),(1.2,w,h),tole)]+[('Bord'+k,'Cube',(-.4,y,z),(2,a,c),tole) for k,y,z,a,c in(('H',0,h/2,w+1.4,1.2),('B',0,-h/2,w+1.4,1.2),('G',-w/2,0,1.2,h),('D',w/2,0,1.2,h))]
    P+=[('Vis%d'%i,'Sphere',(-.1,a*(w/2-3),c*(h/2-2.6)),(1.2,v,v),acier) for i,(a,c) in enumerate(((-1,1),(1,1),(-1,-1),(1,-1)))]
    P+=[('Support%d'%i,'Cube',q[:3],q[3:],acier) for i,q in enumerate(sup)]
    for k,mesh,p,d,m in P:
        if k in C:o=C[k][1]
        else:
            x,f=ss.add_new_subobject(u.AddNewSubobjectParams(parent_handle=lh,new_class=u.StaticMeshComponent,blueprint_context=b));assert not str(f),f
            ss.rename_subobject(x,k);o=L.get_object(ss.k2_find_subobject_data_from_handle(x))
        for a,c in(('static_mesh',u.load_asset(BS+mesh)),('relative_location',V(*p)),('relative_scale3d',V(*[q/100 for q in d])),('cast_shadow',k in('Tole','Support0','Support1')),('override_materials',[m])):o.set_editor_property(a,c)
        o.set_collision_profile_name('NoCollision')
    for a,c in(('relative_location',loc),('world_size',size),('x_scale',.86),('text_material',encre),('horizontal_alignment',u.HorizTextAligment.EHTA_CENTER),('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)):lab.set_editor_property(a,c)
    assert u.BlueprintEditorLibrary.compile_blueprint(b) is not False;assert u.EditorAssetLibrary.save_loaded_asset(b,False);print('LK plaque',n,len(P))
print('LK PASS plq_bp');u.SystemLibrary.quit_editor()
