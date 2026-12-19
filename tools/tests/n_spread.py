import unreal as u,csv,io,os
A=u.EditorAssetLibrary
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
rows[1][rows[0].index('SpreadProbability')]='0.08'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_n.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_);assert A.save_loaded_asset(dt,False);print('LK spread ok',rows[1][rows[0].index('SpreadProbability')])
u.SystemLibrary.quit_editor()
