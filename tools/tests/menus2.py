import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import widgetmember,ui
P_='/Script/UMG.'
def selfn(g):return src(paste(g,'Self',''),'self')
def snd2(g,path):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',path);return n
def totext(g,s):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',s);return src(t,'ReturnValue')
CLICK='/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'
sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
def setup(path,names):
    w=u.load_asset(path);assert B.compile_blueprint(w)
    g=graph(w);clean(g)
    cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
    return w,g,cons
def hook(g,btn,evn):
    bind=paste(g,'AddDelegate',sig);put(bind,'self',widgetmember(g,btn))
    ev=paste(g,'CustomEvent','CustomFunctionName="%s"'%evn);wire(ev,'OutputDelegate',bind,'Delegate');return bind,ev
def quit_steps(g):
    gmr=getter(g,gm);q=call(g,yfunc(gm,'RequestQuit'));put(q,'self',src(gmr,'ReturnValue'));return [gmr,q]
def openlevel(g,lv='L_Night1_3D'):
    n=call(g,'/Script/Engine.GameplayStatics:OpenLevel');val(n,'LevelName',lv);return n
def unpause(g):
    n=call(g,'/Script/Engine.GameplayStatics:SetGamePaused');val(n,'bPaused','false');return n
# ---- Menu principal
w,g,cons=setup('/Game/UI/WBP_MainMenu',None)
b1,e1=hook(g,'PlayButton','OnPlay');b2,e2=hook(g,'OptionsButton','OnOptions');b3,e3=hook(g,'QuitButton','OnQuit')
go(g,e1,[snd2(g,CLICK),openlevel(g)])
gsr=getter(g,gs)
cur=getv(g,'ReduceEffects',gs);put(cur,'self',src(gsr,'ReturnValue'))
newv=calc(g,'Not_PreBool',A=src(cur,'ReduceEffects')) if False else None
nt=call(g,'/Script/Engine.KismetMathLibrary:Not_PreBool');put(nt,'A',src(cur,'ReduceEffects'))
setfx=setv(g,'ReduceEffects',gs);put(setfx,'self',src(gsr,'ReturnValue'));put(setfx,'ReduceEffects',src(nt,'ReturnValue'))
sel=call(g,'/Script/Engine.KismetMathLibrary:SelectString');val(sel,'A','EFFETS RÉDUITS : OUI');val(sel,'B','EFFETS RÉDUITS : NON');put(sel,'bPickA',src(cur,'ReduceEffects'))
lab=ui(g,'TextBlock','SetText',widgetmember(g,'OptionsButtonLabel'),InText=totext(g,src(sel,'ReturnValue')))
go(g,e2,[snd2(g,CLICK),gsr,setfx,lab])
go(g,e3,[snd2(g,CLICK)]+quit_steps(g))
go(g,cons,[b1,b2,b3]);layout(g,cons);assert B.compile_blueprint(w);save(w);print('LK menu graph')
# ---- Pause
w,g,cons=setup('/Game/UI/WBP_Pause',None)
b1,e1=hook(g,'ResumeButton','OnResume');b2,e2=hook(g,'RestartButton','OnRestart');b3,e3=hook(g,'QuitButton','OnQuit')
pcr=getter(g,pc);eg=call(g,yfunc(pc,'EnterGameMode'));put(eg,'self',src(pcr,'ReturnValue'))
rm=call(g,P_+'Widget:RemoveFromParent');put(rm,'self',selfn(g))
go(g,e1,[snd2(g,CLICK),unpause(g),pcr,eg,rm])
go(g,e2,[snd2(g,CLICK),unpause(g),openlevel(g)])
go(g,e3,[snd2(g,CLICK),unpause(g),openlevel(g,'L_MainMenu')])
go(g,cons,[b1,b2,b3]);layout(g,cons);assert B.compile_blueprint(w);save(w);print('LK pause graph')
u.SystemLibrary.quit_editor()
