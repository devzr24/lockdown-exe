import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# BP_FPPawn : UpdateFocus (tir de rayon comme PointerPress, 10 fois par seconde par minuterie, sans Event Tick) -> GM.UpdateFocusPrompt(cible)
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
if not B.find_graph(fp,'UpdateFocus'):func(fp,'UpdateFocus');save(fp)
g=graph(fp,'UpdateFocus');clean(g);e=entry(g)
cam=getv(g,'Camera');cam2=getv(g,'Camera')
loc=call(g,'/Script/Engine.SceneComponent:K2_GetComponentLocation');put(loc,'self',src(cam,'Camera'))
fwd=call(g,'/Script/Engine.SceneComponent:GetForwardVector');put(fwd,'self',src(cam2,'Camera'))
end=calc(g,'Add_VectorVector',A=src(loc,'ReturnValue'),B=calc(g,'Multiply_VectorFloat',A=src(fwd,'ReturnValue'),B=gval(g,'LeverReach')))
tr=call(g,'/Script/Engine.KismetSystemLibrary:LineTraceSingle');put(tr,'Start',src(loc,'ReturnValue'));put(tr,'End',end);val(tr,'TraceChannel','TraceTypeQuery1')
seq(e,tr)
bh=call(g,'/Script/Engine.GameplayStatics:BreakHitResult');wire(tr,'OutHit',bh,'Hit')
gmr=getter(g,gm);up=call(g,yfunc(gm,'UpdateFocusPrompt'));put(up,'self',src(gmr,'ReturnValue'));put(up,'Target',src(bh,'HitActor'))
go(g,tr,[gmr,up]);layout(g,e)
ok=B.compile_blueprint(fp)
if not ok:
    for n in g.list_all_nodes():
        try:
            m=n.get_editor_property('error_msg')
            if m:print('LK ERR',n.get_node_title(),m)
        except Exception as ex:print('LK noerr attr',ex);break
assert ok;save(fp)
# BeginPlay : minuterie repetee
g=graph(fp);bp=g.find_event_node('ReceiveBeginPlay') or B.add_event_override(fp,'ReceiveBeginPlay',(0,600))
if not any(n.get_node_title()=='SetTimer by Function Name' and inp(n,'FunctionName').get_pin_value()=='UpdateFocus' for n in g.list_all_nodes()):
    t=timer(g,'UpdateFocus',0.1,True);seq(bp,t)
assert B.compile_blueprint(fp);save(fp);print('LK step20c OK')
u.SystemLibrary.quit_editor()
