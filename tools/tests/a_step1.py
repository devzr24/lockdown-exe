import os,sys,csv
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
from wing_rules import *
from paste import paste
Bt=B.get_basic_type_by_name
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
rows=list(csv.reader(csvpath.open(encoding='utf-8-sig')))
assert 'DawnChoiceSeconds' in rows[0],rows[0]
print('LK csv',dict(zip(rows[0],rows[1]))['NightLengthSeconds'],dict(zip(rows[0],rows[1]))['DawnChoiceSeconds'])
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s)
if 'DawnChoiceSeconds' not in st.members(s):
    old=set(st.members(s))
    assert st.add(ptr,st.make_type('real'))
    nw,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(nw)),st.c.byref(st.txt('DawnChoiceSeconds')))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance')
assert dt.fill_from_csv_file(str(csvpath),s);assert A.save_loaded_asset(dt,False)
print('LK DT',dt.export_to_csv_string().replace('\n',' | ')[-330:])
if 'DawnChoiceSeconds' not in map(str,B.list_member_variable_names(gm,False)):
    assert graph(gm).add_member_variable('DawnChoiceSeconds',Bt('real'),'30')
save(gm)
g=graph(gm,'InitMorale')
if any(n.get_node_title()=='Set DawnChoiceSeconds' for n in g.list_all_nodes()):
    print('LK initmorale already')
else:
    last=next(n for n in g.list_all_nodes() if n.get_node_title()=='Set LowEnergyRatio')
    r=next(n for n in g.list_all_nodes() if 'Get Data Table Row' in n.get_node_title())
    br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
    pin=next(str(p.get_pin_name()) for p in br.list_output_pins() if str(p.get_pin_name()).startswith('DawnChoiceSeconds'))
    new=gset(g,'DawnChoiceSeconds',src(br,pin));seq(last,new)
    loc(br,5200,-300);loc(new,5200,0)
save(gm)
print('LK init nodes',[n.get_node_title() for n in graph(gm,'InitMorale').list_all_nodes() if 'Set ' in n.get_node_title()])
print('LK A1 done')
u.SystemLibrary.quit_editor()
