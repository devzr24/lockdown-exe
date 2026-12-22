# Lampe a ramasser, etape 2 : BP_LampeSol (formes du moteur, sans source externe), prise par E comme l'interphone, invite. Ne decide rien : appelle GM.TakeLamp. A lancer sur une copie, apres torche_step1.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
MEL=u.MaterialEditingLibrary;D='/Game/LOCKDOWN/Props/Lampe';AT=u.AssetToolsHelpers.get_asset_tools();M={}
for n,col,ru,em in(('M_Lampe_Jaune',(.55,.32,.02),.45,0),('M_Lampe_Noir',(.015,.015,.017),.6,0),('M_Lampe_Verre',(.9,.85,.7),.15,1.5)):
    if not A.does_asset_exist(D+'/'+n):
        m=AT.create_asset(n,D,u.Material,u.MaterialFactoryNew());c=MEL.create_material_expression(m,u.MaterialExpressionConstant3Vector,-400,0);c.set_editor_property('constant',u.LinearColor(*col,1));MEL.connect_material_property(c,'',u.MaterialProperty.MP_BASE_COLOR)
        r=MEL.create_material_expression(m,u.MaterialExpressionConstant,-400,200);r.set_editor_property('r',ru);MEL.connect_material_property(r,'',u.MaterialProperty.MP_ROUGHNESS)
        if em:e=MEL.create_material_expression(m,u.MaterialExpressionConstant3Vector,-400,300);e.set_editor_property('constant',u.LinearColor(*[v*em for v in col],1));MEL.connect_material_property(e,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
        MEL.recompile_material(m);assert A.save_loaded_asset(m,False)
    M[n]=u.load_asset(D+'/'+n)
b=newbp('BP_LampeSol');c=Ctx(b);CY=u.load_asset('/Engine/BasicShapes/Cylinder')
# couchee selon X, tete vers +X, rayon de la tete 3,6 cm
for n,x,r,l,m in(('Corps',-3,2.2,15,'M_Lampe_Jaune'),('Bague',-6,2.45,3,'M_Lampe_Noir'),('Culot',-11.5,2.4,2.5,'M_Lampe_Noir'),('Tete',7,3.6,6,'M_Lampe_Noir'),('Verre',10.1,3.1,.5,'M_Lampe_Verre')):
    k=c.comp(u.StaticMeshComponent,n)
    for a,v in(('static_mesh',CY),('mobility',u.ComponentMobility.MOVABLE),('relative_location',V(x,0,3.6)),('relative_rotation',u.Rotator(pitch=90,yaw=0,roll=0)),('relative_scale3d',V(r/50,r/50,l/100))):k.set_editor_property(a,v)
    k.set_material(0,M[m]);k.set_collision_profile_name('NoCollision')
h=c.comp(u.BoxComponent,'Hit');h.set_editor_property('box_extent',V(24,18,16));h.set_editor_property('relative_location',V(0,0,8))
h.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY);h.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE);h.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
l=c.comp(u.PointLightComponent,'Halo')
for k,v in(('relative_location',V(22,0,16)),('intensity_units',u.LightUnits.LUMENS),('intensity',90.0),('attenuation_radius',130.0),('cast_shadows',False),('light_color',u.Color(r=255,g=225,b=170,a=255))):l.set_editor_property(k,v)
basics(b)
for n in('Refresh','Interact'):func(b,n)
save(b)
g=graph(b,'Refresh');clean(g);e=entry(g);q=call(g,'/Script/Engine.Actor:SetActorHiddenInGame');put(q,'bNewHidden',sv(g,'HasLamp'));k=call(g,'/Script/Engine.Actor:SetActorEnableCollision');put(k,'bNewActorEnableCollision',not_(g,sv(g,'HasLamp')));go(g,e,[q,k]);layout(g,e)
g=graph(b,'Interact');clean(g);e=entry(g);r=call(g,yfunc(gm,'TakeLamp'));put(r,'self',gval(g,'Rules'));go(g,e,[r]);layout(g,e);save(b);eventgraph(b,'lampe');assert B.compile_blueprint(b);save(b)
CL='TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%b.generated_class().get_path_name();AS=lambda n:src(n,[str(p.get_pin_name()) for p in n.list_output_pins() if str(p.get_pin_name()).startswith('As')][0])
# prise : apres BP_Intercom dans PointerPress
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerPress');T=[n for n in g.list_all_nodes() if n.get_node_title().startswith('Cast To BP_')];assert not any('BP_LampeSol' in n.get_node_title() for n in T)
la=next(n for n in T if 'BP_Intercom' in n.get_node_title());obj=inp(la,'Object').list_connected_pins()[0];pf=out(la,'CastFailed');tg=pf.list_connected_pins();pf.break_pin_links()
cs=paste(g,'DynamicCast',CL);link(obj,inp(cs,'Object'));link(pf,inp(cs,'execute'));ia=call(g,yfunc(b,'Interact'));put(ia,'self',AS(cs));seq(cs,ia);seq(ia,gset(g,'LeverHandled','true'))
for t in tg:link(out(cs,'CastFailed'),t)
assert B.compile_blueprint(fp);save(fp)
# invite
g=graph(gm,'UpdateFocusPrompt');la=next(n for n in g.list_all_nodes() if 'Cast To BP_Intercom' in n.get_node_title());pf=out(la,'CastFailed');tg=pf.list_connected_pins();pf.break_pin_links();e=entry(g)
cs=paste(g,'DynamicCast',CL);put(cs,'Object',src(e,'Target'));link(pf,inp(cs,'execute'));f=selfcall(g,'SetFocusState');put(f,'Text',calc(g,'SelectString',A='',B='E · Prendre la lampe',bPickA=sv(g,'HasLamp')));seq(cs,f)
for t in tg:link(out(cs,'CastFailed'),t)
layout(g,e);assert B.compile_blueprint(gm);save(gm);print('LK PASS torche_step2');u.SystemLibrary.quit_editor()
