import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(pc);clean(g)
start=g.find_event_node('ReceiveBeginPlay')
widget=new(g,'UserInterface|CreateWidget');val(widget,'Class',assetpath(w))
self_=src(paste(g,'Self',''),'self')
put(widget,'OwningPlayer',self_)
view=call(g,'/Script/UMG.UserWidget:AddToViewport');put(view,'self',src(widget,'ReturnValue'))
mode=call(g,'/Script/UMG.WidgetBlueprintLibrary:SetInputMode_UIOnlyEx');put(mode,'PlayerController',self_);put(mode,'InWidgetToFocus',src(widget,'ReturnValue'))
cursor=setv(g,'bShowMouseCursor');val(cursor,'bShowMouseCursor','true')
go(g,start,[widget,view,mode,cursor]);layout(g,start);save(pc)
world=u.EditorLoadingAndSavingUtils.load_map('/Game/Maps/L_Night1')
level=u.find_object(world,'PersistentLevel.L_Night1')
lg=graph(level)
lg.remove_nodes([n for n in lg.list_all_nodes() if n.get_class().get_name()!='K2Node_Event'])
assert B.compile_blueprint(level)
assert u.EditorLoadingAndSavingUtils.save_map(world,'/Game/Maps/L_Night1')
for name in ['DoorCaption','EnergyHint','ZoneB2','DoorLegend','ZoneB3']:
    wid=u.find_object(w,'WidgetTree.'+name)
    print('LK '+name+' '+str(wid.get_editor_property('text')) if wid else 'LK missing')

