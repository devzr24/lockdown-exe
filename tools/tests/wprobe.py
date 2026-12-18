import unreal as u
A=u.EditorAssetLibrary
p='/Game/UI/WBP_Probe3D'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
wb=u.AssetToolsHelpers.get_asset_tools().create_asset('WBP_Probe3D','/Game/UI',u.WidgetBlueprint,f)
print('LK wb',wb)
tree=u.find_object(wb,'WidgetTree');print('LK tree',tree)
if tree:
    root=u.new_object(u.CanvasPanel,tree,'Root');tree.set_editor_property('root_widget',root)
    tb=u.new_object(u.TextBlock,tree,'Titre');tb.set_editor_property('text','Bonjour');slot=root.add_child(tb);print('LK slot',slot)
    slot.set_editor_property('position',u.Vector2D(20,20));slot.set_editor_property('size',u.Vector2D(600,80))
    print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
