import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from rescue_rules import not_
from radio import strcall
Bt=B.get_basic_type_by_name
b=u.load_asset('/Game/Blueprints/BP_DoorLever')
RET=[]
for nm in ('IsLocked','Refresh','AnimStep','Interact'):
    if B.find_graph(b,nm):B.remove_function_graph(b,nm)
    f=func(b,nm)
    if nm=='IsLocked':RET.append(f.add_graph_output_parameter('Locked',Bt('bool')))
save(b)
def me(n):return call(g,yfunc(b,n))
def sc(g,n):return call(g,yfunc(b,n))
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def comp(g,name):return src(getv(g,name),name)
# ---- IsLocked
g=graph(b,'IsLocked');clean(g);e=entry(g)
ident=strcall(g,'ToLower',SourceString=strcall(g,'Trim',SourceString=gval(g,'DoorId')))
prev=e;pin='then'
for i,x in enumerate(edges):
    m=branch(g,strcall(g,'EqualEqual_StrStr',A=ident,B='b%s b%s'%(x[0],x[1])));seq(prev,m,pin);prev=m;pin='else'
    r=RET[0] if i==0 else g.add_return_node()
    print('LK rpins',i,pins(r));v=sv(g,doorvar(x));print('LK v',doorvar(x),v[1],pins(v[0]))
    put(r,'Locked',v);seq(m,r)
r=g.add_return_node();put(r,'Locked','false');seq(prev,r,'else');layout(g,e)
# ---- Refresh
g=graph(b,'Refresh');clean(g);e=entry(g)
L=sc(g,'IsLocked');put(L,'self',src(paste(g,'Self',''),'self'));seq(e,L)
br=branch(g,src(L,'Locked'));seq(L,br)
tr=gset(g,'TargetAngle','40');fa=gset(g,'TargetAngle','-40')
mr=pcall(g,'/Script/Engine.PrimitiveComponent:SetMaterial',self=comp(g,'Lamp'),ElementIndex=0);val(mr,'Material','/Game/LOCKDOWN/Materials/M_LampRed.M_LampRed')
mg=pcall(g,'/Script/Engine.PrimitiveComponent:SetMaterial',self=comp(g,'Lamp'),ElementIndex=0);val(mg,'Material','/Game/LOCKDOWN/Materials/M_LampGreen.M_LampGreen')
go(g,br,[tr,mr]);go(g,br,[fa,mg],'else')
word=calc(g,'SelectString',A=' : VERROUILLÉE',B=' : OUVERTE',bPickA=src(L,'Locked'))
text=src(call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText'),'ReturnValue')
cn=strcall(g,'Concat_StrStr',A=gval(g,'DoorName'),B=word)
t=[n for n in g.list_all_nodes() if n.get_node_title()=='To Text (String)'][-1];put(t,'InString',cn)
st=pcall(g,'/Script/Engine.TextRenderComponent:K2_SetText',self=comp(g,'Label'));wire(t,'ReturnValue',st,'Value') if inp(st,'Value').is_valid() else put(st,'Text',src(t,'ReturnValue'))
tm=timer(g,'AnimStep',0.02,True)
seq(mr,st);seq(mg,st);seq(st,tm);layout(g,e)
# ---- AnimStep
g=graph(b,'AnimStep');clean(g);e=entry(g)
ip=pcall(g,K+'FInterpTo_Constant' if False else K+'FInterpTo_Constant',Current=gval(g,'CurAngle'),Target=gval(g,'TargetAngle'),DeltaTime=0.02,InterpSpeed=gval(g,'Speed')) if False else None
ip=call(g,K+'FInterpTo_Constant');put(ip,'Current',gval(g,'CurAngle'));put(ip,'Target',gval(g,'TargetAngle'));put(ip,'DeltaTime',0.02);put(ip,'InterpSpeed',gval(g,'Speed'))
s1=gset(g,'CurAngle',src(ip,'ReturnValue'))
rot=call(g,K+'MakeRotator');put(rot,'Pitch',gval(g,'CurAngle'));put(rot,'Roll',0);put(rot,'Yaw',0)
sr=pcall(g,'/Script/Engine.SceneComponent:K2_SetRelativeRotation',self=comp(g,'Pivot'),NewRotation=src(rot,'ReturnValue'))
done=branch(g,calc(g,'EqualEqual_DoubleDouble',A=gval(g,'CurAngle'),B=gval(g,'TargetAngle')))
go(g,e,[s1,sr,done]);seq(done,timer(g,'AnimStep'))
layout(g,e)
# ---- Interact
g=graph(b,'Interact');clean(g);e=entry(g)
rq=call(g,yfunc(gm,'RequestDoorToggle'));put(rq,'self',gval(g,'Rules'));put(rq,'DoorId',gval(g,'DoorId'));put(rq,'Source',0);seq(e,rq)
ok=branch(g,src(rq,'Success'));seq(rq,ok)
def snd(path):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySoundAtLocation');val(n,'Sound',path)
    put(n,'Location',src(call(g,'/Script/Engine.Actor:K2_GetActorLocation'),'ReturnValue'));return n
c1=snd('/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click');seq(ok,c1)
d1=snd('/Game/LOCKDOWN/Audio/UI/SW_UI_Denied.SW_UI_Denied');seq(ok,d1,'else')
t2=src(call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText'),'ReturnValue')
tn=[n for n in g.list_all_nodes() if n.get_node_title()=='To Text (String)'][-1];put(tn,'InString',strcall(g,'Concat_StrStr',A=gval(g,'DoorName'),B=' : REFUSÉ'))
st=pcall(g,'/Script/Engine.TextRenderComponent:K2_SetText',self=comp(g,'Label'))
if inp(st,'Value').is_valid():wire(tn,'ReturnValue',st,'Value')
else:wire(tn,'ReturnValue',st,'Text')
go(g,d1,[st,timer(g,'Refresh',1.5)]);layout(g,e)
save(b)
# ---- EventGraph
g=graph(b)
for n in g.list_all_nodes():
    if n.get_class().get_name() not in ('K2Node_Event',):g.remove_nodes([n])
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
r1=getter(g,gs);r2=getter(g,gm)
rowc=new(g,'Utilities|GetDataTableRow');val(rowc,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(rowc,'RowName','Night1')
brk=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(rowc,'ReturnValue',brk,'S_Balance')
fld=next(str(p.get_pin_name()) for p in brk.list_output_pins() if str(p.get_pin_name()).startswith('LeverReachSeconds_'))
spd=gset(g,'Speed',calc(g,'Divide_DoubleDouble',A='80',B=src(brk,fld)))
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),r2,gset(g,'Rules',src(r2,'ReturnValue')),rowc,spd,bind,sc(g,'Refresh')])
seq(cb,sc(g,'Refresh'))
try:
    ep=B.add_event_override(b,'ReceiveEndPlay',(0,0))
    rm=paste(g,'RemoveDelegate',props);put(rm,'self',state(g));wire(cb,'OutputDelegate',rm,'Delegate');seq(ep,rm)
except Exception as ex:print('LK endplay skip',ex)
layout(g,bp_)
save(b);print('LK lever2 done')
u.SystemLibrary.quit_editor()
