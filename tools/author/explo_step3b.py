import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
def addv(b,n,t,d):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,Bt(t),d)
addv(gm,'ExitResult','int','0');save(gm)
cat=lambda g,a,b:strcall(g,'Concat_StrStr',A=a,B=b)
def snd2d(g,path,pitch=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);return n
def hint(g,text,secs=5.0):return [ss(g,'HintText',text),notify(g),timer(g,'ClearHint',secs)]
# --- 1. BalanceRow remplace la ligne 'Night1' codee en dur (GM seulement)
for gname in ('EventGraph','BeginShift','InitMorale','StartRadio','RequestDoorToggle','StartRescue'):
    g=graph(gm,gname);n=0
    for node in g.list_all_nodes():
        if node.get_node_title().startswith('Get Data Table Row'):
            p=inp(node,'RowName')
            if p.list_connected_pins():continue
            put(node,'RowName',strcall(g,'Conv_StringToName',InString=gval(g,'BalanceRow')));n+=1
    print('LK rowname',gname,n)
save(gm)
# --- 2. fonctions du sas
for nm in ('PowerExit','CancelManualExit','ManualTick'):
    if not B.find_graph(gm,nm):func(gm,nm)
for nm in ('RestoreExit','BeginManualExit'):
    if not B.find_graph(gm,nm):
        f=func(gm,nm);f.add_graph_output_parameter('Result',Bt('int'))
save(gm)
# PowerExit : alimentation definitive du sas
g,e=fresh('PowerExit')
setph=selfcall(g,'SetPhase');put(setph,'NewPhase','2')
go(g,e,[ss(g,'ExitPowered','true'),ss(g,'ExitDoorLocked','false'),ss(g,'ManualExitRemaining','0'),timer(g,'ManualTick'),setph,snd2d(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerUp.SW_Sys_PowerUp')]+hint(g,'Sas en service.'))
layout(g,e)
# CancelManualExit
g,e=fresh('CancelManualExit')
go(g,e,[timer(g,'ManualTick'),ss(g,'ManualExitRemaining','0')]+hint(g,'Commande manuelle interrompue.'));layout(g,e)
# ManualTick : minuteur de 0,5 s
g,e=fresh('ManualTick')
b0=seq(e,branch(g,calc(g,'BooleanOR',A=sv(g,'ExitPowered'),B=sv(g,'Finished'))))
go(g,b0,[timer(g,'ManualTick')])
b1=seq(b0,branch(g,calc(g,'NotEqual_IntInt',A=sv(g,'PlayerZoneId'),B='3')),'else')
go(g,b1,[selfcall(g,'CancelManualExit')])
rem=calc(g,'Subtract_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0.5')
b2=seq(b1,branch(g,calc(g,'LessEqual_DoubleDouble',A=rem,B='0')),'else')
go(g,b2,[selfcall(g,'PowerExit')])
go(g,b2,[ss(g,'ManualExitRemaining',rem),notify(g)],'else');layout(g,e)
# RestoreExit -> Result : 0 refuse, 1 alimente, 2 energie insuffisante, 3 deja alimente
def result_fn(name):
    g=graph(gm,name);e=entry(g)
    res=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
    for n in list(g.list_all_nodes()):
        if n not in (e,res):g.remove_nodes([n])
    inp(res,'execute').break_pin_links()
    return g,e,res
g,e,res=result_fn('RestoreExit')
s0=seq(e,gset(g,'ExitResult','0'))
b1=seq(s0,branch(g,both(g,both(g,gval(g,'ExploMode'),sv(g,'Ready')),not_(g,sv(g,'Finished')))))
link(out(b1,'else'),inp(res,'execute'))
b2=seq(b1,branch(g,sv(g,'ExitPowered')))
t3=go(g,b2,[gset(g,'ExitResult','3')]);link(out(t3,'then'),inp(res,'execute'))
b3=seq(b2,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RestoreExitCost'))),'else')
no=go(g,b3,[gset(g,'ExitResult','2')]+hint(g,"Pas assez d'énergie. Commande manuelle : 20 s sur place."),'else');link(out(no,'then'),inp(res,'execute'))
ok=go(g,b3,[ss(g,'Energy',calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RestoreExitCost'))),selfcall(g,'PowerExit'),gset(g,'ExitResult','1')])
link(out(ok,'then'),inp(res,'execute'));put(res,'Result',gval(g,'ExitResult'));layout(g,e)
# BeginManualExit -> Result : 0 refuse, 1 lance, 3 annule
g,e,res=result_fn('BeginManualExit')
s0=seq(e,gset(g,'ExitResult','0'))
b1=seq(s0,branch(g,both(g,both(g,both(g,gval(g,'ExploMode'),sv(g,'Ready')),not_(g,sv(g,'Finished'))),not_(g,sv(g,'ExitPowered')))))
link(out(b1,'else'),inp(res,'execute'))
b2=seq(b1,branch(g,calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')))
c=go(g,b2,[selfcall(g,'CancelManualExit'),gset(g,'ExitResult','3')]);link(out(c,'then'),inp(res,'execute'))
st=go(g,b2,[ss(g,'ManualExitRemaining',gval(g,'ManualExitSeconds')),timer(g,'ManualTick',0.5,True),gset(g,'ExitResult','1')]+hint(g,'Commande manuelle en cours. Reste en B3 pendant 20 s.',6.0),'else')
link(out(st,'then'),inp(res,'execute'));put(res,'Result',gval(g,'ExitResult'));layout(g,e)
save(gm)
# --- 3. InitExplo : en mode exploration, le sas demarre hors tension (porte B3-B4 fermee)
g,e=fresh('InitExplo')
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');put(r,'RowName',strcall(g,'Conv_StringToName',InString=gval(g,'BalanceRow')))
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
sets=go(g,e,[r]+[gset(g,k,fields[k]) for k in ['ExploMode','MaxEnergy','RestoreExitCost','ManualExitSeconds']])
b=seq(sets,branch(g,gval(g,'ExploMode')))
go(g,b,[ss(g,'ExitPowered','false'),ss(g,'ExitDoorLocked','true'),ss(g,'ManualExitRemaining','0'),notify(g)]);layout(g,e)
# --- 4. gardes : en mode exploration, seul le panneau commande la porte B3-B4
def guard(fname,cond_fn):
    g=graph(gm,fname);e=entry(g)
    if any(n.get_node_title()=='Get ExploMode' for n in g.list_all_nodes()):print('LK guard deja la',fname);return
    first=e.find_then_pin().list_connected_pins()[0];e.find_then_pin().break_pin_links()
    br=branch(g,cond_fn(g));link(e.find_then_pin(),inp(br,'execute'));link(out(br,'else'),first)
    print('LK guard',fname)
guard('SetExitDoorLocked',lambda g:gval(g,'ExploMode'))
guard('ExpireExitDoor',lambda g:both(g,gval(g,'ExploMode'),not_(g,sv(g,'ExitPowered'))))
save(gm);print('LK step3b OK')
u.SystemLibrary.quit_editor()
