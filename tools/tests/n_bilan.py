import unreal as u,re
G=u.BlueprintGraphEditor;B=u.BlueprintEditorLibrary;A=u.EditorAssetLibrary
gm=u.load_asset('/Game/Blueprints/GM_Lockdown')
names=[]
for src in open(u.Paths.project_dir()+'../tools/tests/n_bilan_graphs.txt',encoding='utf-8').read().split(','):names.append(src.strip())
OLD='prend en charge les survivants à B4.';NEW='arrive à l’aube et prend en charge les survivants.'
n=0
for gname in names:
    try:ge=G.get_graph_editor_by_name(gm,gname)
    except Exception:continue
    if not ge:continue
    for nd in ge.list_all_nodes():
        for p in nd.list_input_pins():
            try:pv=str(p.get_pin_value())
            except Exception:continue
            if OLD in pv:
                p.set_pin_value(pv.replace(OLD,NEW));n+=1;print('LK pin',gname,nd.get_name(),p.get_pin_name())
print('LK replaced',n)
assert n>0
assert B.compile_blueprint(gm);assert A.save_loaded_asset(gm,False);print('LK n_bilan done')
u.SystemLibrary.quit_editor()
