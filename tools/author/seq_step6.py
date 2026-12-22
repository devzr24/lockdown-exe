# PC_Lockdown.ShowScreens : cree WBP_Sequence (ZOrder 4, au-dessus du HUD, sous le bilan).
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
g=graph(pc,'ShowScreens');e=entry(g)
if not any('WBP_Sequence' in str(inp(n,'WidgetType').get_pin_value()) for n in g.list_all_nodes() if inp(n,'WidgetType').is_valid()):
    first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
    mk=call(g,UMG+'WidgetBlueprintLibrary:Create');val(mk,'WidgetType','/Game/UI/WBP_Sequence.WBP_Sequence_C');put(mk,'OwningPlayer',selfpin(g))
    ad=call(g,UMG+'UserWidget:AddToViewport');put(ad,'self',src(mk,'ReturnValue'));val(ad,'ZOrder','4')
    before(g,first,[mk,ad]);layout(g,e)
save(pc);print('LK PASS seq_step6');u.SystemLibrary.quit_editor()
