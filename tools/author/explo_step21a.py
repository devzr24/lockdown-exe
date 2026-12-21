import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
from radio import strcall
Bt=B.get_basic_type_by_name
S_='/Game/Data/S_Group.S_Group'
# (21a) GS.FocusManual/ManualInterrupted + SetFocusState(Text,Manual) remplace SetFocusPrompt ; GM.SetFocusPrompt(Text) ; GM.UpdateFocusPrompt(Target) : invite selon l'objet vise (Exploration seulement)
have=list(map(str,B.list_member_variable_names(gs,False)))
for n_,t_ in (('FocusPrompt','string'),('FocusManual','bool'),('ManualInterrupted','bool')):
    if n_ not in have:add(gs,n_,Bt(t_))
save(gs)
if not B.find_graph(gm,'SetFocusState'):
    f=func(gm,'SetFocusState');f.add_graph_input_parameter('Text',Bt('string'),'');f.add_graph_input_parameter('Manual',Bt('bool'),'false');save(gm)
if not B.find_graph(gm,'UpdateFocusPrompt'):
    f=func(gm,'UpdateFocusPrompt');f.add_graph_input_parameter('Target',B.get_object_reference_type(u.Actor.static_class()),'');save(gm)
cat=lambda g,a,b:strcall(g,'Concat_StrStr',A=a,B=b)
def istr(g,v):return strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=v))
# --- SetFocusState : n'ecrit et ne notifie que si le texte ou la visee manuelle change
g=graph(gm,'SetFocusState');clean(g);e=entry(g)
diff=calc(g,'BooleanOR',A=strcall(g,'NotEqual_StrStr',A=sv(g,'FocusPrompt'),B=src(e,'Text')),B=calc(g,'NotEqual_BoolBool',A=sv(g,'FocusManual'),B=src(e,'Manual')))
b=seq(e,branch(g,diff))
go(g,b,[ss(g,'FocusPrompt',src(e,'Text')),ss(g,'FocusManual',src(e,'Manual')),notify(g)]);layout(g,e)
# --- UpdateFocusPrompt
g=graph(gm,'UpdateFocusPrompt');clean(g);e=entry(g)
def setp(text,manual='false'):
    n=call(g,yfunc(gm,'SetFocusState'));put(n,'self',src(paste(g,'Self',''),'self'));put(n,'Text',text);put(n,'Manual',manual);return n
def parts2(var):
    b_=paste(g,'BreakStruct','StructType="'+S_+'"');put(b_,'S_Group',sv(g,var))
    return {str(p.get_pin_name()).split('_')[0]:src(b_,str(p.get_pin_name())) for p in b_.list_output_pins()}
def st0(var):return calc(g,'EqualEqual_ByteByte',A=parts2(var)['Status'],B='0')
def cast(bpname):
    bp=u.load_asset('/Game/Blueprints/'+bpname);cs=paste(g,'DynamicCast','TargetType="/Script/Engine.BlueprintGeneratedClass\'%s\'"'%bp.generated_class().get_path_name())
    put(cs,'Object',src(e,'Target'));asn=[str(p.get_pin_name()) for p in cs.list_output_pins() if str(p.get_pin_name()).startswith('As')][0]
    return cs,src(cs,asn),bp
def pv(cs_out,bp,var):
    n=getv(g,var,bp);put(n,'self',cs_out);return src(n,var)
# garde : hors Exploration ou partie finie -> invite vide
gate=seq(e,branch(g,both(g,gval(g,'ExploMode'),not_(g,sv(g,'Finished')))))
go(g,gate,[setp('')],'else')
c1,o1,bpk=cast('BP_Pickup');seq(gate,c1)
go(g,c1,[setp('E · Prendre la batterie')])
c2,o2,bpe=cast('BP_ExitPanel');seq(c1,c2,'CastFailed')
mode=pv(o2,bpe,'Mode')
paytxt=cat(g,cat(g,'E · Alimenter le sas (−',istr(g,gval(g,'RestoreExitCost'))),' d’énergie)')
mantxt=cat(g,cat(g,'Maintenir E · commande manuelle (',istr(g,gval(g,'ManualExitSeconds'))),' s)')
running=calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')
inner=calc(g,'SelectString',A='',B=mantxt,bPickA=running)
body=calc(g,'SelectString',A=paytxt,B=inner,bPickA=strcall(g,'EqualEqual_StrStr',A=mode,B='PAY'))
go(g,c2,[setp(calc(g,'SelectString',A='',B=body,bPickA=sv(g,'ExitPowered')),not_(g,strcall(g,'EqualEqual_StrStr',A=mode,B='PAY')))])
c3,o3,bpr=cast('BP_RescuePoint');seq(c2,c3,'CastFailed')
gid=pv(o3,bpr,'GroupId')
isg1=strcall(g,'EqualEqual_StrStr',A=gid,B='G1')
waiting=calc(g,'BooleanOR',A=both(g,isg1,st0('Group')),B=both(g,not_(g,isg1),st0('SecondGroup')))
ready=calc(g,'SelectString',A=cat(g,cat(g,'E · Envoyer ',gid),' vers le sas'),B='Sas hors tension : alimentez-le d’abord',bPickA=sv(g,'ExitPowered'))
go(g,c3,[setp(calc(g,'SelectString',A=ready,B='',bPickA=waiting))])
c4,o4,bpl=cast('BP_DoorLever');seq(c3,c4,'CastFailed')
go(g,c4,[setp('E · Levier de porte')]);go(g,c4,[setp('')],'CastFailed')
layout(g,e)
for fn_,val_ in (('CancelManualExit','true'),('BeginManualExit','false'),('PowerExit','false')):
    g=graph(gm,fn_)
    if any(n.get_node_title()=='Set ManualInterrupted' for n in g.list_all_nodes()):continue
    e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
    before(g,first,[ss(g,'ManualInterrupted',val_)])
assert B.compile_blueprint(gm);save(gm);print('LK step21a OK')
u.SystemLibrary.quit_editor()
