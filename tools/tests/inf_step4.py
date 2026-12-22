# A lancer sur une copie du projet, puis reporter (deps.py). Infectes : fondu d'apparition par le materiau (heure de debut, sans Tick) et lueur pale limitee a eux (canal d'eclairage 1). Rejouable.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
MEL,EAL=u.MaterialEditingLibrary,u.EditorAssetLibrary;D='/Game/LOCKDOWN/Characters/Infectes/'
if not EAL.does_asset_exist(D+'M_Infecte'):
    m=EAL.duplicate_asset('/Game/LOCKDOWN/Characters/Civils/M_Civil',D+'M_Infecte');X=lambda c,x,y:MEL.create_material_expression(m,c,x,y)
    m.set_editor_property('blend_mode',u.BlendMode.BLEND_MASKED)
    t=X(u.MaterialExpressionTime,-1100,500);d=X(u.MaterialExpressionScalarParameter,-1100,600);d.set_editor_property('parameter_name','Debut');d.set_editor_property('default_value',-100.0)
    f=X(u.MaterialExpressionScalarParameter,-1100,700);f.set_editor_property('parameter_name','Duree');f.set_editor_property('default_value',2.5)
    s=X(u.MaterialExpressionSubtract,-900,520);q=X(u.MaterialExpressionDivide,-750,560);k=X(u.MaterialExpressionSaturate,-620,560);c=X(u.MaterialExpressionMaterialFunctionCall,-450,560)
    c.set_editor_property('material_function',u.load_asset('/Engine/Functions/Engine_MaterialFunctions02/Utility/DitherTemporalAA'))
    for a,o,b_,i in((t,'',s,'A'),(d,'',s,'B'),(s,'',q,'A'),(f,'',q,'B'),(q,'',k,''),(k,'',c,'Alpha Threshold')):assert MEL.connect_material_expressions(a,o,b_,i),(i,)
    assert MEL.connect_material_property(c,'Result',u.MaterialProperty.MP_OPACITY_MASK);MEL.recompile_material(m);assert EAL.save_loaded_asset(m,False)
m=u.load_asset(D+'M_Infecte')
for k in 'AB':
    for i in(0,1):
        mi=u.load_asset(D+'Infecte_%s/MI_Infecte_%s_%d'%(k,k,i));tx=MEL.get_material_instance_texture_parameter_value(mi,'Couleur');MEL.set_material_instance_parent(mi,m);MEL.set_material_instance_texture_parameter_value(mi,'Couleur',tx);MEL.update_material_instance(mi);assert EAL.save_loaded_asset(mi,False);print('LK',mi.get_name(),tx.get_name())
b=u.load_asset('/Game/Blueprints/BP_Infecte');c=Ctx(b);L=u.SubobjectDataBlueprintFunctionLibrary;C={}
for h in ss_.k2_gather_subobject_data_for_blueprint(b):
    d=ss_.k2_find_subobject_data_from_handle(h);o=L.get_object(d)
    if isinstance(o,u.SceneComponent):C[str(L.get_variable_name(d))]=o
ch=lambda *v:u.LightingChannels(channel0=v[0],channel1=v[1],channel2=False)
C['Corps'].set_editor_property('lighting_channels',ch(True,True))
l=C.get('Lueur') or c.comp(u.PointLightComponent,'Lueur')
for k,v in(('relative_location',V(95,25,175)),('intensity_units',u.LightUnits.LUMENS),('intensity',float(os.environ.get('LUM','100'))),('light_color',u.Color(r=205,g=225,b=200,a=255)),('attenuation_radius',260.0),('cast_shadows',False),('lighting_channels',ch(False,True)),('affects_world',True),('indirect_lighting_intensity',0.0),('volumetric_scattering_intensity',0.0)):l.set_editor_property(k,v)
B.compile_blueprint(b);g=graph(b,'Refresh')
if not any('Scalar' in n.get_node_title() for n in g.list_all_nodes()):
    pl=next(n for n in g.list_all_nodes() if n.get_node_title()=='Play')
    p=call(g,'/Script/Engine.MeshComponent:SetScalarParameterValueOnMaterials');put(p,'self',comp_(g,'Corps'));val(p,'ParameterName','Debut');put(p,'ParameterValue',src(call(g,'/Script/Engine.GameplayStatics:GetTimeSeconds'),'ReturnValue'));before(g,pl,[p]);layout(g,entry(g))
assert B.compile_blueprint(b);save(b);print('LK PASS inf_step4');u.SystemLibrary.quit_editor()
