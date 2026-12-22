# Attaque, etape 3 : WBP_Sequence affiche la capture (cri, voile rouge sauf Effets reduits, noir, texte) et leve le noir a la reprise ; WBP_Hud se masque. Camera du joueur, sans Tick. A lancer sur une copie, apres att_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from ui import add
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
T=Tree('WBP_Sequence');w=T.w;root=T.get('Root');assert u.find_object(T.t,'CaptureLayer') is None,'deja applique'
L=T.layer(root,'CaptureLayer',z=5,hidden=True)
def line(n,s,y,px,ink):
    t=T.make(u.TextBlock,n,True);T.style(t,px,ink,mono=True,center=True);t.set_text(s);L.add_child(t);k=t.slot;a=u.Vector2D(.5,.5);k.set_anchors(u.Anchors(minimum=a,maximum=a));k.set_alignment(u.Vector2D(.5,.5));k.set_auto_size(True);k.set_position(u.Vector2D(0,y))
line('CaptureText','Un infecté vous a attrapé',-26,26,RED);line('CapturePerte','Reprise au poste B1 · 30 s perdues',26,18,INK)
B.compile_blueprint(w);add(w,'Capturing',Bt('bool'));func(w,'CaptureNoir');assert B.compile_blueprint(w)
def fade(g,a,b,dur,color):
    f=call(g,'/Script/Engine.PlayerCameraManager:StartCameraFade');put(f,'self',src(call(g,'/Script/Engine.GameplayStatics:GetPlayerCameraManager'),'ReturnValue'))
    put(f,'FromAlpha',a);put(f,'ToAlpha',b);put(f,'Duration',dur);val(f,'Color',color);val(f,'bHoldWhenFinished','true');return f
BLACK='(R=0.0,G=0.0,B=0.0,A=1.0)';REDC='(R=0.35,G=0.0,B=0.0,A=1.0)'
g=graph(w,'CaptureNoir');e=entry(g);r=getter(g,gs);q=lambda v:of(g,gs,v,src(r,'ReturnValue'))
b=branch(g,q('Caught'));go(g,e,[r,b])
f1=fade(g,calc(g,'SelectFloat',A='0',B='0.6',bPickA=q('ReduceEffects')),'1','0.6',BLACK);go(g,b,[f1,vis(g,'CaptureLayer',True)]);layout(g,e)
g=graph(w,'Refresh');e=entry(g);N=g.list_all_nodes();r=next(n for n in N if n.get_class().get_name()=='K2Node_CallFunction' and str(inp(n,'ActorClass').get_pin_value()).find('GS_Lockdown')>=0 if inp(n,'ActorClass').is_valid())
q=lambda v:of(g,gs,v,src(r,'ReturnValue'))
old=next(n for n in N if n.get_node_title()=='Branch');oldf=next(n for n in N if n.get_node_title()=='StartCameraFade')
# epilogue lance a la fin d'une capture : le noir continue, sans eclair
sel=next(n for n in N if n.get_node_title()=='SelectFloat' and oldf in [c.get_owning_node() for c in out(n,'ReturnValue').list_connected_pins()] and 'FromAlpha' in [str(c.get_pin_name()) for c in out(n,'ReturnValue').list_connected_pins()])
put(sel,'A',calc(g,'SelectFloat',A='1',B='0',bPickA=gval(g,'Capturing')))
chg=branch(g,calc(g,'NotEqual_BoolBool',A=q('Caught'),B=gval(g,'Capturing')));seq(oldf,chg);seq(old,chg,'else')
st=gset(g,'Capturing',q('Caught'));seq(chg,st);on=branch(g,q('Caught'));seq(st,on)
cri=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(cri,'Sound','/Game/LOCKDOWN/Characters/Infectes/Audio/SW_Infecte_Cri.SW_Infecte_Cri')
red=branch(g,q('ReduceEffects'));go(g,on,[cri,red]);t1=timer(g,'CaptureNoir','0.5');seq(red,call(g,yfunc(w,'CaptureNoir')));go(g,red,[fade(g,'0','0.6','0.15',REDC),t1],'else')
off=vis(g,'CaptureLayer',False);seq(on,off,'else');dark=branch(g,q('SeqFade'));seq(off,dark);seq(dark,fade(g,'1','0','0.8',BLACK),'else')
layout(g,e);assert B.compile_blueprint(w);T.save()
# HUD de nuit masque pendant la capture : meme condition que pour les sequences
T=Tree('WBP_Hud');g=graph(T.w,'Refresh');n=next(n for n in g.list_all_nodes() if n.get_node_title()=='In Range (Integer)')
o=out(n,'ReturnValue').list_connected_pins();assert len(o)==1;o[0].break_pin_links();put(o[0].get_owning_node(),str(o[0].get_pin_name()),calc(g,'BooleanOR',A=src(n,'ReturnValue'),B=sv(g,'Caught')))
layout(g,entry(g));assert B.compile_blueprint(T.w);T.save();print('LK PASS att_step3');u.SystemLibrary.quit_editor()
