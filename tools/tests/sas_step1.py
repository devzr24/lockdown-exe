# Signal du sas en B3, etape 1 : BP_SasSignal (lampe Megakit, plaque d'etat, bouton de paiement). Rouge hors tension, ambre pendant le maintien, vert une fois ouvert ; l'etat est aussi ecrit. Lit GS.ExitPowered et ManualExitRemaining par OnStateChanged, ne decide rien. A lancer sur une copie.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
MEL=u.MaterialEditingLibrary;D='/Game/LOCKDOWN/Props/Sas';AT=u.AssetToolsHelpers.get_asset_tools();SG='/Game/LOCKDOWN/Environment/Exterior/Signs/'
C_={'Rouge':(1,.05,.03),'Ambre':(1,.45,.04),'Vert':(.08,1,.25)}
for n,c in C_.items():
    p=D+'/M_Sas_'+n
    if A.does_asset_exist(p):continue
    m=AT.create_asset('M_Sas_'+n,D,u.Material,u.MaterialFactoryNew())
    for f,pr in((.5,u.MaterialProperty.MP_BASE_COLOR),(2.5,u.MaterialProperty.MP_EMISSIVE_COLOR)):
        e=MEL.create_material_expression(m,u.MaterialExpressionConstant3Vector,-400,0);e.set_editor_property('constant',u.LinearColor(*[v*f for v in c],1));MEL.connect_material_property(e,'',pr)
    MEL.recompile_material(m);assert A.save_loaded_asset(m,False)
b=newbp('BP_SasSignal');c=Ctx(b)
def mesh(n,path,loc,sc=(1,1,1),rot=(0,0,0),mat=None):
    k=c.comp(u.StaticMeshComponent,n)
    for a,v in(('static_mesh',u.load_asset(path)),('mobility',u.ComponentMobility.MOVABLE),('relative_location',V(*loc)),('relative_rotation',u.Rotator(pitch=rot[0],yaw=rot[1],roll=rot[2])),('relative_scale3d',V(*sc))):k.set_editor_property(a,v)
    if mat:k.set_material(0,u.load_asset(mat))
    k.set_collision_profile_name('NoCollision');return k
BS='/Engine/BasicShapes/';PL='/Game/LOCKDOWN/Environment/Megakit/Props/Prop_Light_Wide'
# origine de l'acteur : (3000, 1170, 372), lampe existante au-dessus de la porte B4
v=mesh('Verre',PL,(0,0,0),rot=(0,-90,0));SL=[str(x) for x in v.get_material_slot_names()];IX=next((i for i,x in enumerate(v.get_materials()) if x and 'ight' in x.get_name()),0);print('LK verre',SL,[x.get_name() for x in v.get_materials() if x],IX)
mesh('Tole',BS+'Cube',(0,-27,-106),(2.1,.012,.3),mat=SG+'M_ExtPlaque');mesh('Bouton',BS+'Cylinder',(-326,-51,-186),(.16,.16,.06),(0,0,90),D+'/M_Sas_Rouge')
t=txtcomp(c,'Label',V(0,-28.2,-106),u.Rotator(pitch=0,yaw=-90,roll=0),17,u.Color(r=255,g=255,b=255,a=255))
for a,x in(('text_material',u.load_asset(SG+'M_ExtPlaqueTexteNet')),('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER),('x_scale',.86)):t.set_editor_property(a,x)
l=c.comp(u.PointLightComponent,'Lampe')
for a,x in(('relative_location',V(0,-30,-14)),('intensity_units',u.LightUnits.LUMENS),('intensity',float(os.environ.get('LUM','900'))),('attenuation_radius',620.0),('cast_shadows',False),('light_color',u.Color(r=255,g=40,b=25,a=255))):l.set_editor_property(a,x)
basics(b);func(b,'Refresh');save(b)
g=graph(b,'Refresh');clean(g);e=entry(g);P=sv(g,'ExitPowered');M=calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')
cat=lambda a,x:strcall(g,'Concat_StrStr',A=a,B=x);sec=strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=sv(g,'ManualExitRemaining')))
tx=calc(g,'SelectString',A='OUVERT · PASSAGE LIBRE',B=calc(g,'SelectString',A=cat('OUVERTURE EN COURS · ',cat(sec,' S')),B='FERMÉ · HORS TENSION',bPickA=M),bPickA=P)
s=settext(g,'Label',tx);seq(e,s);b1=branch(g,P);seq(s,b1);b2=branch(g,M);seq(b1,b2,'else')
def etat(col,mat,bouton):
    R=[lightcolor(g,'Lampe',tuple(str(q) for q in col))]
    for n,i,m in(('Verre',IX,mat),('Bouton',0,bouton)):
        k=pcall(g,'/Script/Engine.PrimitiveComponent:SetMaterial',self=comp_(g,n));val(k,'ElementIndex',i);val(k,'Material','%s/M_Sas_%s.M_Sas_%s'%(D,m,m));R.append(k)
    return R
go(g,b1,etat((.12,1,.3),'Vert','Vert'));go(g,b2,etat((1,.5,.06),'Ambre','Rouge'));go(g,b2,etat((1,.07,.04),'Rouge','Rouge'),'else')
layout(g,e);save(b);eventgraph(b,'sas');assert B.compile_blueprint(b);save(b);print('LK PASS sas_step1');u.SystemLibrary.quit_editor()
