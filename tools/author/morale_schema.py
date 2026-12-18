import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
import unreal as u,csv
A=u.EditorAssetLibrary
s=u.load_asset('/Game/Data/S_Balance')
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
fields=next(csv.reader(csvpath.open()))[9:]
ptr=st.native(s)
for k in fields:
    old=set(st.members(s))
    if k in old:continue
    assert st.add(ptr,st.make_type('real'))
    new,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(new)),st.c.byref(st.txt(k)))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance');assert dt.fill_from_csv_file(str(csvpath),s)
assert A.save_loaded_asset(dt,False)
print('LK',dt.export_to_csv_string().replace('\n',' '))
from wing_rules import *
add(gs,'SecondGroup',B.get_struct_type(u.load_asset('/Game/Data/S_Group')))
for n in ['G1Waiting','G2Waiting']:add(gs,n,B.get_basic_type_by_name('bool'))
save(gs)
for n in fields:add(gm,n,B.get_basic_type_by_name('real'))
for n in ['OrderG1','OrderG2','ResolveG1','ResolveG2','GroupLossCheck','InitMorale']:
    if not B.find_graph(gm,n):func(gm,n)
save(gm)
print('LK ready')
