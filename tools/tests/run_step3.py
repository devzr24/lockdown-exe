# Course, etape 3 : jauge d'endurance au HUD (sous le cadre d'etat, seulement la nuit et si elle n'est pas pleine) et lignes de l'ecran Commandes (menu et pause). A lancer sur une copie, apres run_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
T=Tree('WBP_Hud');w=T.w;root=T.get('Root');assert u.find_object(T.t,'CourseExplo') is None,'deja applique'
L=T.layer(root,'CourseExplo',z=-1,hidden=True);Y=196
def R(v,x,y,wd,h,z=0):
    if v.get_parent()!=L:L.add_child(v)
    s=v.slot;a=u.Vector2D(1,0);s.set_anchors(u.Anchors(minimum=a,maximum=a));s.set_alignment(u.Vector2D(0,0));s.set_auto_size(False);s.set_offsets(u.Margin(x,y,wd,h));s.set_z_order(z)
b=T.make(u.Border,'CourseFond');b.set_brush(brush(BG,radius=0,alpha=.8));b.set_brush_color(u.LinearColor(1,1,1,1));R(b,-424,Y,380,34,-1)
f=T.make(u.Border,'CourseFilet');f.set_brush(brush(AMBER,radius=0));f.set_brush_color(u.LinearColor(1,1,1,1));R(f,-424,Y,4,34)
t=T.make(u.TextBlock,'CourseText',True);T.style(t,16,INK,mono=True);t.set_text('Endurance');R(t,-402,Y+4,150,28)
p=T.make(u.ProgressBar,'CourseBar',True);p.set_editor_property('widget_style',T.get('EnergyBar').get_editor_property('widget_style'));p.set_fill_color_and_opacity(col(AMBER));p.set_percent(1.0);R(p,-246,Y+13,182,9)
assert B.compile_blueprint(w);g=graph(w,'Refresh');e=entry(g);th=e.find_then_pin();first=th.list_connected_pins()[0];th.break_pin_links()
nuit=both(g,both(g,sv(g,'ExploActive'),sv(g,'ShiftStarted')),both(g,not_(g,sv(g,'Finished')),calc(g,'Less_DoubleDouble',A=sv(g,'Stamina'),B='0.99')))
on=branch(g,nuit);seq(e,on);off=vis(g,'CourseExplo',False);seq(on,off,'else')
pc_=ui(g,'ProgressBar','SetPercent',widgetmember(g,'CourseBar'),InPercent=sv(g,'Stamina'))
lin=lambda h:'(R=%.4f,G=%.4f,B=%.4f,A=1.0)'%((lambda c:(c.r,c.g,c.b))(col(h)))
cl=ui(g,'ProgressBar','SetFillColorAndOpacity',widgetmember(g,'CourseBar'),InColor=calc(g,'SelectColor',A=lin(RED),B=lin(AMBER),bPickA=sv(g,'Winded')))
tx=settext(g,'CourseText',calc(g,'SelectString',A='Essoufflé',B='Endurance',bPickA=sv(g,'Winded')))
x=go(g,on,[vis(g,'CourseExplo',True),pc_,cl,tx]);link(out(x,'then'),first);link(out(off,'then'),first);layout(g,e);assert B.compile_blueprint(w);T.save()
for n in('WBP_MainMenu','WBP_Pause'):
    T=Tree(n)
    for i in(0,4):T.get('CmdText%d'%i).set_text(COMMANDS[i][1])
    T.save();print('LK commandes',n)
print('LK PASS run_step3');u.SystemLibrary.quit_editor()
