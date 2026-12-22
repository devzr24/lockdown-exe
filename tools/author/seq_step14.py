# PC_Lockdown : le briefing sort de ShowScreens (ShowBriefing), affiche quand le GameMode publie SeqState 3. ShowScreens finit par GM.StartPrologue.
import os,sys
sys.path.insert(0,os.environ["LOCK_AUTHOR"])
from menu25 import *
from ui import add
add(pc,'BriefingShown',B.get_basic_type_by_name('bool'))
if not B.find_graph(pc,'ShowBriefing'):func(pc,'ShowBriefing')
save(pc);IN='/Game/UI/WBP_Intro.WBP_Intro_C'
g=graph(pc,'ShowBriefing');clean(g);e=entry(g)
b=branch(g,not_(g,gval(g,'BriefingShown')));seq(e,b)
mk=call(g,UMG+'WidgetBlueprintLibrary:Create');val(mk,'WidgetType',IN);put(mk,'OwningPlayer',selfpin(g));rv=src(mk,'ReturnValue')
ad=call(g,UMG+'UserWidget:AddToViewport');put(ad,'self',rv);val(ad,'ZOrder','9')
ui_=call(g,yfunc(pc,'EnterUiMode'));put(ui_,'Focus',rv)
k=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%IN);put(k,'Object',rv)
fs=call(g,'/Game/UI/WBP_Intro.WBP_Intro_C:FocusStart');put(fs,'self',src(k,next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As'))))
go(g,b,[gset(g,'BriefingShown','true'),mk,ad,ui_,k,fs]);layout(g,e)
g=graph(pc,'ShowScreens');e=entry(g);N=g.list_all_nodes()
if any('WBP_Intro' in str(inp(n,'WidgetType').get_pin_value()) for n in N if inp(n,'WidgetType').is_valid()):
    clean(g);prev=[]
    for w_,z in (('WBP_Sequence',4),('WBP_End',5),('WBP_Hud',3)):
        mk=call(g,UMG+'WidgetBlueprintLibrary:Create');val(mk,'WidgetType','/Game/UI/%s.%s_C'%(w_,w_));put(mk,'OwningPlayer',selfpin(g))
        ad=call(g,UMG+'UserWidget:AddToViewport');put(ad,'self',src(mk,'ReturnValue'));val(ad,'ZOrder',str(z));prev+=[mk,ad]
    r=getter(g,gm);s=call(g,yfunc(gm,'StartPrologue'));put(s,'self',src(r,'ReturnValue'))
    gsn,bind,ev=None,None,None
    go(g,e,prev+[r,s]);layout(g,e)
g=graph(pc)
if not any('OnSequencePC' in n.get_node_title() for n in g.list_all_nodes()):
    ss_n=next(n for n in g.list_all_nodes() if n.get_node_title()=='ShowScreens')
    gsn,bind,ev=on_state(g,'OnSequencePC');before(g,ss_n,[gsn,bind])
    gn=getter(g,gs);b=branch(g,calc(g,'EqualEqual_IntInt',A=of(g,gs,'SeqState',src(gn,'ReturnValue')),B='3'));go(g,ev,[gn,b,call(g,yfunc(pc,'ShowBriefing'))])
save(pc);print('LK PASS seq_step14');u.SystemLibrary.quit_editor()
