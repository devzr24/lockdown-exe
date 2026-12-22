# WBP_End (bilan) selon la maquette
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from paste import paste
keep=['RootCanvas','TitleWin','TitleLose','Stats1','Stats2','Stats3','Outcome','Epilogue','ReplayButton','StatsText','CreditsText']
T=Tree('WBP_End');T.strip(keep)
root=T.get('RootCanvas');T.backdrop(root,'T_UI_ScreenBackdrop')
M=T.layer(root,'MainLayer')
T.text(M,'Eyebrow','RAPPORT DE NUIT',64,48,500,22,15,AMBER,mono=True)
def keep_text(n,x,y,w,h,px,color,mono=False,wrap=False):
    t=T.get(n);T.style(t,px,color,mono=mono,wrap=wrap);return T.place(M,t,x,y,w,h)
for n in ('TitleWin','TitleLose'):keep_text(n,64,76,1150,70,48,INK,True)
for n in ('Stats1','Stats2','Stats3'):
    keep_text(n,0,0,100,20,12,INK).set_visibility(u.SlateVisibility.COLLAPSED)
for i,(label,accent) in enumerate((('À B4',MINT),('Dans l’aile','#63838a'),('Perdus',RED))):
    x=64+i*389.3
    T.box(M,'Card%d'%i,x,158,373.3,112,PANEL,LINE,1,alpha=0.92)
    T.box(M,'Card%dAccent'%i,x,158,373.3,3,accent,radius=0)
    T.text(M,'Card%dLabel'%i,label,x+18,170,300,24,16,INK)
    T.text(M,'Num%d'%i,'0',x+18,194,300,70,55,INK,mono=True,var=True)
T.box(M,'Details',64,286,1152,256,PANEL,LINE,1,alpha=0.92)
for n,c,y in (('G1',AMBER,300),('G2',BLUE,340)):
    T.text(M,n+'Name','G1 · II' if n=='G1' else 'G2 · III',86,y,100,26,18,c,mono=True)
    T.text(M,n+'Status','',196,y+2,700,24,16,INK,var=True)
    T.text(M,n+'Size','',1036,y+2,158,24,16,MUTED,var=True,right=True)
    T.box(M,n+'Sep',86,y+33,1108,1,LINE)
keep_text('StatsText',86,382,1108,24,16,MINT,True)
keep_text('Outcome',86,414,1108,44,17,INK,wrap=True)
keep_text('Epilogue',86,462,1108,72,15,MUTED,wrap=True)
T.button(M,'ReplayButton','Rejouer',64,558,425,52,True,center=True)
T.button(M,'MenuButton','Menu principal',503,558,349,52,center=True)
T.button(M,'CreditsButton','Crédits',866,558,350,52,center=True)
T.footer(M,'↑ ↓ ← →  Naviguer      Entrée  Valider')
credits_dialog(T,root)
w=T.w;assert B.compile_blueprint(w)
# Bind des nouveaux boutons en fin de Construct
g=graph(w)
cons=g.find_event_node('Construct')
end=cons
while end.find_then_pin().is_valid() and end.find_then_pin().list_connected_pins():
    end=end.find_then_pin().list_connected_pins()[0].get_owning_node()
binds=[]
def on(btn,ev,*steps):
    b,e=hook(g,btn,ev);binds.append(b);go(g,e,list(steps));return e
on('MenuButton','OnMenu',snd(g),openlevel(g,'L_MainMenu'))
on('CreditsButton','OnCredits',snd(g),vis(g,'CreditsLayer',True),enable(g,'MainLayer',False),focus(g,'CloseCreditsButton'))
on('CloseCreditsButton','OnCloseCredits',snd(g),vis(g,'CreditsLayer',False),enable(g,'MainLayer',True),focus(g,'CreditsButton'))
go(g,end,binds)
T.save()
# Refresh : nouveaux champs alimentes par les memes calculs
g=graph(w,'Refresh')
node={n.get_name():n for n in g.list_all_nodes()}
def old(n,p='ReturnValue'):return src(node['K2Node_'+n],p)
branch_=node['K2Node_IfThenElse_1']
crd=node['K2Node_CallFunction_36'];val(crd,'InText',CREDITS_PANEL)
gss=getter(g,gs);S_GS=src(gss,'ReturnValue')
def q(v):return of(g,gs,v,S_GS)
steps=[gss,focus(g,'ReplayButton'),
 settext(g,'Num0',i2s(g,old('PromotableOperator_12'))),
 settext(g,'Num1',i2s(g,old('PromotableOperator_13'))),
 settext(g,'Num2',i2s(g,old('PromotableOperator_4')))]
for var,n in (('Group','G1'),('SecondGroup','G2')):
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Group.S_Group"');put(b,'S_Group',q(var))
    p={str(x.get_pin_name()).split('_')[0]:src(b,str(x.get_pin_name())) for x in b.list_output_pins()}
    s=calc(g,'SelectString',A='Contact perdu',B='Toujours dans l’aile',bPickA=calc(g,'EqualEqual_ByteByte',A=p['Status'],B='2'))
    s=calc(g,'SelectString',A='Arrivée confirmée à B4',B=s,bPickA=calc(g,'EqualEqual_ByteByte',A=p['Status'],B='3'))
    steps+=[settext(g,n+'Status',s),settext(g,n+'Size',S(g,i2s(g,p['Size']),' personnes'))]
# Exploration : la ligne « signaux / temps ecoule » devient l'heure de fin et la reserve restante
gmr=getter(g,gm);explo=of(g,gm,'ExploMode',src(gmr,'ReturnValue'))
line=S(g,old('CallFunction_43'),' · Énergie restante : ',f2s(g,q('Energy')),' unités')
steps+=[gmr,settext(g,'StatsText',calc(g,'SelectString',A=line,B=old('CallFunction_42'),bPickA=explo))]
before(g,branch_,steps)
T.save()
escape(w,[('CreditsLayer','OnCloseCredits'),(None,'OnMenu')]);T.save()
print('LK s25f OK')
u.SystemLibrary.quit_editor()
