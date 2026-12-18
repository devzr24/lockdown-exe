import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from ui import widgetmember,ui,textint
from radio import strcall
Bt=B.get_basic_type_by_name
P_='/Script/UMG.'
def selfn(g):return src(paste(g,'Self',''),'self')
def snd2(g,path,pitch=1.0):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',path);val(n,'PitchMultiplier',pitch);return n
def totext(g,s):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',s);return src(t,'ReturnValue')
# ---------- PC : fonctions de mode d entree et creation des ecrans
def pc_funcs():
    for nm in ('EnterUiMode','EnterGameMode','ShowScreens'):
        if B.find_graph(pc,nm):B.remove_function_graph(pc,nm)
    f1=func(pc,'EnterUiMode');f1.add_graph_input_parameter('Focus',B.get_object_reference_type(u.UserWidget.static_class()),'')
    func(pc,'EnterGameMode');func(pc,'ShowScreens');save(pc)
    g=graph(pc,'EnterUiMode');e=entry(g)
    m=call(g,P_+'WidgetBlueprintLibrary:SetInputMode_UIOnlyEx');put(m,'PlayerController',selfn(g));put(m,'InWidgetToFocus',src(e,'Focus'));val(m,'InMouseLockMode','DoNotLock')
    cur=setv(g,'bShowMouseCursor');val(cur,'bShowMouseCursor','true');go(g,e,[m,cur]);layout(g,e)
    g=graph(pc,'EnterGameMode');e=entry(g)
    m=call(g,P_+'WidgetBlueprintLibrary:SetInputMode_GameOnly');put(m,'PlayerController',selfn(g))
    cur=setv(g,'bShowMouseCursor');val(cur,'bShowMouseCursor','false');go(g,e,[m,cur]);layout(g,e)
    g=graph(pc,'ShowScreens');e=entry(g)
    nodes=[]
    ws=[]
    for cls in ('WBP_End','WBP_Intro'):
        cr=call(g,P_+'WidgetBlueprintLibrary:Create');val(cr,'WidgetType','/Game/UI/%s.%s_C'%(cls,cls));put(cr,'OwningPlayer',selfn(g))
        av=call(g,P_+'UserWidget:AddToViewport');put(av,'self',src(cr,'ReturnValue'));val(av,'ZOrder',5 if cls=='WBP_End' else 9)
        nodes+=[cr,av];ws.append(src(cr,'ReturnValue'))
    ui_=call(g,yfunc(pc,'EnterUiMode'));put(ui_,'self',selfn(g));put(ui_,'Focus',ws[1])
    go(g,e,nodes+[ui_]);layout(g,e)
    # appel depuis BeginPlay, apres le mode 3D
    g=graph(pc)
    cursor=[n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_VariableSet' and 'bShowMouseCursor' in n.get_node_title()]
    print('LK cursor nodes',[n.get_name() for n in cursor])
    last=cursor[0]
    sh=call(g,yfunc(pc,'ShowScreens'));seq(last,sh);loc(sh,2700,-500)
    save(pc);print('LK pc ok')
# ---------- WBP_Intro
def intro():
    w=u.load_asset('/Game/UI/WBP_Intro')
    if not B.find_graph(w,'x'):pass
    g=graph(w);clean(g)
    cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
    sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
    chain=[]
    for btn,evn,guided in (('StartGuided','OnGuided','true'),('StartFree','OnFree','false')):
        bind=paste(g,'AddDelegate',sig);put(bind,'self',widgetmember(g,btn))
        ev=paste(g,'CustomEvent','CustomFunctionName="%s"'%evn);wire(ev,'OutputDelegate',bind,'Delegate');chain.append(bind)
        gmr=getter(g,gm);bs=call(g,yfunc(gm,'BeginShift'));put(bs,'self',src(gmr,'ReturnValue'));val(bs,'Guided',guided)
        pcr=getter(g,pc);eg=call(g,yfunc(pc,'EnterGameMode'));put(eg,'self',src(pcr,'ReturnValue'))
        rm=call(g,P_+'Widget:RemoveFromParent');put(rm,'self',selfn(g))
        go(g,ev,[gmr,bs,snd2(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'),pcr,eg,rm])
    go(g,cons,chain);layout(g,cons)
    save(w);print('LK intro graph')
# ---------- WBP_End
def end():
    w=u.load_asset('/Game/UI/WBP_End')
    for n in ('State','Shown'):pass
    g0=graph(w)
    assert g0.add_member_variable('State',B.get_object_reference_type(gs.generated_class()),'')
    assert g0.add_member_variable('Shown',Bt('bool'),'false')
    if not B.find_graph(w,'Refresh'):func(w,'Refresh')
    save(w)
    g=graph(w,'Refresh');clean(g);e=entry(g)
    gate=branch(g,both(g,sv(g,'Finished'),both(g,not_(g,sv(g,'FinalDecision')),not_(g,gval(g,'Shown')))));seq(e,gate)
    def part(var):
        b=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(b,'S_Group',sv(g,var))
        d={str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
        return d['Size'],calc(g,'EqualEqual_ByteByte',A=d['Status'],B='3')
    s1,e1=part('Group');s2,e2=part('SecondGroup')
    evac=calc(g,'Add_IntInt',A=calc(g,'SelectInt',A=s1,B='0',bPickA=e1),B=calc(g,'SelectInt',A=s2,B='0',bPickA=e2))
    total=calc(g,'Add_IntInt',A=s1,B=s2);lost=calc(g,'Subtract_IntInt',A=total,B=evac)
    a=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');val(a,'Prefix','Survivants évacués : ');put(a,'InInt',evac);val(a,'Suffix',' sur ')
    st1=totext(g,strcall(g,'Concat_StrStr',A=src(a,'ReturnValue'),B=strcall(g,'Conv_IntToString',InInt=total)))
    st2=textint(g,lost,'Perdus : ')
    dawn=calc(g,'SelectString',A='Aube atteinte : oui',B='Aube non atteinte : la nuit s’est terminée avant l’aube',bPickA=calc(g,'LessEqual_DoubleDouble',A=sv(g,'Remaining'),B='0.5'))
    st3=totext(g,dawn)
    def wset(name,txt):return ui(g,'TextBlock','SetText',widgetmember(g,name),InText=txt)
    def vis(name,v):
        n=ui(g,'Widget','SetVisibility',widgetmember(g,name));val(n,'InVisibility',v);return n
    texts=[wset('Stats1',st1),wset('Stats2',st2),wset('Stats3',st3),wset('Outcome',sv(g,'Outcome')),wset('Epilogue',sv(g,'Epilogue'))]
    shown=gset(g,'Shown','true')
    own=vis_self=call(g,P_+'Widget:SetVisibility');put(own,'self',selfn(g));val(own,'InVisibility','Visible')
    pcr=getter(g,pc);eu=call(g,yfunc(pc,'EnterUiMode'));put(eu,'self',src(pcr,'ReturnValue'));put(eu,'Focus',selfn(g))
    win=branch(g,calc(g,'Greater_IntInt',A=evac,B='0'))
    go(g,gate,[shown]+texts+[own,pcr,eu,win])
    go(g,win,[vis('TitleWin','Visible'),vis('TitleLose','Collapsed'),snd2(g,'/Game/LOCKDOWN/Audio/UI/SW_Sys_PowerUp.SW_Sys_PowerUp',1.0)])
    go(g,win,[vis('TitleWin','Collapsed'),vis('TitleLose','Visible'),snd2(g,'/Game/LOCKDOWN/Audio/Alarms/SW_Siren.SW_Siren',0.8)],'else')
    layout(g,e)
    save(w)
    # EventGraph
    g=graph(w);clean(g)
    cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
    props='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
    r1=getter(g,gs);bind=paste(g,'AddDelegate',props);put(bind,'self',state(g))
    cb=g.add_custom_event_node('StateChanged');wire(cb,'OutputDelegate',bind,'Delegate')
    hide=call(g,P_+'Widget:SetVisibility');put(hide,'self',selfn(g));val(hide,'InVisibility','Collapsed')
    sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
    bb=paste(g,'AddDelegate',sig);put(bb,'self',widgetmember(g,'ReplayButton'))
    ev=paste(g,'CustomEvent','CustomFunctionName="OnReplay"');wire(ev,'OutputDelegate',bb,'Delegate')
    rf=call(g,yfunc(w,'Refresh'));put(rf,'self',selfn(g))
    go(g,cons,[hide,r1,gset(g,'State',src(r1,'ReturnValue')),bind,bb,rf])
    rf2=call(g,yfunc(w,'Refresh'));put(rf2,'self',selfn(g));seq(cb,rf2)
    gmr=getter(g,gm);rp=call(g,yfunc(gm,'Replay'));put(rp,'self',src(gmr,'ReturnValue'))
    go(g,ev,[snd2(g,'/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'),gmr,rp])
    try:
        ep=B.add_event_override(w,'Destruct',(0,0))
        rm=paste(g,'RemoveDelegate',props);put(rm,'self',state(g));wire(cb,'OutputDelegate',rm,'Delegate');seq(ep,rm)
    except Exception as ex:print('LK destruct skip',ex)
    layout(g,cons);save(w);print('LK end graph')
if __name__=='__main__':
    which=os.environ.get('WHICH','all')
    if which in('all','pc'):pc_funcs()
    if which in('all','intro'):intro()
    if which in('all','end'):end()
    u.SystemLibrary.quit_editor()
