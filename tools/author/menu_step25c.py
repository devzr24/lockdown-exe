# WBP_MainMenu selon la maquette
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
T=Tree('WBP_MainMenu');T.strip(['Root','PlayButton','OptionsButton','QuitButton'])
root=T.get('Root');T.backdrop(root,'T_UI_MenuBackdrop')
M=T.layer(root,'MainLayer')
T.text(M,'Eyebrow','AILE B / POSTE DE NUIT',64,101,500,22,15,AMBER,mono=True)
T.text(M,'Title','LOCKDOWN.EXE',64,126,620,80,65,INK,mono=True)
T.text(M,'Sub','Deux groupes attendent. Guidez-les vers B4.',64,210,480,24,16,MUTED)
T.button(M,'PlayButton','Prendre mon poste  ›',64,262,368,52,True)
T.button(M,'CommandsButton','Commandes',64,326,368,52)
T.button(M,'OptionsButton','Effets réduits',64,390,368,52,state='OptionsState')
T.button(M,'CreditsButton','Crédits',64,454,368,52)
T.button(M,'QuitButton','Quitter',64,518,368,52)
T.box(M,'PostBox',996,528,220,85,BG,anchor=(1,1),alpha=0.91,radius=0)
T.box(M,'PostAccent',996,528,3,85,AMBER,anchor=(1,1),radius=0)
T.text(M,'PostTitle','Poste B1',1014,540,200,34,26,INK,mono=True,anchor=(1,1))
T.text(M,'PostGroups','G1 · 2 personnes  /  G2 · 3',1014,580,200,22,13,MUTED,anchor=(1,1))
T.footer(M,'↑ ↓  Naviguer      Entrée  Valider')
commands_dialog(T,root);credits_dialog(T,root)
confirm_dialog(T,root,'Quit','Quitter','Fermer le jeu ?','Quitter')
w=T.w;assert B.compile_blueprint(w)
g=graph(w);clean(g)
cons=g.find_event_node('Construct') or B.add_event_override(w,'Construct',(0,0))
binds=[];chains=[]
def on(btn,ev,*steps):
    b,e=hook(g,btn,ev);binds.append(b);go(g,e,list(steps));chains.append(e);return e
gsn,sbind,refresh=on_state(g,'RefreshOptions')
cur=getter(g,gs)
pick=of(g,gs,'ReduceEffects',src(cur,'ReturnValue'))
go(g,refresh,[cur,settext(g,'OptionsState',calc(g,'SelectString',A='Oui',B='Non',bPickA=pick))])
on('PlayButton','OnPlay',snd(g),enable(g,'PlayButton',False),openlevel(g,'L_Night1_3D'))
gmr=getter(g,gm);tg=call(g,yfunc(gm,'ToggleReduceEffects'));put(tg,'self',src(gmr,'ReturnValue'))
on('OptionsButton','OnOptions',gmr,tg)
for btn,ev,layer,first,closebtn,closeev in (('CommandsButton','OnCommands','CommandsLayer','CloseCommandsButton','CloseCommandsButton','OnCloseCommands'),
        ('CreditsButton','OnCredits','CreditsLayer','CloseCreditsButton','CloseCreditsButton','OnCloseCredits'),
        ('QuitButton','OnQuit','QuitLayer','QuitStayButton','QuitStayButton','OnQuitStay')):
    on(btn,ev,snd(g),vis(g,layer,True),enable(g,'MainLayer',False),focus(g,first))
    on(closebtn,closeev,snd(g),vis(g,layer,False),enable(g,'MainLayer',True),focus(g,btn))
gmq=getter(g,gm);q=call(g,yfunc(gm,'RequestQuit'));put(q,'self',src(gmq,'ReturnValue'))
on('QuitYesButton','OnQuitConfirm',snd(g),gmq,q)
assert B.compile_blueprint(w)
go(g,cons,binds+[gsn,sbind,call(g,yfunc(w,'RefreshOptions'))])
unbind_on_destruct(w,g,refresh)
layout(g,cons);T.save()
escape(w,[('CommandsLayer','OnCloseCommands'),('CreditsLayer','OnCloseCredits'),('QuitLayer','OnQuitStay')]);T.save()
print('LK s25c OK')
u.SystemLibrary.quit_editor()
