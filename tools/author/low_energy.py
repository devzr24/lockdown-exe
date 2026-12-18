import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
import unreal as u,csv
from morale import *
from paste import paste
A=u.EditorAssetLibrary
NEWS=[('LowEnergyRatio','0.25')]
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
add(gm,'LowEnergyRatio',B.get_basic_type_by_name('real'));save(gm)
g,e=fresh('InitMorale')
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
keys=['G1StartMorale','G2StartMorale','ThreatMoraleLoss','BlockedMoraleLoss','RetryMoraleGain','ExitOpenSeconds','CorruptionStep1','CorruptionStep2','CorruptionStep3','LowEnergyRatio']
assert all(k in fields for k in keys),list(fields)
go(g,e,[r]+[gset(g,k,fields[k]) for k in keys]);layout(g,e)
save(gm);print('LK LOW READY')
