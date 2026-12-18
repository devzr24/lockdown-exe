import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
P_='/Script/UMG.'
def selfn(g):return src(paste(g,'Self',''),'self')
def lvl_is(g,name):
    n=call(g,'/Script/Engine.GameplayStatics:GetCurrentLevelName');val(n,'bRemovePrefixString','true')
    e=call(g,'/Script/Engine.KismetStringLibrary:EqualEqual_StriStri');put(e,'A',src(n,'ReturnValue'));val(e,'B',name);return n,src(e,'ReturnValue')
# fonction TogglePause
if not B.find_graph(pc,'OpenPause'):func(pc,'OpenPause')
save(pc)
g=graph(pc,'OpenPause');clean(g);e=entry(g)
ln,cond=lvl_is(g,'L_Night1_3D');guard=branch(g,cond);seq(e,ln);seq(ln,guard)
cr=call(g,P_+'WidgetBlueprintLibrary:Create');val(cr,'WidgetType','/Game/UI/WBP_Pause.WBP_Pause_C');put(cr,'OwningPlayer',selfn(g))
av=call(g,P_+'UserWidget:AddToViewport');put(av,'self',src(cr,'ReturnValue'));val(av,'ZOrder',20)
sp=call(g,'/Script/Engine.GameplayStatics:SetGamePaused');val(sp,'bPaused','true')
ui_=call(g,yfunc(pc,'EnterUiMode'));put(ui_,'self',selfn(g));put(ui_,'Focus',src(cr,'ReturnValue'))
go(g,guard,[cr,av,sp,ui_]);layout(g,e)
# Echap -> pause
g=graph(pc)
esc=[n for n in g.list_all_nodes() if 'InputKey' in n.get_class().get_name()][0]
pr=esc.find_output_pin('Pressed');old=pr.list_connected_pins()[0].get_owning_node();pr.break_pin_links()
op=call(g,yfunc(pc,'OpenPause'));put(op,'self',selfn(g));link(pr,inp(op,'execute'))
# menu principal au demarrage
bp_=g.find_event_node('ReceiveBeginPlay')
first=bp_.find_then_pin().list_connected_pins()[0].get_owning_node();bp_.find_then_pin().break_pin_links()
ln2,cond2=lvl_is(g,'L_MainMenu');br=branch(g,cond2);seq(bp_,ln2);seq(ln2,br);seq(br,first,'else')
cm=call(g,P_+'WidgetBlueprintLibrary:Create');val(cm,'WidgetType','/Game/UI/WBP_MainMenu.WBP_MainMenu_C');put(cm,'OwningPlayer',selfn(g))
am=call(g,P_+'UserWidget:AddToViewport');put(am,'self',src(cm,'ReturnValue'))
um=call(g,yfunc(pc,'EnterUiMode'));put(um,'self',selfn(g));put(um,'Focus',src(cm,'ReturnValue'))
go(g,br,[cm,am,um])
save(pc);print('LK pc2 done',old.get_name())
u.SystemLibrary.quit_editor()
