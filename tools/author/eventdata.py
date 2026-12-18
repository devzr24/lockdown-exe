import os,sys,csv
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from pathlib import Path
import structure as st
from groupdata import schema
import unreal as u
A=u.EditorAssetLibrary
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data'
def table(name,s):
    path='/Game/Data/'+name
    if A.does_asset_exist(path):dt=u.load_asset(path)
    else:
        f=u.DataTableFactory();f.set_editor_property('struct',s)
        dt=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Data',u.DataTable,f)
    assert dt.fill_from_csv_file(str(root/(name+'.csv')),s)
    assert A.save_loaded_asset(dt,False)
    print('LK',name,len(dt.get_row_names()),dt.export_to_csv_string().splitlines()[1])
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s)
fields=['RadioMoraleGain','BackupEnergy','RelayCost']
for k in fields:
    old=set(st.members(s))
    if k in old:continue
    assert st.add(ptr,st.make_type('real'))
    new,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(new)),st.c.byref(st.txt(k)))
assert A.save_loaded_asset(s,False)
table('DT_Balance',s)
keys=next(csv.reader((root/'DT_Events.csv').open(encoding='utf-8')))[1:]
event=schema('S_Event',[(k,st.make_type('real' if k=='Minute' else 'string')) for k in keys])
table('DT_Events',event)
from morale import *
basic=B.get_basic_type_by_name
for key,t in [('CurrentCall',B.get_struct_type(event)),('CallPending',basic('bool')),('RelayCount',basic('int')),('CallResult',basic('text'))]:add(gs,key,t)
save(gs)
for key in fields:add(gm,key,basic('real'))
add(gm,'CallIndex',basic('int'))
for name in ['PollRadio','ApplyChoice','CompleteCall','RelaySignal','UseBackup','Reassure','BoostG1','BoostG2','StartRadio']:
    if not B.find_graph(gm,name):
        f=func(gm,name)
        if name=='ApplyChoice':f.add_graph_input_parameter('Choice',basic('int'),'0')
if not B.find_graph(w,'DisplayCall'):func(w,'DisplayCall')
save(gm);save(w)
print('LK schema ok')

