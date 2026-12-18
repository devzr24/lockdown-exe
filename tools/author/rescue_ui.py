import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rescue_rules import *
from structure import fn,P,c,native
from paste import exp
def designer():
    tree=u.find_object(w,'WidgetTree')
    def existing(n):return u.find_object(tree,n)
    def register(n):
        nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,n)
        fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    def wid(cls,n,parent,var=False):
        v=u.new_object(cls,outer=tree,name=n);register(n);parent.add_child(v)
        if var:u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
        return v
    def panel(name):
        border=existing(name+'Panel');title=border.get_child_at(0);title.remove_from_parent();col=wid(u.VerticalBox,name+'Contents',border);col.add_child(title);return col
    style=existing('EnergyHint').get_editor_property('font')
    def label(n,text,parent,var=False):
        v=wid(u.TextBlock,n,parent,var);v.set_font(style);v.set_text(text);v.set_auto_wrap_text(True);return v
    radio=panel('Radio');surv=panel('Survivors')
    label('GroupReadout','G1 · 2 personnes · B3',surv,True)
    exitbox=wid(u.CheckBox,'DoorB3B4',surv,True);label('ExitDoorCaption','Verrouiller la sortie B3–B4',exitbox)
    label('RadioReadout','G1 attend en B3.',radio,True)
    cmd=wid(u.Button,'TransmitMove',radio,True);label('TransmitLabel','Guider G1 vers B4',cmd)
    label('NightOutcome','',surv,True)
    replay=wid(u.Button,'ReplayNight',surv,True);label('ReplayLabel','Rejouer',replay)
    u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(existing('ClockReadout'),'bIsVariable',True))
    assert B.compile_blueprint(w)
def render():
    g=graph(w,'RefreshState')
    last=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetText (Text)' and not n.find_then_pin().list_connected_pins())
    def text(name,value):return ui(g,'TextBlock','SetText',widgetmember(g,name),InText=value)
    def enable(name,value):return ui(g,'Widget','SetIsEnabled',widgetmember(g,name),bInIsEnabled=value)
    def choose(pred,yes,no):return calc(g,'SelectString',A=yes,B=no,bPickA=pred)
    gr=choose(status(g,1),'G1 · 2 personnes en route vers B4',choose(status(g,2),'G1 · perdu en B3',choose(status(g,3),'G1 · 2 personnes évacuées en B4','G1 · 2 personnes en B3')))
    nt=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(nt,'InString',gr)
    check=ui(g,'CheckBox','SetIsChecked',widgetmember(g,'DoorB3B4'),InIsChecked=sv(g,'ExitDoorLocked'))
    go(g,last,[gset(g,'Refreshing','true'),check,gset(g,'Refreshing','false'),text('ClockReadout',textint(g,sv(g,'Remaining'),'Aube dans ',' s')),text('GroupReadout',src(nt,'ReturnValue')),text('RadioReadout',sv(g,'RadioMessage')),text('NightOutcome',sv(g,'Outcome')),enable('ReplayNight',sv(g,'Finished')),enable('DoorB2B3',not_(g,sv(g,'Finished'))),enable('DoorB3B4',not_(g,sv(g,'Finished'))),enable('TransmitMove',both(g,status(g,0),not_(g,sv(g,'Finished'))))]);layout(g,entry(g))
def events():
    g=graph(w);construct=g.find_event_node('Construct');destruct=g.find_event_node('Destruct')
    def tail(n):
        while n.find_then_pin().list_connected_pins():n=n.find_then_pin().list_connected_pins()[0].get_owning_node()
        return n
    start=tail(construct);end=tail(destruct)
    for i,(cls,member,delegate,callback,method) in enumerate([('Button','TransmitMove','OnClicked','TransmitOrder','RequestMove'),('Button','ReplayNight','OnClicked','ReplayOrder','Replay'),('CheckBox','DoorB3B4','OnCheckStateChanged','ExitDoorOrder','SetExitDoorLocked')]):
        sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.'+cls+'\'",MemberName="'+delegate+'")'
        bind=paste(g,'AddDelegate',sig);put(bind,'self',widgetmember(g,member))
        unbind=paste(g,'RemoveDelegate',sig);put(unbind,'self',widgetmember(g,member))
        if cls=='CheckBox':
            ev=paste(g,'CustomEvent','CustomFunctionName="'+callback+'"\nCustomProperties UserDefinedPin (PinName="Wanted",PinType.PinCategory="bool",DesiredPinDirection=EGPD_Output)')
        else:ev=g.add_custom_event_node(callback)
        wire(ev,'OutputDelegate',bind,'Delegate');wire(ev,'OutputDelegate',unbind,'Delegate')
        seq(start,bind);start=bind;seq(end,unbind);end=unbind
        n=call(g,yfunc(gm,method));put(n,'self',gval(g,'Rules'))
        if method=='RequestMove':val(n,'GroupId','G1');val(n,'Destination','B4')
        if cls=='CheckBox':
            put(n,'Wanted',src(ev,'Wanted'));guard=branch(g,gval(g,'Refreshing'));seq(ev,guard);seq(guard,n,'else');loc(guard,400,3000+i*360)
        else:seq(ev,n)
        loc(ev,0,3000+i*360);loc(n,860,3000+i*360);loc(bind,3600+i*370,0);loc(unbind,1250+i*370,1900)
if __name__=='__main__':
    designer();render();events();save(w);print('LK radio saved')

