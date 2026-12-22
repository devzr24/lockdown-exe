# WBP_Pause selon la maquette, avec confirmations
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from paste import paste
T=Tree('WBP_Pause');T.strip(['Root','ResumeButton','RestartButton','QuitButton'])
root=T.get('Root');T.backdrop(root,'T_UI_ScreenBackdrop',0.97)
M=T.layer(root,'MainLayer')
T.text(M,'Eyebrow','NUIT EN COURS',64,48,500,22,15,AMBER,mono=True)
T.text(M,'Title','En pause',64,76,600,70,54,INK,mono=True)
T.text(M,'TagText','',716,102,500,26,16,MINT,mono=True,right=True,var=True,anchor=(1,0))
T.button(M,'ResumeButton','Reprendre  ›',64,166,368,52,True)
T.button(M,'CommandsButton','Commandes',64,230,368,52)
T.button(M,'OptionsButton','Effets réduits',64,294,368,52,state='OptionsState')
T.button(M,'RestartButton','Recommencer',64,358,368,52)
T.button(M,'QuitButton','Menu principal',64,422,368,52)
T.box(M,'Mission',472,166,744,308,PANEL,LINE,1,alpha=0.92)
T.text(M,'MissionEyebrow','OBJECTIF EN COURS',496,188,600,22,15,AMBER,mono=True)
T.text(M,'ObjectiveBody','',496,222,696,96,21,INK,var=True,wrap=True)
for i,(n,c,y) in enumerate((('G1',AMBER,330),('G2',BLUE,396))):
    T.box(M,n+'Sep',496,y,696,1,LINE)
    T.text(M,n+'Name','G1 · II' if i==0 else 'G2 · III',496,y+20,100,26,18,c,mono=True)
    T.text(M,n+'Status','',608,y+22,420,24,16,INK,var=True)
    T.text(M,n+'Size','',1032,y+22,160,24,16,MUTED,var=True,right=True)
T.footer(M,'Départ guidé')
commands_dialog(T,root)
confirm_dialog(T,root,'Restart','Recommencer','La partie en cours sera perdue. Revenir au choix du départ ?','Recommencer')
confirm_dialog(T,root,'Menu','Menu principal','Abandonner la partie en cours et revenir au menu ?','Abandonner')
w=T.w;assert B.compile_blueprint(w)
g=graph(w);clean(g)
cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
binds=[]
def on(btn,ev,*steps):
    b,e=hook(g,btn,ev);binds.append(b);go(g,e,list(steps));return e
gss=getter(g,gs);S_GS=src(gss,'ReturnValue')
def q(v):return of(g,gs,v,S_GS)
# rafraichissement
refresh=event(g,'RefreshPause')
S_='/Game/Data/S_Group.S_Group'
def group(var):
    b=paste(g,'BreakStruct','StructType="'+S_+'"');put(b,'S_Group',q(var))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
steps=[gss]
steps.append(settext(g,'OptionsState',calc(g,'SelectString',A='Oui',B='Non',bPickA=q('ReduceEffects'))))
steps.append(settext(g,'TagText',S(g,mmss(g,q('Remaining')),' avant l’aube · ',f2s(g,q('Energy')),' unités')))
steps.append(ui(g,'TextBlock','SetText',widgetmember(g,'ObjectiveBody'),InText=q('ObjectiveText')))
for var,n in (('Group','G1'),('SecondGroup','G2')):
    p=group(var)
    def st(i):return calc(g,'EqualEqual_ByteByte',A=p['Status'],B=str(i))
    s=calc(g,'SelectString',A='Attend un ordre',B='Attend · sas hors tension',bPickA=q('ExitPowered'))
    s=calc(g,'SelectString',A='En route vers B4',B=s,bPickA=st(1))
    s=calc(g,'SelectString',A='Contact perdu',B=s,bPickA=st(2))
    s=calc(g,'SelectString',A='Arrivée confirmée à B4',B=s,bPickA=st(3))
    steps.append(settext(g,n+'Status',s))
    steps.append(settext(g,n+'Size',S(g,i2s(g,p['Size']),' personnes')))
steps.append(settext(g,'FooterLeft',calc(g,'SelectString',A='Départ guidé',B='Départ libre',bPickA=q('GuidedRun'))))
go(g,refresh,steps)
pcr=getter(g,pc);eg=call(g,yfunc(pc,'EnterGameMode'));put(eg,'self',src(pcr,'ReturnValue'))
rm=call(g,UMG+'Widget:RemoveFromParent');put(rm,'self',selfpin(g))
on('ResumeButton','OnResume',snd(g),unpause(g),pcr,eg,rm)
gmr=getter(g,gm);tg=call(g,yfunc(gm,'ToggleReduceEffects'));put(tg,'self',src(gmr,'ReturnValue'))
optsteps=[gmr,tg]
e=on('OptionsButton','OnOptions',*optsteps)
for btn,ev,layer,first,closebtn,closeev in (('CommandsButton','OnCommands','CommandsLayer','CloseCommandsButton','CloseCommandsButton','OnCloseCommands'),
        ('RestartButton','OnRestart','RestartLayer','RestartStayButton','RestartStayButton','OnRestartStay'),
        ('QuitButton','OnQuit','MenuLayer','MenuStayButton','MenuStayButton','OnMenuStay')):
    on(btn,ev,snd(g),vis(g,layer,True),enable(g,'MainLayer',False),focus(g,first))
    on(closebtn,closeev,snd(g),vis(g,layer,False),enable(g,'MainLayer',True),focus(g,btn))
on('RestartYesButton','OnRestartConfirm',snd(g),unpause(g),openlevel(g,'L_Night1_3D'))
on('MenuYesButton','OnMenuConfirm',snd(g),unpause(g),openlevel(g,'L_MainMenu'))
assert B.compile_blueprint(w)
# apres la bascule, relire l'etat affiche
seq(tg,call(g,yfunc(w,'RefreshPause')))
go(g,cons,binds+[call(g,yfunc(w,'RefreshPause'))])
layout(g,cons);T.save()
escape(w,[('CommandsLayer','OnCloseCommands'),('RestartLayer','OnRestartStay'),('MenuLayer','OnMenuStay'),(None,'OnResume')]);T.save()
print('LK s25d OK')
u.SystemLibrary.quit_editor()
