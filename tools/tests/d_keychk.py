import unreal as u
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=u.BlueprintGraphEditor.get_graph_editor_by_name(fp,'EventGraph')
for n in g.list_all_nodes():
    if 'InputKey' in n.get_class().get_name():
        p=n.find_output_pin('Pressed')
        print('LK key',repr(str(n.get_node_title())),[(q.get_owning_node().get_node_title(),str(q.get_owning_node().find_input_pin('Choice').get_pin_value()) if q.get_owning_node().find_input_pin('Choice').is_valid() else '-') for q in p.list_connected_pins()])
u.SystemLibrary.quit_editor()
