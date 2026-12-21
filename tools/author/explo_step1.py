import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from rules import *
import csv
from pathlib import Path
Bt=B.get_basic_type_by_name
# --- 1. S_Balance : quatre reglages, puis DT_Balance relue depuis data/DT_Balance.csv
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
head=next(csv.reader(csvpath.open(encoding='utf-8-sig')))
NEWS=[('ExploMode','bool'),('MaxEnergy','real'),('RestoreExitCost','real'),('ManualExitSeconds','real')]
for k,_ in NEWS:assert k in head,('colonne absente du CSV',k)
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s)
for k,t in NEWS:
    if k in st.members(s):continue
    old=set(st.members(s));assert st.add(ptr,st.make_type(t))
    nw,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(nw)),st.c.byref(st.txt(k)))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance')
assert dt.fill_from_csv_file(str(csvpath),s);assert A.save_loaded_asset(dt,False)
print('LK rows',[str(x) for x in dt.get_row_names()])
print('LK DT',dt.export_to_csv_string().replace('\n',' | ')[-330:])
# --- 2. Variables (defauts = jeu actuel inchange)
def addv(b,n,t,d):
    if n not in map(str,B.list_member_variable_names(b,False)):assert graph(b).add_member_variable(n,Bt(t),d)
for n,t,d in [('ExitPowered','bool','false'),('ManualExitRemaining','real','0'),('ArrivedCount','int','0'),
              ('PreparedG1','bool','false'),('PreparedG2','bool','false'),('LootTaken','string','')]:addv(gs,n,t,d)
save(gs)
for n,t,d in [('ExploMode','bool','false'),('MaxEnergy','real','100'),('RestoreExitCost','real','30'),('ManualExitSeconds','real','20')]:addv(gm,n,t,d)
save(gm)
print('LK GS vars',[str(x) for x in B.list_member_variable_names(gs,False)])
print('LK GM vars',[str(x) for x in B.list_member_variable_names(gm,False)][-8:])
print('LK STEP1 OK')
u.SystemLibrary.quit_editor()
