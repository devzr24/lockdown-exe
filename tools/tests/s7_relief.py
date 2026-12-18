import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
from rules import *
from ui import *
from console_rules import concat,integer
import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');gm=bp('GM')
rt=u.find_object(w,'WidgetTree.RadioTitle')
u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(rt,'bIsVariable',True))
assert B.compile_blueprint(w)
g=graph(w,'RefreshState')
tails=[]
for n in g.list_all_nodes():
    try:
        tp=n.find_then_pin()
        if tp and tp.is_valid() and not tp.list_connected_pins():tails.append(n)
    except Exception:pass
print('LK tails',[(t.get_node_title(),) for t in tails])
assert len(tails)==1,'tails'
last=tails[0]
def amt(k):
    n=getv(g,k,gm);put(n,'self',gval(g,'Rules'));return src(n,k)
elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=amt('NightStart'))
left=calc(g,'Subtract_DoubleDouble',A=amt('ExitOpenSeconds'),B=elapsed)
arrived=calc(g,'LessEqual_DoubleDouble',A=left,B=0.0)
secs=integer(g,calc(g,'Round',A=left))
waiting=concat(g,'RADIO · Relève dans ',secs,' s')
inner=calc(g,'SelectString',A='RADIO · RELÈVE ARRIVÉE : guidez les groupes',B=waiting,bPickA=arrived)
title=calc(g,'SelectString',A=inner,B='RADIO',bPickA=sv(g,'ShiftStarted'))
nt=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(nt,'InString',title)
st=ui(g,'TextBlock','SetText',widgetmember(g,'RadioTitle'),InText=src(nt,'ReturnValue'))
go(g,last,[st]);layout(g,entry(g))
save(w);print('LK relief saved')
u.SystemLibrary.quit_editor()
