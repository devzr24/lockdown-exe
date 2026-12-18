import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_schema import *
from structure import fn,P,c,native
from paste import exp
names=['Accueil','Couloir','Escalier','Sortie','Archives','Serveurs']
def widget(x):return u.find_object(w,'WidgetTree.'+x)
def flag(v):u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
def create(cls,name,parent,variable=False):
    tree=u.find_object(w,'WidgetTree')
    v=u.new_object(cls,outer=tree,name=name)
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,name)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    parent.add_child(v)
    if variable:flag(v)
    return v
def text(name,value,parent,variable=False):
    v=create(u.TextBlock,name,parent,variable);v.set_font(widget('EnergyHint').get_editor_property('font'));v.set_text(value);return v
def makeui():
    panel=widget('MapContents')
    widget('DoorLegend').set_text('Cocher pour verrouiller')
    flag(widget('ZoneB2'))
    for i,x in enumerate(extra):
        if i%2==0:row=create(u.HorizontalBox,'LockRow'+x,panel)
        box=create(u.CheckBox,'Lock'+x,row,True)
        text('Label'+x,' B'+x[0]+' – B'+x[1]+'     ',box)
    parent=widget('ZoneViewPanel');title=widget('ZoneViewTitle');title.remove_from_parent()
    col=create(u.VerticalBox,'WingViews',parent);col.add_child(title)
    title.set_text('[3] CAMÉRAS')
    text('CameraCost','',col,True)
    for z in zones:
        box=create(u.CheckBox,'Watch'+z,col,True);text('ViewB'+z,'B'+z,box,True)
    assert B.compile_blueprint(w)
def actions():
    g=graph(w)
    def tail(n):
        while n.find_then_pin().list_connected_pins():n=n.find_then_pin().list_connected_pins()[0].get_owning_node()
        return n
    start=tail(g.find_event_node('Construct'));end=tail(g.find_event_node('Destruct'))
    for i,method in enumerate(['Lock'+x for x in extra]+['Watch'+z for z in zones]):
        sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.CheckBox\'",MemberName="OnCheckStateChanged")'
        bind=paste(g,'AddDelegate',sig);unbind=paste(g,'RemoveDelegate',sig)
        ev=paste(g,'CustomEvent','CustomFunctionName="Order'+method+'"\nCustomProperties UserDefinedPin (PinName="bIsChecked",PinType.PinCategory="bool",DesiredPinDirection=EGPD_Output)')
        for n,y in [(bind,0),(unbind,1900)]:
            item=widgetmember(g,method);put(n,'self',item);wire(ev,'OutputDelegate',n,'Delegate');loc(n,4900+i*400,y);loc(item[0],4850+i*400,y+210)
        start=seq(start,bind);end=seq(end,unbind)
        check=gval(g,'Refreshing');guard=seq(ev,branch(g,check));n=selfcall(g,method);rules=gval(g,'Rules');put(n,'self',rules);put(n,'Wanted',src(ev,'bIsChecked'));seq(guard,n,'else')
        y=4600+i*410
        for obj,x,dy in [(ev,0,0),(guard,400,0),(check[0],250,170),(n,840,0),(rules[0],660,170)]:loc(obj,x,y+dy)
def update():
    g=graph(w,'RefreshState');tail=next(n for n in g.list_all_nodes() if n.find_execute_pin().is_valid() and n.find_then_pin().is_valid() and not n.find_then_pin().list_connected_pins())
    def render(name,value):return ui(g,'TextBlock','SetText',widgetmember(g,name),InText=value)
    ops=[gset(g,'Refreshing','true'),render('ZoneB2',textint(g,sv(g,inf('2')),'B2  Couloir · ','/3  '))]
    cost=getv(g,'CameraEnergyCost',gm);put(cost,'self',gval(g,'Rules'))
    ops.append(render('CameraCost',textint(g,calc(g,'Round',A=src(cost,'CameraEnergyCost')),'Par caméra · ',' unité/s')))
    for key,var in [('Lock'+x,doorvar(x)) for x in extra]+[('Watch'+z,cam(z)) for z in zones]:
        ops.append(ui(g,'CheckBox','SetIsChecked',widgetmember(g,key),InIsChecked=sv(g,var)))
        ops.append(ui(g,'Widget','SetIsEnabled',widgetmember(g,key),bInIsEnabled=not_(g,sv(g,'Finished'))))
    for z,label in zip(zones,names):
        prefix=' B'+z+' '+label
        numeric=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int')
        val(numeric,'Prefix',prefix+' · ');put(numeric,'InInt',sv(g,inf(z)));val(numeric,'Suffix','/3')
        value=calc(g,'SelectString',A=src(numeric,'ReturnValue'),B=prefix,bPickA=sv(g,cam(z)))
        t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',value)
        ops.append(render('ViewB'+z,src(t,'ReturnValue')))
    go(g,tail,ops+[gset(g,'Refreshing','false')])
    for i,n in enumerate(ops):
        x=11500+i*500;loc(n,x,0)
        def place(obj,x,y):
            for j,p in enumerate(obj.list_input_pins()):
                for link in p.list_connected_pins():
                    child=link.get_owning_node()
                    if not child.find_execute_pin().is_valid() and not child.find_then_pin().is_valid():
                        loc(child,x,y+j*130);place(child,x-200,y+160+j*130)
        place(n,x-60,170)
    loc(ops[-1].find_then_pin().list_connected_pins()[0].get_owning_node(),11500+len(ops)*500,0)
if __name__=='__main__':
    makeui();actions();update();save(w);print('LK UI saved')

