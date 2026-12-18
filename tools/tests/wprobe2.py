import unreal as u
A=u.EditorAssetLibrary
p='/Game/UI/WBP_Probe3D'
if A.does_asset_exist(p):A.delete_asset(p)
f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
wb=u.AssetToolsHelpers.get_asset_tools().create_asset('WBP_Probe3D','/Game/UI',u.WidgetBlueprint,f)
tree=u.find_object(wb,'WidgetTree') or [o for o in [wb] if False];print('LK tree',tree)
print('LK tfn',[x for x in dir(tree) if not x.startswith('_')] if tree else 'none')
print('LK root',tree.get_editor_property('root_widget') if False else 'skip')
print('LK lib',[x for x in dir(u) if 'WidgetBlueprint' in x or 'UMGEditor' in x or 'WidgetTree' in x or 'WidgetEditor' in x])
u.SystemLibrary.quit_editor()
