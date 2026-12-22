# WBP_Sequence : objectif, sous-titre et invite des sequences ; fondu par la camera du joueur. Aucun Tick.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from cadre import cadre
from ui import add
from radio import strcall
P_='/Game/UI/WBP_Sequence'
if A.does_asset_exist(P_):A.delete_asset(P_)
f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
w=u.AssetToolsHelpers.get_asset_tools().create_asset('WBP_Sequence','/Game/UI',u.WidgetBlueprint,f)
tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'Root') or u.find_object(tree,'CanvasPanel_0')
T=Tree('WBP_Sequence')
if root is None:
    root=T.make(u.CanvasPanel,'Root',True);VOID.call_method('SetObjectPropertyByName',(tree,'RootWidget',root))
root.set_visibility(u.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
def band(n,anchor,pos,align,px,color,accent,wrap):   # memes places et meme style que le HUD de nuit
    L=T.layer(root,n+'Layer',hidden=True)
    t=T.make(u.TextBlock,n+'Text',True);T.style(t,px,color,mono=True,center=anchor[0]>0);cadre(T,L,t,n+'Frame',anchor,pos,align,wrap,accent)
band('Objective',(0,0),(44,36),(0,0),23,INK,AMBER,420)
band('Subtitle',(.5,1),(0,-40),(.5,1),18,INK,MINT,960)
band('Prompt',(.5,.5),(0,44),(.5,0),18,INK,AMBER,700)
B.compile_blueprint(w);add(w,'Fading',B.get_basic_type_by_name('bool'));func(w,'Refresh');assert B.compile_blueprint(w)
g=graph(w,'Refresh');clean(g);e=entry(g)
gsn=getter(g,gs);q=lambda v:of(g,gs,v,src(gsn,'ReturnValue'))
def show(n,text,cond):
    st=settext(g,n+'Text',text)
    by=call(g,K+'Conv_IntToByte');put(by,'InInt',calc(g,'SelectInt',A='3',B='1',bPickA=cond))
    en=paste(g,'CastByteToEnum','Enum="/Script/CoreUObject.Enum\'/Script/UMG.ESlateVisibility\'"\nbSafe=True');put(en,next(str(p.get_pin_name()) for p in en.list_input_pins()),src(by,'ReturnValue'))
    v=call(g,UMG+'Widget:SetVisibility');put(v,'self',widgetmember(g,n+'Layer'));put(v,'InVisibility',src(en,next(str(p.get_pin_name()) for p in en.list_output_pins())))
    return [st,v]
full=lambda s:strcall(g,'NotEqual_StrStr',A=s,B='')
seqon=both(g,calc(g,'InRange_IntInt',Value=q('SeqState'),Min='1',Max='5'),not_(g,q('SeqFade')))
steps=[gsn]+show('Objective',q('SeqObjective'),both(g,seqon,full(q('SeqObjective'))))+show('Subtitle',q('SeqSubtitle'),both(g,seqon,full(q('SeqSubtitle'))))+show('Prompt',q('FocusPrompt'),both(g,seqon,full(q('FocusPrompt'))))
last=go(g,e,steps)
chg=branch(g,calc(g,'NotEqual_BoolBool',A=q('SeqFade'),B=gval(g,'Fading')));seq(last,chg)
gmn=getter(g,gm);cam=call(g,'/Script/Engine.GameplayStatics:GetPlayerCameraManager')
fd=call(g,'/Script/Engine.PlayerCameraManager:StartCameraFade');put(fd,'self',src(cam,'ReturnValue'))
put(fd,'FromAlpha',calc(g,'SelectFloat',A='0',B='1',bPickA=q('SeqFade')));put(fd,'ToAlpha',calc(g,'SelectFloat',A='1',B='0',bPickA=q('SeqFade')))
put(fd,'Duration',of(g,gm,'SeqFadeSeconds',src(gmn,'ReturnValue')));val(fd,'Color','(R=0.0,G=0.0,B=0.0,A=1.0)');val(fd,'bHoldWhenFinished','true')
go(g,chg,[gset(g,'Fading',q('SeqFade')),gmn,fd]);layout(g,e);assert B.compile_blueprint(w)
g=graph(w);clean(g);cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
gsn,bind,ev=on_state(g,'OnSequence');seq(ev,call(g,yfunc(w,'Refresh')));go(g,cons,[gsn,bind,call(g,yfunc(w,'Refresh'))])
unbind_on_destruct(w,g,ev);layout(g,cons);T.save();print('LK PASS seq_step5');u.SystemLibrary.quit_editor()
