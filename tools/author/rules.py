import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
from paste import paste
from collections import defaultdict
K='/Script/Engine.KismetMathLibrary:'
SYS='/Script/Engine.KismetSystemLibrary:'
def clean(g,event=False):
    g.remove_nodes([n for n in g.list_all_nodes() if n.get_class().get_name() not in ('K2Node_FunctionEntry','K2Node_Event')])
def entry(g):return g.find_graph_entry_pin().get_owning_node()
def go(g,node,steps,p='then'):
    for s in steps: seq(node,s,p);p='then';node=s
    return node
def src(n,p):return (n,p)
def put(n,p,s):
    if isinstance(s,tuple):wire(s[0],s[1],n,p)
    else:val(n,p,s)
def gval(g,name):return src(getv(g,name),name)
def gset(g,name,v):
    n=setv(g,name);put(n,name,v);return n
def state(g):return gval(g,'State')
def sv(g,name):
    n=getv(g,name,gs);put(n,'self',state(g));return src(n,name)
def ss(g,name,v):
    n=setv(g,name,gs);put(n,'self',state(g));put(n,name,v);return n
def calc(g,name,**args):
    n=call(g,K+name)
    for k,v in args.items():put(n,k,v)
    return src(n,'ReturnValue')
def branch(g,v):n=g.add_branch_node();put(n,'Condition',v);return n
def notify(g):
    n=call(g,yfunc(gs,'NotifyStateChanged'));put(n,'self',state(g));return n
def clock(g):return src(call(g,'/Script/Engine.GameplayStatics:GetTimeSeconds'),'ReturnValue')
def timer(g,name,duration=None,loop=False):
    n=call(g,SYS+('K2_SetTimer' if duration is not None else 'K2_ClearTimer'))
    put(n,'Object',src(paste(g,'Self',''),'self'));val(n,'FunctionName',name)
    if duration is not None:
        put(n,'Time',duration);val(n,'bLooping',str(loop).lower())
    return n
def relay(g):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D')
    val(n,'Sound','/Game/Audio/SFX_DoorRelay.SFX_DoorRelay');return n
def layout(g,root):
    # Place execution paths in lanes, with their data sources below each step.
    seen=set();lane=[0]
    def pure(n,x,y):
        if n in seen:return
        seen.add(n);loc(n,x,y)
        i=0
        for p in n.list_input_pins():
            for c in p.list_connected_pins():
                obj=c.get_owning_node()
                if obj not in seen and not obj.find_execute_pin().is_valid() and not obj.find_then_pin().is_valid():
                    pure(obj,x-220,y+120+i*160);i+=1
    def flow(n,d,row):
        if n in seen:return
        seen.add(n);x=d*445;y=row*900;loc(n,x,y)
        for i,p in enumerate(n.list_input_pins()):
            for c in p.list_connected_pins():
                obj=c.get_owning_node()
                if obj not in seen and not obj.find_execute_pin().is_valid() and not obj.find_then_pin().is_valid():pure(obj,x-80,y+180+165*i)
        for p in n.list_output_pins():
            if str(p.get_pin_type_display_string())=='Exec':
                for c in p.list_connected_pins():
                    r=row
                    if str(p.get_pin_name())=='else':lane[0]+=1;r=lane[0]
                    flow(c.get_owning_node(),d+1,r)
    flow(root,0,0)
def init():
    g=graph(gm);clean(g)
    start=g.find_event_node('ReceiveBeginPlay'); ref=getter(g,gs)
    r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
    br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
    fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
    go(g,start,[ref,gset(g,'State',src(ref,'ReturnValue')),r]+[gset(g,n,fields[n]) for n in ['DoorHoldSeconds','DoorEnergyCost','SpreadProbability']]+[ss(g,'InitialEnergy',fields['StartEnergy']),ss(g,'Energy',fields['StartEnergy']),ss(g,'Ready','true'),notify(g),timer(g,'SimulationStep',fields['SimInterval'],True)])
    layout(g,start)
def door():
    g=graph(gm,'SetDoorLocked');clean(g);start=entry(g)
    ready=branch(g,sv(g,'Ready'));seq(start,ready)
    exp=call(g,yfunc(gm,'ExpireDoorIfDue'));seq(ready,exp)
    want=src(start,'Wanted')
    diff=branch(g,calc(g,'NotEqual_BoolBool',A=want,B=sv(g,'DoorLocked')));seq(exp,diff)
    lock=branch(g,want);seq(diff,lock)
    paid=branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost')));seq(lock,paid)
    cost=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost'))
    until=calc(g,'Add_DoubleDouble',A=clock(g),B=gval(g,'DoorHoldSeconds'))
    go(g,paid,[ss(g,'Energy',cost),ss(g,'DoorLocked','true'),gset(g,'UnlockAt',until),timer(g,'ExpireDoorIfDue',gval(g,'DoorHoldSeconds')),notify(g),relay(g)])
    go(g,lock,[timer(g,'ExpireDoorIfDue'),ss(g,'DoorLocked','false'),gset(g,'UnlockAt','0'),notify(g),relay(g)],'else')
    seq(paid,notify(g),'else')
    layout(g,start)
def expire():
    g=graph(gm,'ExpireDoorIfDue');clean(g);start=entry(g)
    locked=branch(g,sv(g,'DoorLocked'));seq(start,locked)
    due=branch(g,calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=gval(g,'UnlockAt')));seq(locked,due)
    go(g,due,[ss(g,'DoorLocked','false'),gset(g,'UnlockAt','0'),notify(g),relay(g)])
    layout(g,start)
def simulation():
    g=graph(gm,'SimulationStep');clean(g);start=entry(g)
    exp=call(g,yfunc(gm,'ExpireDoorIfDue'));seq(start,exp)
    opened=branch(g,sv(g,'DoorLocked'));seq(exp,opened)
    below=branch(g,calc(g,'Less_IntInt',A=sv(g,'B3Infection'),B='3'));seq(opened,below,'else')
    prob=gval(g,'SpreadProbability')
    ok=calc(g,'BooleanOR',A=calc(g,'GreaterEqual_DoubleDouble',A=prob,B='1'),B=calc(g,'Less_DoubleDouble',A=calc(g,'RandomFloat'),B=prob))
    roll=branch(g,ok);seq(below,roll)
    go(g,roll,[ss(g,'B3Infection',calc(g,'Add_IntInt',A=sv(g,'B3Infection'),B='1')),notify(g)])
    layout(g,start)
if __name__=='__main__':
    init();door();expire();simulation();save(gm)
    d=u.get_default_object(gm.generated_class());d.set_editor_property('game_state_class',gs.generated_class());d.set_editor_property('player_controller_class',pc.generated_class());assert A.save_loaded_asset(gm,False)
    print('LK simulation saved')

