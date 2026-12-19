import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from morale import isstate
Bt=B.get_basic_type_by_name
b=u.load_asset('/Game/Blueprints/BP_GuideMarker');assert b
def selfn(g):return src(paste(g,'Self',''),'self')
g=graph(b,'Refresh');clean(g);e=entry(g)
def N(x):return calc(g,'Not_PreBool',A=x)
def AND(*xs):
    r=xs[0]
    for x in xs[1:]:r=calc(g,'BooleanAND',A=r,B=x)
    return r
def OR(a,c):return calc(g,'BooleanOR',A=a,B=c)
def ph(k):return calc(g,'EqualEqual_ByteByte',A=sv(g,'Phase'),B=str(k))
base=AND(sv(g,'GuidedRun'),sv(g,'ShiftStarted'),N(sv(g,'Finished')))
c0=AND(base,ph(1),sv(g,'DoorLocked'),N(sv(g,'LockedB15')))
c1=AND(base,ph(1),N(sv(g,'LockedB15')))
c2=AND(base,ph(1),sv(g,'LockedB15'),N(sv(g,'DoorLocked')),N(sv(g,'LockedB12')))
waiting=OR(isstate(g,'G1',0),isstate(g,'G2',0))
c3=AND(base,ph(2),waiting,N(sv(g,'LockedB12')))
c4=AND(base,ph(2),waiting,sv(g,'LockedB12'),calc(g,'EqualEqual_IntInt',A=sv(g,'PlayerZoneId'),B='2'))
def m(k):return calc(g,'EqualEqual_ByteByte',A=src(getv(g,'Mode'),'Mode'),B=str(k))
show=OR(OR(OR(AND(m(0),c0),AND(m(1),c1)),OR(AND(m(2),c2),AND(m(3),c3))),AND(m(4),c4))
sv_=call(g,'/Script/Engine.SceneComponent:SetVisibility');put(sv_,'self',src(getv(g,'Label'),'Label'));put(sv_,'bNewVisibility',show)
go(g,e,[sv_]);layout(g,e)
g=graph(b);clean(g)
bp_=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(b,'ReceiveBeginPlay',(0,0))
r1=getter(g,gs)
props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
rf=call(g,yfunc(b,'Refresh'));put(rf,'self',selfn(g))
props2=props.replace('OnStateChanged','OnPlayerZoneChanged')
bind2=paste(g,'AddDelegate',props2);put(bind2,'self',state(g))
cb2=g.add_custom_event_node('ZoneChanged');wire(cb2,'OutputDelegate',bind2,'Delegate')
go(g,bp_,[r1,gset(g,'State',src(r1,'ReturnValue')),bind,bind2,rf])
rf2=call(g,yfunc(b,'Refresh'));put(rf2,'self',selfn(g));seq(cb,rf2)
rf3=call(g,yfunc(b,'Refresh'));put(rf3,'self',selfn(g));seq(cb2,rf3)
layout(g,bp_)
assert B.compile_blueprint(b);save(b);print('LK guide bp ok v4')
u.SystemLibrary.quit_editor()
