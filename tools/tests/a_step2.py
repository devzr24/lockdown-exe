import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import native,fn,exp,P,c
from wing_rules import *
from rescue_rules import selfcall,not_,both
from paste import paste
Bt=B.get_basic_type_by_name
def mkenum(name,items):
    path='/Game/Data/'+name
    if A.does_asset_exist(path):print('LK enum exists',name);return
    en=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Data',u.UserDefinedEnum,u.EnumFactory());ep=native(en)
    for i,nm in enumerate(items):
        fn('UnrealEd',exp('UnrealEd','?AddNewEnumeratorForUserDefinedEnum@'),None,P)(ep)
        t=c.create_string_buffer(64);fn('Core','?FromString@FText@@SA?AV1@PEB_W@Z',P,P,c.c_wchar_p)(t,nm)
        assert fn('UnrealEd',exp('UnrealEd','?SetEnumeratorDisplayName@FEnumEditorUtils@'),c.c_bool,P,c.c_int,P)(ep,i,t)
    assert A.save_loaded_asset(en,False);print('LK enum made',name)
# A2
mkenum('E_NightPhase',['Briefing','Contain','Evacuate','Dawn','Ended'])
mkenum('E_FinalChoice',['None','Preserve','Sacrifice'])
# A3 : GameState
def addv(b,n,t,d):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,t,d),n
addv(gs,'Phase',Bt('byte'),'0');addv(gs,'ObjectiveText',Bt('text'),'')
addv(gs,'ChoiceOpen',Bt('bool'),'false');addv(gs,'ChoiceRemaining',Bt('int'),'0');addv(gs,'FinalChoice',Bt('byte'),'0')
if 'OnPhaseChanged' not in map(str,B.list_event_dispatchers(gs)):assert B.add_event_dispatcher(gs,'OnPhaseChanged')
save(gs)
f=graph(gs,'NotifyPhaseChanged') if B.find_graph(gs,'NotifyPhaseChanged') else func(gs,'NotifyPhaseChanged')
if not any('CallDelegate' in n.get_class().get_name() for n in f.list_all_nodes()):
    node=paste(f,'CallDelegate','DelegateReference=(MemberName="OnPhaseChanged",bSelfContext=True)')
    link(f.find_graph_entry_pin(),inp(node,'execute'));loc(node,340,0)
save(gs)
print('LK GS ok',[str(x) for x in B.list_event_dispatchers(gs)])
# A4 : GameMode
def snd(g,path,pitch='1.0'):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);return n
def mkfunc(name,params=()):
    if not B.find_graph(gm,name):
        f=func(gm,name)
        for p,t in params:f.add_graph_input_parameter(p,Bt(t),'')
mkfunc('SetPhase',[('NewPhase','byte')]);mkfunc('OpenExit')
save(gm)
g,e=fresh('SetPhase')
new=src(e,'NewPhase')
diff=branch(g,calc(g,'NotEqual_ByteByte',A=new,B=sv(g,'Phase')));seq(e,diff)
def sel(cond,a,b):return calc(g,'SelectString',A=a,B=b,bPickA=cond)
isc=calc(g,'EqualEqual_ByteByte',A=new,B='1');ise=calc(g,'EqualEqual_ByteByte',A=new,B='2');isd=calc(g,'EqualEqual_ByteByte',A=new,B='3')
txt_=sel(ise,'B4 ouverte : guidez G1 et G2',sel(isc,'Fermez les portes',sel(isd,'Aube','')))
tt=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(tt,'InString',txt_)
np=call(g,yfunc(gs,'NotifyPhaseChanged'));put(np,'self',state(g))
go(g,diff,[ss(g,'Phase',new),ss(g,'ObjectiveText',src(tt,'ReturnValue')),np,notify(g)])
layout(g,e)
g,e=fresh('OpenExit')
guard=branch(g,not_(g,sv(g,'Finished')));seq(e,guard)
sp=selfcall(g,'SetPhase');val(sp,'NewPhase','2')
go(g,guard,[sp,snd(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerUp.SW_Sys_PowerUp'),notify(g)])
layout(g,e)
save(gm)
def after(g,n,items):
    p=n.find_then_pin();tgt=p.list_connected_pins()[0].get_owning_node();p.break_pin_links()
    last=go(g,n,items);seq(last,tgt)
g=graph(gm,'BeginShift')
if not any(x.get_node_title()=='SetPhase' for x in g.list_all_nodes()):
    ref=next(x for x in g.list_all_nodes() if x.get_node_title()=='Set ShiftStarted')
    sp=selfcall(g,'SetPhase');val(sp,'NewPhase','1')
    after(g,ref,[sp,timer(g,'OpenExit',gval(g,'ExitOpenSeconds'))]);layout(g,entry(g))
g=graph(gm,'Dawn')
if not any(x.get_node_title()=='SetPhase' for x in g.list_all_nodes()):
    sp=selfcall(g,'SetPhase');val(sp,'NewPhase','3')
    before(g,by(g,'Set Finished'),[timer(g,'OpenExit'),sp]);layout(g,entry(g))
save(gm)
for n in ('SetPhase','OpenExit','BeginShift','Dawn'):
    print('LK',n,[x.get_node_title() for x in graph(gm,n).list_all_nodes() if x.get_class().get_name() in('K2Node_CallFunction','K2Node_VariableSet')][:30])
print('LK A234 done')
u.SystemLibrary.quit_editor()
