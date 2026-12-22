# Platine du sas : BP_ExitPanel affiche une jauge pendant le maintien et les libelles exacts des deux commandes. Tout vient de GS.ManualExitRemaining par OnStateChanged ; aucune regle ne change. A lancer sur une copie, apres sas_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_ExitPanel');g=graph(b,'Refresh');assert not any(n.get_node_title()=='Get Jauge' for n in g.list_all_nodes()),'deja applique'
c=Ctx(b);L0,Y0,Z0=70.0,-5.4,-23.5   # longueur ; le lecteur voit +X a gauche : la jauge part de x = 17 + L0/2
for n,y,ep,m in(('JaugeFond',Y0,.6,'/Game/LOCKDOWN/Props/Lampe/M_Lampe_Noir'),('Jauge',Y0-.7,.6,'/Game/LOCKDOWN/Props/Sas/M_Sas_Ambre')):
    k=c.comp(u.StaticMeshComponent,n);h=4.2 if n=='JaugeFond' else 3.0
    for a,v in(('static_mesh',u.load_asset('/Engine/BasicShapes/Cube')),('mobility',u.ComponentMobility.MOVABLE),('relative_location',V(17,y,Z0)),('relative_scale3d',V((L0+1.2)/100 if n=='JaugeFond' else .001,ep/100,h/100)),('cast_shadow',False),('visible',False)):k.set_editor_property(a,v)
    k.set_material(0,u.load_asset(m));k.set_collision_profile_name('NoCollision')
save(b);g=graph(b,'Refresh');e=entry(g)
def texte(vieux,neuf,pin):
    R=[(n,p) for n in g.list_all_nodes() for p in n.list_input_pins() if str(p.get_pin_name())==pin and not p.list_connected_pins() and str(p.get_pin_value())==vieux]
    assert len(R)==1,(vieux,len(R));assert R[0][1].set_pin_value(neuf)
texte('E : ALIMENTER · ','E · ALIMENTER · ','A');texte(' u',' UNITÉS','B');texte('MAINTENIR E : ','MAINTENIR E · ','A');texte(' s · GRATUIT',' s','B')
# platine manuelle, sas ouvert : meme mention que l'autre plaque
m=next(n for n in g.list_all_nodes() if n.get_node_title()=='Get Cmd');st=next(n for n in g.list_all_nodes() if inp(n,'self').is_valid() and inp(n,'self').list_connected_pins() and inp(n,'self').list_connected_pins()[0].get_owning_node()==m and inp(n,'Value').is_valid())
up=lambda n,p:inp(n,p).list_connected_pins()[0].get_owning_node();sel=up(up(st,'Value'),'InString');man=up(sel,'B');assert not inp(man,'A').list_connected_pins();val(man,'A','PASSAGE OUVERT')
P=sv(g,'ExitPowered');R_=sv(g,'ManualExitRemaining');q=getv(g,'ManualExitSeconds',gm);put(q,'self',gval(g,'Rules'))
manuel=calc(g,'BooleanAND',A=not_(g,strcall(g,'EqualEqual_StrStr',A=gval(g,'Mode'),B='PAY')),B=not_(g,P));cours=calc(g,'BooleanAND',A=manuel,B=calc(g,'Greater_DoubleDouble',A=R_,B='0'))
f=calc(g,'SafeDivide',A=R_,B=src(q,'ManualExitSeconds'));part=lambda plein,vide:calc(g,'Lerp',A=str(plein),B=str(vide),Alpha=f)   # f : part de temps restante
def vis(n,v):k=pcall(g,'/Script/Engine.SceneComponent:SetVisibility',self=comp_(g,n));put(k,'bNewVisibility',v);return k
s=pcall(g,'/Script/Engine.SceneComponent:SetRelativeScale3D',self=comp_(g,'Jauge'));put(s,'NewScale3D',calc(g,'MakeVector',X=part(L0/100,.003),Y='0.006',Z='0.03'))
l=pcall(g,'/Script/Engine.SceneComponent:K2_SetRelativeLocation',self=comp_(g,'Jauge'));put(l,'NewLocation',calc(g,'MakeVector',X=part(17.0,17+L0/2),Y=str(Y0-.7),Z=str(Z0)))
t=e.find_then_pin();z=t.list_connected_pins()[0];t.break_pin_links();x=vis('Jauge',cours);go(g,e,[vis('JaugeFond',manuel),s,l,x]);link(x.find_then_pin(),z)
layout(g,e);assert B.compile_blueprint(b);save(b);print('LK PASS sas_step5');u.SystemLibrary.quit_editor()
