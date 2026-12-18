import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from ui import *
S='/Game/Data/S_Group.S_Group'
def selfcall(g,n):return call(g,yfunc(gm,n))
def parts(g):
    b=paste(g,'BreakStruct','StructType="'+S+'"');put(b,'S_Group',sv(g,'Group'))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def group(g,values):
    b=paste(g,'MakeStruct','StructType="'+S+'"')
    for p in b.list_input_pins():
        name=str(p.get_pin_name());k=name.split('_')[0]
        if k in values:put(b,name,values[k])
    return src(b,'S_Group')
def changed(g,status,zone=None):
    data=parts(g);data['Status']='NewEnumerator'+str(status)
    if zone:data['ZoneId']=zone
    return ss(g,'Group',group(g,data))
def status(g,i):return calc(g,'EqualEqual_ByteByte',A=parts(g)['Status'],B=str(i))
def not_(g,x):return calc(g,'Not_PreBool',A=x)
def both(g,a,b):return calc(g,'BooleanAND',A=a,B=b)
def finish(g,origin,win,p='then'):
    msg='Aube atteinte · Survivants en sécurité' if win else 'Nuit perdue · Groupe G1 décimé'
    nodes=[ss(g,'Finished','true'),ss(g,'Outcome',msg)]
    if win:nodes+=[ss(g,'Remaining','0')]
    go(g,origin,nodes+[timer(g,n) for n in ['AdvanceNight','Dawn','ExpireDoorIfDue','ExpireExitDoor']]+[notify(g),relay(g)],p)
def setup():
    if not B.find_graph(gm,'AdvanceNight'):func(gm,'AdvanceNight');assert B.compile_blueprint(gm)
    g=graph(gm);r=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_BreakStruct')
    fields={str(p.get_pin_name()).split('_')[0]:src(r,str(p.get_pin_name())) for p in r.list_output_pins()}
    ready=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set Ready')
    before=inp(ready,'execute').list_connected_pins()[0];inp(ready,'execute').break_pin_links()
    a=gset(g,'RadioEnergyCost',fields['RadioEnergyCost']);link(before,inp(a,'execute'))
    go(g,a,[gset(g,'NightLengthSeconds',fields['NightLengthSeconds']),selfcall(g,'StartRescue'),ready])
    tm=next(n for n in g.list_all_nodes() if inp(n,'FunctionName').is_valid() and inp(n,'FunctionName').get_pin_value()=='SimulationStep')
    val(tm,'FunctionName','AdvanceNight');layout(g,g.find_event_node('ReceiveBeginPlay'))
def build():
    setup()
    g=graph(gm,'StartRescue');e=entry(g)
    go(g,e,[gset(g,'NightStart',clock(g)),ss(g,'Remaining',calc(g,'FCeil',A=gval(g,'NightLengthSeconds'))),ss(g,'Group',group(g,dict(Id='G1',Size='2',ZoneId='B3',Morale='100',Status='NewEnumerator0'))),ss(g,'RadioMessage','G1 attend en B3. Protégez l’escalier, puis transmettez l’ordre.'),timer(g,'Dawn',gval(g,'NightLengthSeconds'))]);layout(g,e)
    g=graph(gm,'Dawn');e=entry(g);b=branch(g,sv(g,'Finished'));seq(e,b);finish(g,b,True,'else');layout(g,e)
    g=graph(gm,'SettleNight');e=entry(g)
    due=calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=calc(g,'Add_DoubleDouble',A=gval(g,'NightStart'),B=gval(g,'NightLengthSeconds')))
    b=branch(g,due);seq(e,b);seq(b,selfcall(g,'Dawn'));layout(g,e)
    g=graph(gm,'RequestMove');e=entry(g)
    chk=selfcall(g,'SettleNight');seq(e,chk);active=branch(g,both(g,sv(g,'Ready'),not_(g,sv(g,'Finished'))));seq(chk,active)
    valid=branch(g,both(g,calc(g,'EqualEqual_NameName',A=src(e,'GroupId'),B=parts(g)['Id']),calc(g,'EqualEqual_NameName',A=src(e,'Destination'),B='B4')));seq(active,valid)
    free=branch(g,status(g,0));seq(valid,free)
    refund=branch(g,sv(g,'ExitDoorLocked'));s=seq(free,selfcall(g,'ExpireExitDoor'));seq(s,refund)
    energy=branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RadioEnergyCost')));seq(refund,energy,'else')
    go(g,refund,[ss(g,'RadioMessage','B3–B4 verrouillée. Ouvrez la porte de sortie.'),notify(g)])
    go(g,energy,[ss(g,'Energy',calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RadioEnergyCost'))),changed(g,1),ss(g,'RadioMessage','G1 reçu. Nous allons vers B4.'),notify(g),relay(g)])
    go(g,energy,[ss(g,'RadioMessage','Énergie insuffisante pour transmettre.'),notify(g)],'else');layout(g,e)
    g=graph(gm,'ResolveGroup');e=entry(g);already=branch(g,status(g,3));seq(e,already)
    lost=branch(g,calc(g,'GreaterEqual_IntInt',A=sv(g,'B3Infection'),B='3'));seq(already,lost,'else')
    dead=changed(g,2);seq(lost,dead);finish(g,dead,False)
    moving=branch(g,status(g,1));seq(lost,moving,'else')
    barred=branch(g,sv(g,'ExitDoorLocked'));seq(moving,barred)
    go(g,barred,[changed(g,0),ss(g,'RadioMessage','Trajet interrompu. G1 reste en B3.')])
    go(g,barred,[changed(g,3,'B4'),ss(g,'RadioMessage','Sortie B4 atteinte. Deux personnes évacuées.'),relay(g)],'else');layout(g,e)
    g=graph(gm,'AdvanceNight');e=entry(g);a=selfcall(g,'SettleNight');seq(e,a);b=branch(g,sv(g,'Finished'));seq(a,b)
    rem=calc(g,'FCeil',A=calc(g,'Subtract_DoubleDouble',A=gval(g,'NightLengthSeconds'),B=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'NightStart'))))
    go(g,b,[ss(g,'Remaining',rem),selfcall(g,'ExpireExitDoor'),selfcall(g,'SimulationStep'),selfcall(g,'ResolveGroup'),notify(g)],'else');layout(g,e)
    g=graph(gm,'SetExitDoorLocked');e=entry(g);a=selfcall(g,'SettleNight');seq(e,a);active=branch(g,both(g,sv(g,'Ready'),not_(g,sv(g,'Finished'))));seq(a,active)
    check=selfcall(g,'ExpireExitDoor');seq(active,check);wanted=src(e,'Wanted');diff=branch(g,calc(g,'NotEqual_BoolBool',A=wanted,B=sv(g,'ExitDoorLocked')));seq(check,diff)
    yes=branch(g,wanted);seq(diff,yes);paid=branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost')));seq(yes,paid)
    go(g,paid,[ss(g,'Energy',calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost'))),ss(g,'ExitDoorLocked','true'),gset(g,'ExitUnlockAt',calc(g,'Add_DoubleDouble',A=clock(g),B=gval(g,'DoorHoldSeconds'))),timer(g,'ExpireExitDoor',gval(g,'DoorHoldSeconds')),notify(g),relay(g)])
    go(g,paid,[ss(g,'RadioMessage','Énergie insuffisante pour fermer la sortie.'),notify(g)],'else')
    go(g,yes,[ss(g,'ExitDoorLocked','false'),timer(g,'ExpireExitDoor'),notify(g),relay(g)],'else');layout(g,e)
    g=graph(gm,'ExpireExitDoor');e=entry(g);b=branch(g,both(g,sv(g,'ExitDoorLocked'),calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=gval(g,'ExitUnlockAt'))));seq(e,b)
    go(g,b,[ss(g,'ExitDoorLocked','false'),notify(g),relay(g)]);layout(g,e)
    g=graph(gm,'SetDoorLocked');e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node();e.find_then_pin().break_pin_links();a=selfcall(g,'SettleNight');seq(e,a);b=branch(g,sv(g,'Finished'));seq(a,b);seq(b,first,'else');layout(g,e)
    g=graph(gm,'Replay');e=entry(g);b=branch(g,sv(g,'Finished'));seq(e,b);op=call(g,'/Script/Engine.GameplayStatics:OpenLevel');val(op,'LevelName','/Game/Maps/L_Night1');seq(b,op);layout(g,e)
    save(gm)
if __name__=='__main__':build()

