import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
from rescue_rules import group
S_='/Game/Data/S_Group.S_Group'
def parts2(g,var):
    b=paste(g,'BreakStruct','StructType="'+S_+'"');put(b,'S_Group',sv(g,var))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def status2(g,var,i):return calc(g,'EqualEqual_ByteByte',A=parts2(g,var)['Status'],B=str(i))
g,e=fresh('UpdateArrived')
n1=calc(g,'SelectInt',A=parts2(g,'Group')['Size'],B='0',bPickA=status2(g,'Group',3))
n2=calc(g,'SelectInt',A=parts2(g,'SecondGroup')['Size'],B='0',bPickA=status2(g,'SecondGroup',3))
s=go(g,e,[ss(g,'ArrivedCount',calc(g,'Add_IntInt',A=n1,B=n2)),notify(g)])
all_=branch(g,both(g,both(g,gval(g,'ExploMode'),both(g,status2(g,'Group',3),status2(g,'SecondGroup',3))),not_(g,sv(g,'Finished'))));seq(s,all_)
go(g,all_,[selfcall(g,'Dawn')]);layout(g,e)
save(gm);assert B.compile_blueprint(gm);save(gm);print('LK step4c OK')
u.SystemLibrary.quit_editor()
