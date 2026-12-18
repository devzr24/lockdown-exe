import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
Bt=B.get_basic_type_by_name
def addv(b,n,t,d=''):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,t,d)
addv(gm,'RequestWanted',Bt('bool'),'false');save(gm)
FREE=[]
def rn(g):return FREE.pop() if FREE else g.add_return_node()
def mk(name,ins,outs):
    if B.find_graph(gm,name):B.remove_function_graph(gm,name)
    if True:
        f=func(gm,name)
        for n,t,d in ins:f.add_graph_input_parameter(n,Bt(t),d)
        for n,t,d in outs:FREE.append(f.add_graph_output_parameter(n,Bt(t)))
    g=graph(gm,name);return g,entry(g)
def ret(g,prev,flag,p='then'):
    r=rn(g);put(r,'Success',flag);seq(prev,r,p);return r
# SetPlayerZone
g,e=mk('SetPlayerZone',[('ZoneId','int','1'),('AtConsole','bool','true')],[])
n=call(g,yfunc(gs,'SetPlayerPosition'));put(n,'self',state(g));put(n,'ZoneId',src(e,'ZoneId'));put(n,'AtConsole',src(e,'AtConsole'));seq(e,n);layout(g,e)
# CanUseConsole
g,e=mk('CanUseConsole',[],[('Allowed','bool','false')])
r=rn(g);put(r,'Allowed',sv(g,'PlayerAtConsole'));seq(e,r);layout(g,e)
# RequestDoorToggle
g,e=mk('RequestDoorToggle',[('DoorId','string',''),('Source','byte','0')],[('Success','bool','false')])
ident=strcall(g,'ToLower',SourceString=strcall(g,'Trim',SourceString=strcall(g,'TrimTrailing',SourceString=src(e,'DoorId'))))
srcv=src(e,'Source')
rowc=new(g,'Utilities|GetDataTableRow');val(rowc,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(rowc,'RowName','Night1')
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(rowc,'ReturnValue',br,'S_Balance')
fname=next(str(p.get_pin_name()) for p in br.list_output_pins() if str(p.get_pin_name()).startswith('RemoteDoorCostFactor_'))
factor=src(br,fname)
remote=not_(g,calc(g,'EqualEqual_ByteByte',A=srcv,B='0'))
prev=rowc;pin='then';first=rowc;seq(e,rowc)
for x in edges:
    a,b=x[0],x[1]
    cond=anyof(g,[strcall(g,'EqualEqual_StrStr',A=ident,B=f'b{a} b{b}'),strcall(g,'EqualEqual_StrStr',A=ident,B=f'b{b} b{a}')])
    m=branch(g,cond);seq(prev,m,pin);prev=m;pin='else'
    zone=sv(g,'PlayerZoneId')
    reach=anyof(g,[calc(g,'EqualEqual_ByteByte',A=srcv,B='1') if False else not_(g,calc(g,'EqualEqual_ByteByte',A=srcv,B='0')),calc(g,'EqualEqual_IntInt',A=zone,B=a),calc(g,'EqualEqual_IntInt',A=zone,B=b)])
    b1=seq(m,branch(g,reach))
    cost=gval(g,'DoorEnergyCost')
    one=calc(g,'Conv_IntToDouble',InInt='1');flag=calc(g,'Conv_IntToDouble',InInt=calc(g,'SelectInt',A='1',B='0',bPickA=remote));mult=calc(g,'Subtract_DoubleDouble',A=one,B=calc(g,'Multiply_DoubleDouble',A=calc(g,'Subtract_DoubleDouble',A=one,B=factor),B=flag))
    wantedNow=not_(g,sv(g,doorvar(x)))
    enough=anyof(g,[not_(g,wantedNow),calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=calc(g,'Multiply_DoubleDouble',A=cost,B=mult))])
    b2=seq(b1,branch(g,enough))
    setw=seq(b2,gset(g,'RequestWanted',wantedNow))
    lock=seq(setw,selfcall(g,'SetDoorLocked' if x=='23' else 'SetExitDoorLocked' if x=='34' else 'Lock'+x));put(lock,'Wanted',gval(g,'RequestWanted'))
    ok=seq(lock,branch(g,calc(g,'EqualEqual_BoolBool',A=sv(g,doorvar(x)),B=gval(g,'RequestWanted'))))
    pay=seq(ok,branch(g,both(g,gval(g,'RequestWanted'),remote)))
    extra=calc(g,'Multiply_DoubleDouble',A=cost,B=calc(g,'Subtract_DoubleDouble',A=factor,B=one))
    chg=go(g,pay,[ss(g,'Energy',calc(g,'FMax',A='0',B=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=extra))),selfcall(g,'CheckPower'),notify(g)])
    ret(g,chg,'true');ret(g,pay,'true','else');ret(g,ok,'false','else')
    msg=go(g,b2,[ss(g,'RadioMessage','Énergie insuffisante pour le verrouillage.'),notify(g)],'else');ret(g,msg,'false')
    msg=go(g,b1,[ss(g,'RadioMessage','Le levier est hors de portée.'),notify(g)],'else');ret(g,msg,'false')
ret(g,prev,'false','else')
layout(g,e);save(gm);print('LK GM done')
u.SystemLibrary.quit_editor()
