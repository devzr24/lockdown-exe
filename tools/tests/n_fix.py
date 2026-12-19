import unreal as u,csv,io,os
A=u.EditorAssetLibrary
# 1. DT_Balance : DoorHoldSeconds 20 -> 25
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
rows[1][rows[0].index('DoorHoldSeconds')]='25'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_n.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_);assert A.save_loaded_asset(dt,False);print('LK dt ok',rows[1][rows[0].index('DoorHoldSeconds')])
# 2. WBP_Intro : texte des consignes
w=u.load_asset('/Game/UI/WBP_Intro');n=0
for nm in ('Body0','Body1','Body2','Sub'):
    ch=u.find_object(w,'WidgetTree.'+nm)
    if not ch:continue
    t=str(ch.get_text());print('LK',nm,t.replace('\n',' / '))
    if '20 s' in t:ch.set_text(t.replace('20 s','25 s'));n+=1
print('LK intro replaced',n)
if n:assert u.BlueprintEditorLibrary.compile_blueprint(w) and A.save_loaded_asset(w,False)
u.SystemLibrary.quit_editor()
