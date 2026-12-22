# Lampe torche, etape 2 : BP_FPPawn, projecteur Lampe fixe a la camera ; F ou X (manette) appelle GM.ToggleLamp ; le faisceau suit GS.LampOn (OnStateChanged). A lancer sur une copie, apres lampe_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_FPPawn');assert 'LampeSuivre' not in map(str,B.list_graph_names(b)),'deja applique'
SS=u.get_engine_subsystem(u.SubobjectDataSubsystem);L=u.SubobjectDataBlueprintFunctionLibrary;hs=SS.k2_gather_subobject_data_for_blueprint(b)
cam=next(h for h in hs if isinstance(L.get_object(SS.k2_find_subobject_data_from_handle(h)),u.CameraComponent))
h,fail=SS.add_new_subobject(u.AddNewSubobjectParams(parent_handle=cam,new_class=u.SpotLightComponent,blueprint_context=b));assert not str(fail),fail
SS.rename_subobject(h,'Lampe');l=L.get_object(SS.k2_find_subobject_data_from_handle(h))
for k,v in(('relative_location',u.Vector(12,14,-16)),('relative_rotation',u.Rotator(pitch=1,yaw=-1,roll=0)),('intensity_units',u.LightUnits.UNITLESS),('use_inverse_squared_falloff',False),('light_falloff_exponent',2.0),('intensity',float(os.environ.get('LUM','28'))),('light_color',u.Color(r=255,g=244,b=222,a=255)),('attenuation_radius',3000.0),('inner_cone_angle',11.0),('outer_cone_angle',26.0),('cast_shadows',True),('volumetric_scattering_intensity',0.3),('visible',False)):l.set_editor_property(k,v)
assert B.compile_blueprint(b);func(b,'LampeSuivre');assert B.compile_blueprint(b)
g=graph(b,'LampeSuivre');e=entry(g);r=getter(g,gs);n=call(g,'/Script/Engine.SceneComponent:SetVisibility');put(n,'self',src(getv(g,'Lampe'),'Lampe'));put(n,'bNewVisibility',of(g,gs,'LampOn',src(r,'ReturnValue')));go(g,e,[r,n]);layout(g,e);assert B.compile_blueprint(b)
g=graph(b);N=g.list_all_nodes()
for k in('F','Gamepad_FaceButton_Left'):
    ev=paste(g,'InputKey','InputKey=%s'%k);r=getter(g,gm);t=selfcall(g,'ToggleLamp');put(t,'self',src(r,'ReturnValue'));wire(ev,'Pressed',r,'execute');seq(r,t);print('LK touche',ev.get_node_title())
last=next(n for n in N if n.get_node_title()=='Set Timer by Function Name');gsn,bind,ev=on_state(g,'OnLampe');seq(ev,call(g,yfunc(b,'LampeSuivre')));go(g,last,[gsn,bind])
assert B.compile_blueprint(b);save(b);print('LK PASS lampe_step2');u.SystemLibrary.quit_editor()
