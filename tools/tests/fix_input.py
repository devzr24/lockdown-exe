import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');zv=u.load_asset('/Game/Blueprints/BP_ZoneVolume')
def gmcall(g,fn):
    r=getter(g,gm);c=call(g,yfunc(gm,fn));wire(r,'ReturnValue',c,'self');return r,c
g=graph(fp)
g.remove_nodes(list(g.list_all_nodes()))
n=0
def axis(name,fn,vec=None):
    global n;n+=1
    ev=paste(g,'InputAxisEvent','bInternalEvent=True\nCustomFunctionName="InpAxisEvt_%s_%d"\nbOverrideParentBinding=True\nInputAxisName="%s"'%(name,n,name))
    if vec:
        v=call(g,'/Script/Engine.Actor:'+vec)
        m=call(g,'/Script/Engine.Pawn:AddMovementInput');wire(v,'ReturnValue',m,'WorldDirection');wire(ev,'AxisValue',m,'ScaleValue');seq(ev,m)
    else:
        m=call(g,'/Script/Engine.Pawn:'+fn);wire(ev,'AxisValue',m,'Val');seq(ev,m)
axis('MoveForward',None,'GetActorForwardVector');axis('MoveRight',None,'GetActorRightVector')
axis('Turn','AddControllerYawInput');axis('LookUp','AddControllerPitchInput')
ia=paste(g,'InputAction','InputActionName="Interact"')
for pin,f in (('Pressed','PressPointerKey'),('Released','ReleasePointerKey')):
    c=call(g,'/Script/UMG.WidgetInteractionComponent:'+f)
    gv=getv(g,'ScreenPointer');wire(gv,'ScreenPointer',c,'self');val(c,'Key','(KeyName="LeftMouseButton")')
    link(out(ia,pin),inp(c,'execute'))
ov=B.add_event_override(fp,'ReceiveActorBeginOverlap',(0,0))
cast=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%zv.generated_class().get_path_name())
wire(ov,'OtherActor',cast,'Object');seq(ov,cast)
r,c=gmcall(g,'SetPlayerZone')
asz=[p for p in cast.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
zi=getv(g,'ZoneId',zv);link(asz,inp(zi,'self'));wire(zi,'ZoneId',c,'ZoneId')
ic=getv(g,'IsConsoleZone',zv);link(asz,inp(ic,'self'));wire(ic,'IsConsoleZone',c,'AtConsole')
seq(cast,r);seq(r,c)
for i,nd in enumerate(g.list_all_nodes()):pass
save(fp);print('LK rebuilt')
u.SystemLibrary.quit_editor()
