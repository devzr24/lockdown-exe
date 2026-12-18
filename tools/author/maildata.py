import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import schema
import structure as st
from radioui import *
from pathlib import Path
s=schema('S_Email',[(k,st.make_type('real' if k=='UnlockMinute' else 'string')) for k in ['Sender','Subject','Body','UnlockMinute']])
path='/Game/Data/DT_Emails'
if A.does_asset_exist(path):dt=u.load_asset(path)
else:
    f=u.DataTableFactory();f.set_editor_property('struct',s)
    dt=u.AssetToolsHelpers.get_asset_tools().create_asset('DT_Emails','/Game/Data',u.DataTable,f)
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Emails.csv'
assert dt.fill_from_csv_file(str(csvpath),s) and A.save_loaded_asset(dt,False)
print('LK rows',len(dt.get_row_names()))
basic=B.get_basic_type_by_name
for k,t in [('MailCount','int'),('MailOpened','int'),('MailBody','text'),('ConsoleReply','text')]+[('Subject'+i,'text') for i in '123456']:add(gs,k,basic(t))
save(gs)
for k in ['CommandLine','DoorCode']:add(gm,k,basic('string'))
for name,params in [('PollMail',[]),('ReadMail',[('Index','int')]),('Terminal',[('Line','string')]),('RunDoorCommand',[('Wanted','bool')]),('ReportState',[])]:
    if not B.find_graph(gm,name):
        g=func(gm,name)
        for k,t in params:g.add_graph_input_parameter(k,basic(t),'')
save(gm)
if not B.find_graph(w,'RefreshMail'):func(w,'RefreshMail')
save(w)
for name in ['TerminalPanel','LeftColumn','ConsoleTitle','TerminalTitle','MainColumn','RightColumn']:
    o=widget(name)
    if o:print('LK',name,str(o.get_parent()),[x.get_name() for x in o.get_all_children()] if isinstance(o,u.PanelWidget) else o.get_text())
g=graph(gm,'Terminal')
for name in ['Trim','TrimTrailing','ToLower','Replace','RightChop','StartsWith','Split']:
    n=call(g,'/Script/Engine.KismetStringLibrary:'+name);print('LK',name,[str(p.get_pin_name()) for p in n.list_all_pins()])

