import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
import unreal as u
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s);old=set(st.members(s))
if 'RequiredSignals' not in old:
    assert st.add(ptr,st.make_type('int'))
    new,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(new)),st.c.byref(st.txt('RequiredSignals')))
    assert u.EditorAssetLibrary.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance')
assert dt.fill_from_csv_file(str(Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'),s)
assert u.EditorAssetLibrary.save_loaded_asset(dt,False)
from mail_ui import *
for n,t in [('ShiftStarted','bool'),('FinalDecision','bool'),('RequiredSignals','int'),('Epilogue','text')]:add(gs,n,B.get_basic_type_by_name(t))
save(gs)
for n in ['BeginShift','ChooseEnding','DawnDecision']:
    if not B.find_graph(gm,n):
        f=func(gm,n)
        if n=='ChooseEnding':f.add_graph_input_parameter('Sacrifice',B.get_basic_type_by_name('bool'),'false')
save(gm)
if not B.find_graph(w,'RefreshStory'):func(w,'RefreshStory')
save(w)
for name in ['EventGraph','StartRescue','Dawn','GroupLossCheck','Replay']:
    g=graph(gm,name)
    print('LK',name,[(n.get_node_title(),inp(n,'FunctionName').get_pin_value() if inp(n,'FunctionName').is_valid() else '') for n in g.list_all_nodes() if n.find_execute_pin().is_valid()])
for name in ['RightColumn','TerminalPanel','MapPanel','RadioPanel','InboxPanel','SurvivorsPanel','ZoneViewPanel']:
    print('LK',name,widget(name).get_parent().get_name())

