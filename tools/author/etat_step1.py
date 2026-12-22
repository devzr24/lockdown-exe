# WBP_Hud : bloc d'etat (haut droite) aligne a gauche, filet vert, jauges de nuit, de sauves (5 cases) et de reserve. Textes et regles inchanges.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
T=Tree('WBP_Hud');w=T.w;root=T.get('Root');HID=u.SlateVisibility.HIT_TEST_INVISIBLE;J=u.TextJustify
assert u.find_object(T.t,'EtatExplo') is None,'deja applique'
R=lambda parent,v,x,y,wd,h,z=0:(parent.add_child(v) if v.get_parent()!=parent else None,v.slot.set_anchors(u.Anchors(minimum=u.Vector2D(1,0),maximum=u.Vector2D(1,0))),v.slot.set_alignment(u.Vector2D(0,0)),v.slot.set_auto_size(False),v.slot.set_offsets(u.Margin(x,y,wd,h)),v.slot.set_z_order(z))
X0,W0=-424,380;X,W=X0+22,W0-42      # fond, puis colonne de texte
bg=T.get('StatusBg');R(root,bg,X0,36,W0,118,-1);bg.set_brush(brush(BG,radius=0,alpha=.8));bg.set_padding(u.Margin(0,0,0,0))
fil=T.make(u.Border,'StatusFilet');fil.set_brush(brush(MINT,radius=0));fil.set_brush_color(u.LinearColor(1,1,1,1));fil.set_padding(u.Margin(4,0,0,0));bg.add_child(fil);fil.slot.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_LEFT);fil.slot.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_FILL)
for n,y,h in(('TimeText',44,34),('SavedText',97,26),('EnergyText',135,26)):
    t=T.get(n);R(root,t,X,y,W,h);t.set_editor_property('justification',J.LEFT)
def bar(parent,n,x,y,wd,h,color):
    b=T.make(u.ProgressBar,n,True);s=b.get_editor_property('widget_style')
    s.set_editor_property('background_image',brush(LINE,radius=0,alpha=.75));s.set_editor_property('fill_image',brush('#ffffff',radius=0));b.set_editor_property('widget_style',s)
    b.set_fill_color_and_opacity(col(color));b.set_percent(1.0);b.set_visibility(HID);R(parent,b,x,y,wd,h);return b
bar(root,'NightBar',X,81,W,5,MINT)
L=T.layer(root,'EtatExplo',z=-1,hidden=True);b=T.make(u.Border,'EtatFond');b.set_brush(brush(BG,radius=0,alpha=.8));b.set_brush_color(u.LinearColor(1,1,1,1));R(L,b,X0,154,W0,34,-1)
f=T.make(u.Border,'EtatFilet');f.set_brush(brush(MINT,radius=0));f.set_brush_color(u.LinearColor(1,1,1,1));R(L,f,X0,154,4,34)
P5=100;bar(L,'SavedBar',X+W-P5,103,P5,14,MINT)
for i in range(1,5):
    s=T.make(u.Border,'SavedSep%d'%i);s.set_brush(brush(BG,radius=0));s.set_brush_color(u.LinearColor(1,1,1,1));R(L,s,X+W-P5+i*20-2,103,4,14,1)
bar(L,'EnergyBar',X,167,W,9,AMBER);assert B.compile_blueprint(w)
g=graph(w,'Refresh');N=g.list_all_nodes()
def setter(title,widget):return next(n for n in N if n.get_node_title().startswith(title) and inp(n,'self').list_connected_pins() and inp(n,'self').list_connected_pins()[0].get_owning_node().get_node_title()=='Get '+widget)
def up(n,p):q=inp(n,p).list_connected_pins()[0];return src(q.get_owning_node(),str(q.get_pin_name()))
tv=setter('SetVisibility','TimeText');sv_=setter('SetVisibility','SavedText');gmn=getter(g,gm)
F=lambda a,b_:calc(g,'FClamp',Value=calc(g,'Divide_DoubleDouble',A=a,B=calc(g,'FMax',A=b_,B='1.0')),Min='0.0',Max='1.0')
rate=lambda n,v:ui(g,'ProgressBar','SetPercent',widgetmember(g,n),InPercent=v)
nxt=tv.find_then_pin().list_connected_pins()[0].get_owning_node();rules=src(gmn,'ReturnValue')
seqn=[gmn,rate('NightBar',F(sv(g,'Remaining'),of(g,gm,'NightLengthSeconds',rules))),rate('SavedBar',F(calc(g,'Conv_IntToDouble',InInt=sv(g,'ArrivedCount')),'5.0')),rate('EnergyBar',F(sv(g,'Energy'),of(g,gm,'MaxEnergy',rules)))]
by=call(g,K+'Conv_IntToByte');put(by,'InInt',calc(g,'SelectInt',A='3',B='1',bPickA=sv(g,'ExploActive')))
en=paste(g,'CastByteToEnum','Enum="/Script/CoreUObject.Enum\'/Script/UMG.ESlateVisibility\'"\nbSafe=True');put(en,next(str(p.get_pin_name()) for p in en.list_input_pins()),src(by,'ReturnValue'))
v1=ui(g,'Widget','SetVisibility',widgetmember(g,'EtatExplo'),InVisibility=src(en,next(str(p.get_pin_name()) for p in en.list_output_pins())))
v2=ui(g,'Widget','SetVisibility',widgetmember(g,'NightBar'),InVisibility=up(tv,'InVisibility'))
before(g,nxt,seqn+[v1,v2]);layout(g,entry(g));assert B.compile_blueprint(w);T.save();print('LK PASS etat_step1');u.SystemLibrary.quit_editor()
