import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
if not B.find_graph(gm,'RequestQuit'):
    f=func(gm,'RequestQuit')
    quitnode=call(f,SYS+'QuitGame')
    seq(entry(f),quitnode);layout(f,entry(f));save(gm)
g=graph(pc);clean(g)
start=g.find_event_node('ReceiveBeginPlay')
widget=new(g,'UserInterface|CreateWidget');val(widget,'Class',assetpath(w))
self_=src(paste(g,'Self',''),'self')
put(widget,'OwningPlayer',self_)
view=call(g,'/Script/UMG.UserWidget:AddToViewport');put(view,'self',src(widget,'ReturnValue'))
mode=call(g,'/Script/UMG.WidgetBlueprintLibrary:SetInputMode_GameAndUIEx');put(mode,'PlayerController',self_);val(mode,'bHideCursorDuringCapture','false')
cursor=setv(g,'bShowMouseCursor');val(cursor,'bShowMouseCursor','true')
go(g,start,[widget,view,mode,cursor]);layout(g,start)
key=paste(g,'InputKey','InputKey=Escape\nbExecuteWhenPaused=True')
print('LK',key.get_node_title(),pins(key))
rules=getter(g,gm);quitnode=call(g,yfunc(gm,'RequestQuit'));put(quitnode,'self',src(rules,'ReturnValue'))
seq(key,rules,'Pressed');seq(rules,quitnode)
loc(key,0,1050);loc(rules,380,1050);loc(quitnode,880,1050)
save(pc);print('LK saved')

