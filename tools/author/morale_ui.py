import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from morale import *
from wing_ui import widget,create,text
def tail(n):
    while n.find_then_pin().list_connected_pins():n=n.find_then_pin().list_connected_pins()[0].get_owning_node()
    return n
def design():
    col=widget('SurvivorsContents')
    children=list(col.get_all_children())[2:]
    for x in children:x.remove_from_parent()
    text('SecondReadout','G2 · 3 personnes en B5',col,True).set_auto_wrap_text(True)
    for x in children:col.add_child(x)
    cmd=create(u.Button,'TransmitSecond',widget('RadioContents'),True)
    text('SecondLabel','Guider G2 vers B4',cmd)
    f=func(w,'RefreshGroups');assert B.compile_blueprint(w)
def render():
    g=graph(w,'RefreshGroups');a=entry(g)
    for i,label,btn,pos in [('G1','GroupReadout','TransmitMove','G1 · 2 en B3'),('G2','SecondReadout','TransmitSecond','G2 · 3 en B5')]:
        def choose(test,y,n):return calc(g,'SelectString',A=y,B=n,bPickA=test)
        n=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');val(n,'Prefix',pos+' · moral ');val(n,'Suffix',' %');put(n,'InInt',calc(g,'Round',A=get(g,i)['Morale']))
        readout=choose(isstate(g,i,3),i+' · évacué en B4',choose(isstate(g,i,2),i+' · perdu',choose(isstate(g,i,1),i+' · en route vers B4',choose(sv(g,i+'Waiting'),i+' · ordre refusé',src(n,'ReturnValue')))))
        t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',readout)
        enabled=both(g,isstate(g,i,0),not_(g,anyof(g,[sv(g,'Finished'),sv(g,i+'Waiting')])))
        a=go(g,a,[ui(g,'TextBlock','SetText',widgetmember(g,label),InText=src(t,'ReturnValue')),ui(g,'Widget','SetIsEnabled',widgetmember(g,btn),bInIsEnabled=enabled)])
    layout(g,entry(g))
    g=graph(w,'RefreshState')
    for n in list(g.list_all_nodes()):
        if not n.find_execute_pin().is_valid() or not inp(n,'self').is_valid():continue
        targets=[str(p.get_pin_name()) for p in inp(n,'self').list_connected_pins()]
        if not set(targets).intersection(['GroupReadout','TransmitMove']):continue
        prev=inp(n,'execute').list_connected_pins()[0];after=n.find_then_pin().list_connected_pins()[0];g.remove_nodes([n]);link(prev,after)
    last=tail(entry(g));n=seq(last,call(g,yfunc(w,'RefreshGroups')));loc(n,30000,0)
def bind():
    g=graph(w);ev=g.add_custom_event_node('OrderSecondGroup')
    sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
    for kind,event,y in [('AddDelegate','Construct',0),('RemoveDelegate','Destruct',1900)]:
        n=paste(g,kind,sig);v=widgetmember(g,'TransmitSecond');put(n,'self',v);wire(ev,'OutputDelegate',n,'Delegate');seq(tail(g.find_event_node(event)),n);loc(n,9500,y);loc(v[0],9400,y+210)
    req=selfcall(g,'RequestMove');ref=gval(g,'Rules');put(req,'self',ref);val(req,'GroupId','G2');val(req,'Destination','B4');seq(ev,req);loc(ev,0,9400);loc(req,550,9400);loc(ref[0],300,9600)
if __name__=='__main__':
    design();render();bind();save(w);print('LK two group UI')

