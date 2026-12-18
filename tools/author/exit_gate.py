import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import structure as st
from pathlib import Path
import unreal as u,csv
from morale import *
A=u.EditorAssetLibrary
NEW='ExitOpenSeconds'
csvpath=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).parent/'data/DT_Balance.csv'
rows=list(csv.reader(csvpath.open(encoding='utf-8-sig')))
if NEW not in rows[0]:
    rows[0].append(NEW);rows[1].append(os.environ.get('EXIT','75'))
rows[1][rows[0].index(NEW)]=os.environ.get('EXIT',rows[1][rows[0].index(NEW)])
rows[1][rows[0].index('SpreadProbability')]=os.environ.get('SPREAD','0.1')
with csvpath.open('w',newline='',encoding='utf-8') as f:csv.writer(f,lineterminator='\n').writerows(rows)
s=u.load_asset('/Game/Data/S_Balance');ptr=st.native(s)
if NEW not in [m for m in st.members(s)]:
    old=set(st.members(s))
    assert st.add(ptr,st.make_type('real'))
    nw,=set(st.members(s))-old
    assert st.rename(ptr,st.c.byref(st.txt(nw)),st.c.byref(st.txt(NEW)))
print('LK members',st.members(s))
assert A.save_loaded_asset(s,False)
dt=u.load_asset('/Game/Data/DT_Balance');assert dt.fill_from_csv_file(str(csvpath),s);assert A.save_loaded_asset(dt,False)
print('LK DT',dt.export_to_csv_string().replace('\n',' | '))
add(gm,NEW,B.get_basic_type_by_name('real'))
# InitMorale : relit la ligne Night1 avec le nouveau champ
g,e=fresh('InitMorale')
r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
assert NEW in fields,list(fields)
go(g,e,[r]+[gset(g,k,fields[k]) for k in ['G1StartMorale','G2StartMorale','ThreatMoraleLoss','BlockedMoraleLoss','RetryMoraleGain',NEW]]);layout(g,e)
# RequestMove : B4 ferme tant que la releve n'est pas arrivee
g,e=fresh('RequestMove')
a=seq(e,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'Destination'),B='B4')))
elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'NightStart'))
gate=seq(a,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=elapsed,B=gval(g,NEW))))
go(g,gate,[feedback(g,"B4 reste fermée : la relève n'est pas encore arrivée. Tenez les portes."),notify(g)],'else')
a=seq(gate,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'GroupId'),B='G1')))
seq(a,selfcall(g,'OrderG1'))
b=seq(a,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'GroupId'),B='G2')),'else');seq(b,selfcall(g,'OrderG2'));layout(g,e)
save(gm)
print('LK GATE READY')
