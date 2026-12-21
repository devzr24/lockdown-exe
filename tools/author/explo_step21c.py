import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from wing_rules import *
from ui import widgetmember,ui,textint
from radio import strcall
B=u.BlueprintEditorLibrary
# WBP_Hud.Refresh : carte du sas (4 etats) en tete de Refresh. Etat : 3 en service, 1 maintien, 2 interrompu, 0 pret
w=u.load_asset('/Game/UI/WBP_Hud');g=graph(w,'Refresh')
assert not any(n.get_node_title()=='Get FocusManual' for n in g.list_all_nodes()),'deja applique'
e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
cat=lambda a,b:strcall(g,'Concat_StrStr',A=a,B=b)
def totext(s):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',s);return src(t,'ReturnValue')
isP=sv(g,'ExitPowered')
isR=both(g,not_(g,isP),calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0'))
isI=both(g,not_(g,isP),sv(g,'ManualInterrupted'))
def sel(s0,s1,s2,s3):
    return calc(g,'SelectString',A=s3,B=calc(g,'SelectString',A=s1,B=calc(g,'SelectString',A=s2,B=s0,bPickA=isI),bPickA=isR),bPickA=isP)
secs=lambda x:cat(strcall(g,'Conv_IntToString',InInt=x),' s')
tot=sv(g,'ManualExitTotal')
t0=secs(calc(g,'Round',A=tot));t1=secs(calc(g,'FCeil',A=sv(g,'ManualExitRemaining')))
items=[('CardTitle',totext('SAS B4')),
('CardStatus',totext(sel('FERMÉ','FERMÉ','FERMÉ','EN SERVICE'))),
('CardSub',totext(sel('Commande manuelle','Commande en cours','Commande interrompue','Sas ouvert'))),
('CardTimeLabel',totext(sel('Temps à maintenir','Temps restant','Temps à maintenir','Temps restant'))),
('CardTime',totext(sel(t0,t1,t0,'0 s'))),
('CardHint',totext(sel('Maintenir','Relâcher pour annuler','Réessayer','Activé')))]
nodes=[ui(g,'TextBlock','SetText',widgetmember(g,n),InText=t) for n,t in items]
tt=calc(g,'FMax',A=tot,B='1')
pct1=calc(g,'Divide_DoubleDouble',A=calc(g,'Subtract_DoubleDouble',A=tt,B=sv(g,'ManualExitRemaining')),B=tt)
pct=calc(g,'SelectFloat',A='1.0',B=calc(g,'SelectFloat',A=pct1,B='0.0',bPickA=isR),bPickA=isP)
col=lambda c_:calc(g,'MakeColor',R=c_[0],G=c_[1],B=c_[2],A='1.0') if False else None
amber='(R=1.000000,G=0.810000,B=0.530000,A=1.000000)';coral='(R=1.000000,G=0.670000,B=0.600000,A=1.000000)';green='(R=0.660000,G=0.960000,B=0.780000,A=1.000000)'
accent=calc(g,'SelectColor',A=green,B=calc(g,'SelectColor',A=coral,B=amber,bPickA=isI),bPickA=isP)
nodes.append(ui(g,'ProgressBar','SetPercent',widgetmember(g,'CardBar'),InPercent=pct))
nodes.append(ui(g,'ProgressBar','SetFillColorAndOpacity',widgetmember(g,'CardBar'),InColor=accent))
nodes.append(ui(g,'Image','SetColorAndOpacity',widgetmember(g,'CardAccent'),InColorAndOpacity=accent))
names=['CardBg','CardAccent','CardTitle','CardStatus','CardSub','CardTimeLabel','CardTime','CardBar','CardKey','CardHint']
def vis(name,v):return ui(g,'Widget','SetVisibility',widgetmember(g,name),InVisibility=v)
show=both(g,sv(g,'ExploActive'),calc(g,'BooleanOR',A=sv(g,'FocusManual'),B=calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')))
b=branch(g,show)
before(g,first,[nodes[0]]);nodes[0].find_then_pin().break_pin_links()
prev=nodes[0]
for n in nodes[1:]:seq(prev,n);prev=n
seq(prev,b)
on=[vis(n,'Visible') for n in names];off=[vis(n,'Collapsed') for n in names]
go(g,b,on);link(out(on[-1],'then'),inp(first,'execute'))
go(g,b,off,'else');link(out(off[-1],'then'),inp(first,'execute'))
layout(g,entry(g))
ok=B.compile_blueprint(w)
if not ok:
    for n in g.list_all_nodes():
        try:
            m=n.get_editor_property('error_msg')
            if m:print('LK ERR',n.get_node_title(),m)
        except Exception:pass
assert ok;save(w);print('LK step21c OK')
u.SystemLibrary.quit_editor()
