import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import *
from rules import *
import csv
from pathlib import Path
Bt=B.get_basic_type_by_name
# --- enums
def enum(name,items):
    path='/Game/Data/'+name
    if A.does_asset_exist(path):return
    en=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Data',u.UserDefinedEnum,u.EnumFactory());ep=native(en)
    for i,nm in enumerate(items):
        fn('UnrealEd',exp('UnrealEd','?AddNewEnumeratorForUserDefinedEnum@'),None,P)(ep)
        t=c.create_string_buffer(64);fn('Core','?FromString@FText@@SA?AV1@PEB_W@Z',P,P,c.c_wchar_p)(t,nm)
        assert fn('UnrealEd',exp('UnrealEd','?SetEnumeratorDisplayName@FEnumEditorUtils@'),c.c_bool,P,c.c_int,P)(ep,i,t)
    assert A.save_loaded_asset(en,False)
enum('E_ControlMode',['FlatScreen','VR']);enum('E_DoorSource',['Lever','Console','Terminal','Button'])
# --- S_Balance + DT_Balance
NEWS=[('RemoteDoorCostFactor','real','1.5'),('LeverReachSeconds','real','0.6'),('ConsoleRange','real','1.5'),('CarryRadioIdle','bool','true')]
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
rows=list(csv.reader(csvpath.open(encoding='utf-8-sig')))
for k,t,v in NEWS:
    if k not in rows[0]:rows[0].append(k);rows[1].append(v)
with csvpath.open('w',newline='',encoding='utf-8') as f:csv.writer(f,lineterminator='\n').writerows(rows)
s=u.load_asset('/Game/Data/S_Balance');ptr=native(s)
for k,t,v in NEWS:
    if k in members(s):continue
    old=set(members(s));assert add(ptr,make_type(t));nw,=set(members(s))-old
    assert rename(ptr,c.byref(txt(nw)),c.byref(txt(k)))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance');assert dt.fill_from_csv_file(str(csvpath),s);assert A.save_loaded_asset(dt,False)
print('LK DT',dt.export_to_csv_string().replace('\n',' | ')[-200:])
# --- GS
def addv(b,n,t,d):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,t,d)
addv(gs,'PlayerZoneId',Bt('int'),'1');addv(gs,'PlayerAtConsole',Bt('bool'),'true');addv(gs,'ControlMode',Bt('byte'),'0')
if 'OnPlayerZoneChanged' not in map(str,B.list_event_dispatchers(gs)):assert B.add_event_dispatcher(gs,'OnPlayerZoneChanged')
save(gs)
try:
    d=B.find_graph(gs,'OnPlayerZoneChanged');print('LK sig graph',d)
    d.add_graph_input_parameter('ZoneId',Bt('int'),'1');d.add_graph_input_parameter('AtConsole',Bt('bool'),'true');print('LK dispatcher params ok')
except Exception as e:print('LK dispatcher params FAIL',e)
save(gs)
if not B.find_graph(gs,'SetPlayerPosition'):
    f=func(gs,'SetPlayerPosition');f.add_graph_input_parameter('ZoneId',Bt('int'),'1');f.add_graph_input_parameter('AtConsole',Bt('bool'),'true')
g=graph(gs,'SetPlayerPosition');clean(g);e=entry(g)
print('LK entry pins',pins(e))
a=setv(g,'PlayerZoneId');put(a,'PlayerZoneId',src(e,'ZoneId'));b=setv(g,'PlayerAtConsole');put(b,'PlayerAtConsole',src(e,'AtConsole'))
node=paste(g,'CallDelegate','DelegateReference=(MemberName="OnPlayerZoneChanged",bSelfContext=True)');print('LK delegate pins',pins(node))
seq(e,a);seq(a,b);seq(b,node)
for p in ('ZoneId','AtConsole'):
    try:wire(e,p,node,p)
    except Exception as ex:print('LK wire fail',p,ex)
layout(g,e);save(gs);print('LK GS done')
u.SystemLibrary.quit_editor()
