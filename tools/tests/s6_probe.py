import unreal as u
wb=u.load_asset('/Game/UI/WBP_Main3D')
G=u.BlueprintGraphEditor
names=['EventGraph','DisplayCall','Refresh','RefreshGroups','RefreshMail','RefreshState','RefreshStory','OnPreviewKeyDown','RefreshCameras','RefreshWing','RefreshDoors','RefreshEnergy']
for k in ('function_graphs','ubergraph_pages'):
    try:
        for g in wb.get_editor_property(k):names.append(g.get_name())
    except Exception as e:print('LK err',k,e)
print('LK graphs',sorted(set(names)))
for n in sorted(set(names)):
    g=G.get_graph_editor_by_name(wb,n)
    if not g:continue
    for nd in g.list_all_nodes():
        t=str(nd.get_node_title())
        if 'Visib' in t or 'Collapse' in t or t.startswith('Set Is'):
            d={str(p.get_pin_name()):str(p.get_pin_value()) for p in nd.list_input_pins()}
            print('LK',n,t,d)
u.SystemLibrary.quit_editor()
