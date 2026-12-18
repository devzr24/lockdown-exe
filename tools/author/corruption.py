import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
import unreal as u,csv
from morale import *
from paste import paste
A=u.EditorAssetLibrary
NEWS=[('CorruptionStep1','0.15'),('CorruptionStep2','0.4'),('CorruptionStep3','0.7')]
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
rows=list(csv.reader(csvpath.open(encoding='utf-8-sig')))
for k,v in NEWS:
    if k not in rows[0]:rows[0].append(k);rows[1].append(v)
with csvpath.open('w',newline='',encoding='utf-8') as f:csv.writer(f,lineterminator='\n').writerows(rows)
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s)
for k,v in NEWS:
    if k in st.members(s):continue
    old=set(st.members(s))
    assert st.add(ptr,st.make_type('real'))
    nw,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(nw)),st.c.byref(st.txt(k)))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance');assert dt.fill_from_csv_file(str(csvpath),s);assert A.save_loaded_asset(dt,False)
print('LK DT',dt.export_to_csv_string().replace('\n',' | ')[-260:])
# GS : variables, dispatcher, fonction de notification
add(gs,'Corruption',B.get_basic_type_by_name('real'));add(gs,'CorruptionLevel',B.get_basic_type_by_name('int'))
if 'OnCorruptionChanged' not in map(str,B.list_event_dispatchers(gs)):assert B.add_event_dispatcher(gs,'OnCorruptionChanged')
save(gs)
f=graph(gs,'NotifyCorruptionChanged') if B.find_graph(gs,'NotifyCorruptionChanged') else func(gs,'NotifyCorruptionChanged')
if not any('CallDelegate' in n.get_class().get_name() for n in f.list_all_nodes()):
    node=paste(f,'CallDelegate','DelegateReference=(MemberName="OnCorruptionChanged",bSelfContext=True)')
    link(f.find_graph_entry_pin(),inp(node,'execute'));loc(node,340,0)
save(gs)
# GM : seuils, InitMorale (tous les champs), UpdateCorruption
for k,v in NEWS:add(gm,k,B.get_basic_type_by_name('real'))
save(gm)
g,e=fresh('InitMorale')
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
keys=['G1StartMorale','G2StartMorale','ThreatMoraleLoss','BlockedMoraleLoss','RetryMoraleGain','ExitOpenSeconds']+[k for k,_ in NEWS]
assert all(k in fields for k in keys),list(fields)
go(g,e,[r]+[gset(g,k,fields[k]) for k in keys]);layout(g,e)
g,e=fresh('UpdateCorruption') if B.find_graph(gm,'UpdateCorruption') else (func(gm,'UpdateCorruption'),None)
if e is None:g=graph(gm,'UpdateCorruption');clean(g);e=entry(g)
tot=sv(g,'B1Infection')
for z in '23456':tot=calc(g,'Add_IntInt',A=tot,B=sv(g,'B'+z+'Infection'))
val_=calc(g,'Divide_DoubleDouble',A=calc(g,'Conv_IntToDouble',InInt=tot),B='18')
lv=None
for k,_ in NEWS:
    one=calc(g,'SelectInt',A='1',B='0',bPickA=calc(g,'GreaterEqual_DoubleDouble',A=val_,B=gval(g,k)))
    lv=one if lv is None else calc(g,'Add_IntInt',A=lv,B=one)
diff=calc(g,'Abs',A=calc(g,'Subtract_DoubleDouble',A=val_,B=sv(g,'Corruption')))
cond=calc(g,'BooleanOR',A=calc(g,'NotEqual_IntInt',A=lv,B=sv(g,'CorruptionLevel')),B=calc(g,'GreaterEqual_DoubleDouble',A=diff,B='0.05'))
b=seq(e,branch(g,cond))
n=call(g,yfunc(gs,'NotifyCorruptionChanged'));put(n,'self',state(g))
go(g,b,[ss(g,'Corruption',val_),ss(g,'CorruptionLevel',lv),n]);layout(g,e)
save(gm)
# appels : a chaque pas de nuit et au depart
def norm(n):return n.get_node_title().replace(' ','').lower()
for fn,target in [('AdvanceNight','resolvegroup'),('StartRescue','initmorale')]:
    g=graph(gm,fn);t=next(x for x in g.list_all_nodes() if norm(x)==target)
    if any(norm(x)=='updatecorruption' for x in g.list_all_nodes()):continue
    before(g,t,[selfcall(g,'UpdateCorruption')])
save(gm);print('LK CORRUPTION READY')
