# Course, etape 2 : BP_FPPawn. Maj gauche ou droite (maintenir) et clic du stick gauche (jusqu'a l'arret) demandent la course au GameMode ; vitesse, bruit de pas et souffle suivent GS.Running et GS.Winded (OnStateChanged, minuteur, sans Tick). A lancer sur une copie, apres run_step0 et 1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
b=u.load_asset('/Game/Blueprints/BP_FPPawn');assert 'CourseSuivre' not in map(str,B.list_graph_names(b)),'deja applique'
g=graph(b)
for n,t,v in(('CourseBruitActif','bool','false'),('CoursePas','int','0')):assert g.add_member_variable(n,Bt(t),v),n
for n in('CourseSuivre','CourseBruit'):func(b,n)
assert B.compile_blueprint(b);A_='/Game/LOCKDOWN/Audio/Player/'
g=graph(b,'CourseSuivre');e=entry(g);r=getter(g,gs);m=getter(g,gm);S_=lambda v:of(g,gs,v,src(r,'ReturnValue'))
mv=g.add_set_member_variable_node('MaxWalkSpeed','/Script/Engine.CharacterMovementComponent');cm=getv(g,'CharacterMovement');put(mv,'self',src(cm,'CharacterMovement'))
put(mv,'MaxWalkSpeed',calc(g,'SelectFloat',A=of(g,gm,'RunSpeed',src(m,'ReturnValue')),B=of(g,gm,'WalkSpeed',src(m,'ReturnValue')),bPickA=S_('Running')))
br=branch(g,both(g,calc(g,'BooleanOR',A=S_('Running'),B=S_('Winded')),not_(g,gval(g,'CourseBruitActif'))));go(g,e,[r,m,mv,br]);go(g,br,[gset(g,'CourseBruitActif','true'),gset(g,'CoursePas','0'),call(g,yfunc(b,'CourseBruit'))]);layout(g,e)
g=graph(b,'CourseBruit');e=entry(g);r=getter(g,gs);S_=lambda v:of(g,gs,v,src(r,'ReturnValue'))
def son(n,vol,pitch):p=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(p,'Sound',A_+n+'.'+n);put(p,'VolumeMultiplier',vol);put(p,'PitchMultiplier',pitch);return p
on=branch(g,calc(g,'BooleanOR',A=S_('Running'),B=S_('Winded')));go(g,e,[r,on]);seq(on,gset(g,'CourseBruitActif','false'),'else')
c=branch(g,S_('Running'));seq(on,c);p=son('SW_Pas','0.4',calc(g,'RandomFloatInRange',Min='0.9',Max='1.08'));seq(c,p)
# souffle un pas sur quatre, plus fort quand l'endurance baisse
q=branch(g,calc(g,'EqualEqual_IntInt',A=calc(g,'Percent_IntInt',A=gval(g,'CoursePas'),B='4'),B='3'));seq(p,q);seq(c,q,'else')
s=son('SW_Souffle',calc(g,'SelectFloat',A='0.8',B=calc(g,'Lerp',A='0.65',B='0.15',Alpha=S_('Stamina')),bPickA=S_('Winded')),calc(g,'SelectFloat',A='0.92',B='1.08',bPickA=S_('Winded')));seq(q,s)
i=gset(g,'CoursePas',calc(g,'Add_IntInt',A=gval(g,'CoursePas'),B='1'));seq(s,i);link(out(q,'else'),inp(i,'execute'));seq(i,timer(g,'CourseBruit','0.31'));layout(g,e);assert B.compile_blueprint(b)
g=graph(b)
def demande(ev,pin,w,st):r=getter(g,gm);k=selfcall(g,'SetRunWanted');put(k,'self',src(r,'ReturnValue'));val(k,'Wanted',w);val(k,'Sticky',st);wire(ev,pin,r,'execute');seq(r,k)
for k in('LeftShift','RightShift'):ev=paste(g,'InputKey','InputKey=%s'%k);demande(ev,'Pressed','true','false');demande(ev,'Released','false','false');print('LK touche',ev.get_node_title())
ev=paste(g,'InputKey','InputKey=Gamepad_LeftThumbstick');demande(ev,'Pressed','true','true');print('LK touche',ev.get_node_title())
last=next(n for n in g.list_all_nodes() if n.get_node_title()=='LampeSuivre');seq(last,call(g,yfunc(b,'CourseSuivre')))
assert B.compile_blueprint(b);save(b);print('LK PASS run_step2');u.SystemLibrary.quit_editor()
