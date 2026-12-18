import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
def add(b,n,t):
    if n not in map(str,B.list_member_variable_names(b,False)):
        assert graph(b).add_member_variable(n,t,'')
def widgetmember(g,s):
    n=getv(g,s)
    assert n and out(n,s).is_valid(),s
    return src(n,s)
def ui(g,cls,name,target,**props):
    n=call(g,'/Script/UMG.'+cls+':'+name);put(n,'self',target)
    for k,v in props.items():put(n,k,v)
    return n
def textint(g,v,prefix,suffix=''):
    n=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int')
    put(n,'InInt',v);val(n,'Prefix',prefix);val(n,'Suffix',suffix)
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');wire(n,'ReturnValue',t,'InString');return src(t,'ReturnValue')
def do_ui():
    assert A.does_asset_exist('/Game/Data/DT_Balance')
    for n,b in [('State',gs),('Rules',gm)]:add(w,n,B.get_object_reference_type(b.generated_class()))
    add(w,'Refreshing',B.get_basic_type_by_name('bool'))
    # Expose the existing B3 label to its widget graph.
    for name in ['ZoneB3','EnergyHint']:
        widget=u.find_object(w,'WidgetTree.'+name)
        u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(widget,'bIsVariable',True))
    if not B.find_graph(w,'RefreshState'):func(w,'RefreshState')
    assert B.compile_blueprint(w)
    g=graph(w,'RefreshState');clean(g);start=entry(g)
    ready=branch(g,sv(g,'Ready'));seq(start,ready)
    gauge=ui(g,'ProgressBar','SetPercent',widgetmember(g,'EnergyGauge'),InPercent=calc(g,'Divide_DoubleDouble',A=sv(g,'Energy'),B=sv(g,'InitialEnergy')))
    energy=ui(g,'TextBlock','SetText',widgetmember(g,'EnergyReadout'),InText=textint(g,calc(g,'Round',A=sv(g,'Energy')),'ÉNERGIE '))
    infection=ui(g,'TextBlock','SetText',widgetmember(g,'ZoneB3'),InText=textint(g,sv(g,'B3Infection'),'B3  Escalier · ','/3'))
    check=ui(g,'CheckBox','SetIsChecked',widgetmember(g,'DoorB2B3'),InIsChecked=sv(g,'DoorLocked'))
    go(g,ready,[gset(g,'Refreshing','true'),gauge,energy,infection,check,gset(g,'Refreshing','false')]);layout(g,start)
    g=graph(w)
    nodes=g.list_all_nodes()
    event=next(n for n in nodes if n.get_class().get_name()=='K2Node_ComponentBoundEvent')
    construct=g.find_event_node('Construct')
    g.remove_nodes([n for n in nodes if n not in (event,construct)])
    # Route both the initial render and later changes to the same widget function.
    getgs=getter(g,gs);getgm=getter(g,gm)
    props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
    bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
    callback=g.add_custom_event_node('DisplayUpdatedState')
    wire(callback,'OutputDelegate',bind,'Delegate')
    render=call(g,yfunc(w,'RefreshState'))
    go(g,construct,[getgs,gset(g,'State',src(getgs,'ReturnValue')),getgm,gset(g,'Rules',src(getgm,'ReturnValue')),bind,render])
    seq(callback,call(g,yfunc(w,'RefreshState')))
    guard=branch(g,gval(g,'Refreshing'));seq(event,guard)
    req=call(g,yfunc(gm,'SetDoorLocked'));put(req,'self',gval(g,'Rules'))
    wire(event,'bIsChecked',req,'Wanted');seq(guard,req,'else')
    # Remove the listener on destruction; this instance owns its callback.
    des=B.add_event_override(w,'Destruct',(0,0))
    unbind=paste(g,'RemoveDelegate',props);put(unbind,'self',state(g));wire(callback,'OutputDelegate',unbind,'Delegate');seq(des,unbind)
    layout(g,construct)
    for i,(n,x) in enumerate([(event,0),(guard,440),(req,920),(callback,0),(des,0),(unbind,500)]):loc(n,x,1100 if i<3 else (1550 if i==3 else 1900))
    for p in callback.find_then_pin().list_connected_pins():loc(p.get_owning_node(),450,1550)
    save(w)
if __name__=='__main__':do_ui()

