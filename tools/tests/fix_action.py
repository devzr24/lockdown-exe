import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp)
# supprimer l'ancien nœud d'action et ses appels
rm=[]
for n in g.list_all_nodes():
    t=str(n.get_node_title())
    if n.get_class().get_name() in ('K2Node_InputAction','K2Node_InputActionEvent') or t in ('PressPointerKey','ReleasePointerKey'):rm.append(n)
print('LK removing',[str(n.get_node_title()) for n in rm])
g.remove_nodes(rm)
for name,fn in (('PointerPress','PressPointerKey'),('PointerRelease','ReleasePointerKey')):
    if not B.find_graph(fp,name):func(fp,name)
    f=graph(fp,name);clean(f);e=entry(f)
    c=call(f,'/Script/UMG.WidgetInteractionComponent:'+fn)
    gv=getv(f,'ScreenPointer');wire(gv,'ScreenPointer',c,'self');val(c,'Key','(KeyName=LeftMouseButton)')
    seq(e,c);loc(c,300,0)
assert B.compile_blueprint(fp) is not False
for pin_evt,fnname,i in (('IE_Pressed','PointerPress',1),('IE_Released','PointerRelease',2)):
    ev=paste(g,'InputActionEvent','bInternalEvent=True\nCustomFunctionName="InpActEvt_Interact_%d"\nbConsumeInput=True\nbExecuteWhenPaused=False\nbOverrideParentBinding=True\nInputActionName="Interact"\nInputKeyEvent=%s'%(i,pin_evt))
    print('LK evt pins',pins(ev))
    c=call(g,yfunc(fp,fnname));c.set_node_pos((400,600+i*200))
    seq(ev,c)
save(fp);print('LK saved')
u.SystemLibrary.quit_editor()
