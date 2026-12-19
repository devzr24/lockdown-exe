import unreal as u
G=u.BlueprintGraphEditor;B=u.BlueprintEditorLibrary
b=u.load_asset('/Game/Blueprints/BP_ChoiceSwitch');ge=G.get_graph_editor_by_name(b,'Refresh')
n={x.get_name():x for x in ge.list_all_nodes()}['K2Node_CallFunction_2']
p=n.find_input_pin('B');p.set_pin_value('SACRIFICE B6 · commande de l’aube\nverrouillée jusqu’au choix final')
assert B.compile_blueprint(b);assert u.EditorAssetLibrary.save_loaded_asset(b,False);print('LK n_label done',p.get_pin_value())
u.SystemLibrary.quit_editor()
