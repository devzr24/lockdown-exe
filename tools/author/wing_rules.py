import sys,os,functools
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_schema import *
def fresh(name):
    g=graph(gm,name);clean(g);return g,entry(g)
def before(g,n,items):
    p=inp(n,'execute');a=p.list_connected_pins()[0];p.break_pin_links();link(a,inp(items[0],'execute'));go(g,items[0],items[1:]+[n])
def by(g,t):return next(n for n in g.list_all_nodes() if n.get_node_title()==t)
def anyof(g,values):return functools.reduce(lambda a,b:calc(g,'BooleanOR',A=a,B=b),values)
def charge(g):return selfcall(g,'BillCameras')
def active(g,e):
    a=seq(e,selfcall(g,'SettleNight'));b=seq(a,branch(g,both(g,sv(g,'Ready'),not_(g,sv(g,'Finished')))));return seq(b,charge(g))
def camera():
    g,e=fresh('CheckPower');b=seq(e,branch(g,calc(g,'LessEqual_DoubleDouble',A=sv(g,'Energy'),B='0')))
    go(g,b,[ss(g,cam(z),'false') for z in zones]);layout(g,e)
    g,e=fresh('BillCameras')
    count=functools.reduce(lambda a,b:calc(g,'Add_IntInt',A=a,B=b),[calc(g,'SelectInt',A='1',B='0',bPickA=sv(g,cam(z))) for z in zones])
    elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'LastBilling'))
    cost=calc(g,'Multiply_DoubleDouble',A=elapsed,B=calc(g,'Multiply_DoubleDouble',A=gval(g,'CameraEnergyCost'),B=count))
    energy=calc(g,'FMax',A='0',B=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=cost))
    go(g,e,[ss(g,'Energy',energy),gset(g,'LastBilling',clock(g)),selfcall(g,'CheckPower')]);layout(g,e)
    for z in zones:
        g,e=fresh('Watch'+z);a=active(g,e);want=src(e,'Wanted')
        valid=seq(a,branch(g,anyof(g,[not_(g,want),calc(g,'Greater_DoubleDouble',A=sv(g,'Energy'),B='0')])))
        go(g,valid,[ss(g,cam(z),want),notify(g),relay(g)]);seq(valid,notify(g),'else');layout(g,e)
def doors():
    for x in extra:
        var=doorvar(x);deadline='Until'+x;expiry='Expire'+x
        g,e=fresh(expiry);b=seq(e,branch(g,both(g,sv(g,var),calc(g,'GreaterEqual_DoubleDouble',A=clock(g),B=gval(g,deadline)))))
        go(g,b,[ss(g,var,'false'),notify(g),relay(g)]);layout(g,e)
        g,e=fresh('Lock'+x);a=active(g,e);a=seq(a,selfcall(g,expiry));want=src(e,'Wanted')
        diff=seq(a,branch(g,calc(g,'NotEqual_BoolBool',A=want,B=sv(g,var))))
        lock=seq(diff,branch(g,want));enough=seq(lock,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost'))))
        cost=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'DoorEnergyCost'))
        until=calc(g,'Add_DoubleDouble',A=clock(g),B=gval(g,'DoorHoldSeconds'))
        go(g,enough,[ss(g,'Energy',cost),selfcall(g,'CheckPower'),ss(g,var,'true'),gset(g,deadline,until),timer(g,expiry,gval(g,'DoorHoldSeconds')),notify(g),relay(g)])
        go(g,enough,[ss(g,'RadioMessage','Énergie insuffisante pour le verrouillage.'),notify(g)],'else')
        go(g,lock,[timer(g,expiry),ss(g,var,'false'),notify(g),relay(g)],'else');layout(g,e)
def spread():
    for z in zones:
        g,e=fresh('SpreadB'+z);curr=sv(g,inf(z))
        a=seq(e,gset(g,'NextB'+z,curr));a=seq(a,branch(g,calc(g,'Less_IntInt',A=curr,B='3')))
        links=[]
        for x in edges:
            if z in x:
                links.append(both(g,not_(g,sv(g,doorvar(x))),calc(g,'Greater_IntInt',A=sv(g,inf(x.replace(z,''))),B='0')))
        openpath=seq(a,branch(g,anyof(g,links)));p=gval(g,'SpreadProbability')
        roll=seq(openpath,branch(g,anyof(g,[calc(g,'GreaterEqual_DoubleDouble',A=p,B='1'),calc(g,'Less_DoubleDouble',A=calc(g,'RandomFloat'),B=p)])))
        seq(roll,gset(g,'NextB'+z,calc(g,'Add_IntInt',A=curr,B='1')));layout(g,e)
    g,e=fresh('ApplySpread');go(g,e,[ss(g,inf(z),gval(g,'NextB'+z)) for z in zones]);layout(g,e)
    g,e=fresh('SimulationStep')
    a=go(g,e,[selfcall(g,n) for n in ['ExpireDoorIfDue']+['Expire'+x for x in extra]+['SpreadB'+z for z in zones]])
    b=seq(a,branch(g,both(g,calc(g,'EqualEqual_IntInt',A=sv(g,'B3Infection'),B='0'),calc(g,'EqualEqual_IntInt',A=gval(g,'NextB3'),B='1'))))
    alarm=relay(g);val(alarm,'PitchMultiplier','1.35');go(g,b,[alarm,selfcall(g,'ApplySpread')]);seq(b,selfcall(g,'ApplySpread'),'else');layout(g,e)
def integrate():
    g=graph(gm);br=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_BreakStruct')
    field=next(str(p.get_pin_name()) for p in br.list_output_pins() if str(p.get_pin_name()).startswith('CameraEnergyCost_'))
    before(g,by(g,'StartRescue'),[gset(g,'CameraEnergyCost',src(br,field)),gset(g,'LastBilling',clock(g)),ss(g,'B2Infection','1')]);layout(g,g.find_event_node('ReceiveBeginPlay'))
    for name,target in [('SetDoorLocked','ExpireDoorIfDue'),('SetExitDoorLocked','ExpireExitDoor'),('RequestMove','ExpireExitDoor'),('AdvanceNight','SimulationStep')]:
        g=graph(gm,name);before(g,by(g,target),[charge(g)])
        if name!='AdvanceNight':
            n=by(g,'Set Energy');after=n.find_then_pin().list_connected_pins()[0].get_owning_node();before(g,after,[selfcall(g,'CheckPower')])
        layout(g,entry(g))
    g,e=fresh('StopDevices');go(g,e,[timer(g,'Expire'+x) for x in extra]+[ss(g,cam(z),'false') for z in zones]);layout(g,e)
    for name in ['ResolveGroup','Dawn']:
        g=graph(gm,name);before(g,by(g,'Set Finished'),[charge(g),selfcall(g,'StopDevices')])
        if name=='ResolveGroup':
            danger=next(n for n in g.list_all_nodes() if n.get_name()=='K2Node_IfThenElse_1')
            other=both(g,status(g,1),both(g,not_(g,sv(g,'ExitDoorLocked')),calc(g,'GreaterEqual_IntInt',A=sv(g,'B4Infection'),B='3')))
            old=inp(danger,'Condition').list_connected_pins()[0];source=src(old.get_owning_node(),str(old.get_pin_name()))
            inp(danger,'Condition').break_pin_links();put(danger,'Condition',anyof(g,[source,other]))
        layout(g,entry(g))
    save(gm)
if __name__=='__main__':
    camera();doors();spread();integrate();print('LK integrated')

