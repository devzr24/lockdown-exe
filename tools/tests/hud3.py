import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(pc,'ShowScreens')
if not any('WBP_Hud' in str(n.export_text()) if hasattr(n,'export_text') else False for n in g.list_all_nodes()):
    P_='/Script/UMG.'
    ui_=[n for n in g.list_all_nodes() if n.get_node_title()=='EnterUiMode'][0]
    cr=call(g,P_+'WidgetBlueprintLibrary:Create');val(cr,'WidgetType','/Game/UI/WBP_Hud.WBP_Hud_C');put(cr,'OwningPlayer',src(paste(g,'Self',''),'self'))
    av=call(g,P_+'UserWidget:AddToViewport');put(av,'self',src(cr,'ReturnValue'));val(av,'ZOrder',3)
    p=inp(ui_,'execute');a=p.list_connected_pins()[0];p.break_pin_links();link(a,inp(cr,'execute'));go(g,cr,[av,ui_])
    layout(g,entry(g))
save(pc);print('LK hud3 done',[n.get_node_title() for n in g.list_all_nodes() if n.get_class().get_name() in ('K2Node_CallFunction',)])
u.SystemLibrary.quit_editor()
