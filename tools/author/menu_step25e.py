# WBP_Intro (briefing) selon la maquette, valeurs lues dans le jeu
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from paste import paste
T=Tree('WBP_Intro');T.strip(['RootCanvas','StartGuided','StartFree'])
root=T.get('RootCanvas');T.backdrop(root,'T_UI_ScreenBackdrop')
M=T.layer(root,'MainLayer')
T.text(M,'Eyebrow','CONSIGNES / POSTE B1',64,48,500,22,15,AMBER,mono=True)
T.text(M,'Title','Prise de poste',64,76,600,70,54,INK,mono=True)
T.text(M,'TagText','',616,102,600,26,16,MINT,mono=True,right=True,var=True,anchor=(1,0))
# plan de l'aile : B6 B5 B4 / B1 B2 B3
T.box(M,'PlanPanel',64,158,540,262,PANEL,LINE,1,alpha=0.92)
X=(89,262,435);Y=(177,285);W_,H_=143,78
def bar(n,x,y,w,h):T.box(M,n,x,y,w,h,'#95adb7',radius=0)
bar('D65',X[0]+W_,Y[0]+38,30,3);bar('D54',X[1]+W_,Y[0]+38,30,3);bar('D12',X[0]+W_,Y[1]+38,30,3);bar('D23',X[1]+W_,Y[1]+38,30,3)
bar('D43',X[2]+70,Y[0]+H_,3,30)
import math
def dashed(n,x0,y0,x1,y1):
    L=math.hypot(x1-x0,y1-y0);a=math.degrees(math.atan2(y1-y0,x1-x0));i=0;d=0.0
    while d<L:
        t=(d+3)/L;cx=x0+(x1-x0)*t;cy=y0+(y1-y0)*t
        v=T.make(u.Border,'%s_%d'%(n,i));v.set_brush(brush('#95adb7',radius=0));v.set_brush_color(u.LinearColor(1,1,1,1))
        T.place(M,v,cx-3,cy-1,6,2);v.set_render_transform_angle(a);i+=1;d+=11
dashed('C15',X[0]+72,Y[1]+2,X[1]+72,Y[0]+H_-2);dashed('C63',X[0]+72,Y[0]+H_-2,X[2]+72,Y[1]+2)
zones=(('B6','Serveurs',0,0,'#1b343e','#516f79',INK),('B5','G2 · III',1,0,'#1b343e','#516f79',INK),('B4','Évacuation',2,0,'#1b3c3d',MINT,MINT),
       ('B1','Vous · Radios',0,1,'#1b343e',AMBER,INK),('B2','Foyer',1,1,'#3b2a30',RED,RED),('B3','G1 · II',2,1,'#1b343e','#516f79',INK))
for z,label,i,j,fill,line,ink in zones:
    T.box(M,'Zone'+z,X[i],Y[j],W_,H_,fill,line,1)
    T.text(M,'Zone%sName'%z,z,X[i]+12,Y[j]+10,120,30,22,ink,mono=True)
    T.text(M,'Zone%sText'%z,label,X[i]+12,Y[j]+45,124,24,15,ink)
T.text(M,'Legend','Trait plein · Porte   /   Pointillés · Conduit non franchissable',89,384,500,20,13,MUTED,mono=True)
for i in range(3):
    y=158+i*88
    T.box(M,'Step%d'%i,648,y,568,80,PANEL,alpha=0.69,radius=0)
    T.box(M,'Step%dAccent'%i,648,y,2,80,'#516e79',radius=0)
    T.text(M,'Head%d'%i,'',668,y+7,540,22,16,AMBER,bold=True,var=True)
    T.text(M,'Body%d'%i,'',668,y+31,540,46,14,INK,wrap=True,var=True)
def mode(btn,title,sub,x,primary):
    b=T.get(btn);T.skin(b,primary);T.place(M,b,x,444,564,106)
    lab=T.get(btn+'Label');T.style(lab,22,'#101719' if primary else INK,mono=True);lab.set_text(title)
    lab.remove_from_parent()
    col_=T.make(u.VerticalBox,btn+'Col');col_.add_child(lab)
    s=T.make(u.TextBlock,sub,True);T.style(s,15,'#101719' if primary else MUTED);col_.add_child(s);s.slot.set_padding(u.Margin(0,8,0,0))
    b.add_child(col_);col_.slot.set_padding(u.Margin(27,9,18,9))
    col_.slot.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_FILL);col_.slot.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER)
mode('StartGuided','Départ guidé','GuidedSub',64,True)
mode('StartFree','Départ libre','FreeSub',652,False)
T.footer(M,'Tab  Choisir      Entrée  Valider')
T.button(M,'BackButton','Retour',1096,645,120,40,center=True,px=15,anchor=(1,1))
w=T.w;assert B.compile_blueprint(w)
g=graph(w)
cons=g.find_event_node('Construct')
end=cons
while end.find_then_pin().is_valid() and end.find_then_pin().list_connected_pins():
    end=end.find_then_pin().list_connected_pins()[0].get_owning_node()
gsn,sbind,refresh=on_state(g,'RefreshBrief')
gss=getter(g,gs);gmr=getter(g,gm);S_GS=src(gss,'ReturnValue');S_GM=src(gmr,'ReturnValue')
def q(v):return of(g,gs,v,S_GS)
def m(v):return of(g,gm,v,S_GM)
def size(var):
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(b,'S_Group',q(var))
    return i2s(g,next(src(b,str(p.get_pin_name())) for p in b.list_output_pins() if str(p.get_pin_name()).startswith('Size_')))
start_=f2s(g,q('InitialEnergy'))
night=rnd(g,m('NightLengthSeconds'))
steps=[gss,gmr,
 settext(g,'TagText',S(g,'5 personnes · Sortie B4 · Aube dans ',mmss(g,night))),
 settext(g,'Head0','Fouillez les batteries'),
 settext(g,'Body0',S(g,'Visez une batterie et appuyez sur E. Vous partez avec ',start_,' unités sur ',f2s(g,m('MaxEnergy')),'.')),
 settext(g,'Head1','Remettez le sas de B4 en service'),
 settext(g,'Body1',S(g,'Au panneau de B3 : E pour ',f2s(g,m('RestoreExitCost')),' unités, ou commande manuelle de ',f2s(g,m('ManualExitSeconds')),' s à maintenir.')),
 settext(g,'Head2','Envoyez G1 et G2'),
 settext(g,'Body2',S(g,'G1 (',size('Group'),') attend en B3, G2 (',size('SecondGroup'),') en B5 : E sur leur panneau. Un verrou de porte coûte ',f2s(g,m('DoorEnergyCost')),' unités.')),
 settext(g,'GuidedSub',S(g,'Repères au sol · ',start_,' unités au départ')),
 settext(g,'FreeSub',S(g,'Sans repères au sol · ',start_,' unités au départ'))]
go(g,refresh,steps)
bk,bev=hook(g,'BackButton','OnBack');go(g,bev,[snd(g),openlevel(g,'L_MainMenu')])
assert B.compile_blueprint(w)
go(g,end,[bk,gsn,sbind,call(g,yfunc(w,'RefreshBrief'))])
unbind_on_destruct(w,g,refresh)
T.save()
escape(w,[(None,'OnBack')]);T.save()
print('LK s25e OK')
u.SystemLibrary.quit_editor()
