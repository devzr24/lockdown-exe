import unreal as u
A=u.EditorAssetLibrary
p='/Game/UI/WBP_Probe'
f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
w=u.AssetToolsHelpers.get_asset_tools().create_asset('WBP_Probe','/Game/UI',u.WidgetBlueprint,f)
tree=u.find_object(w,'WidgetTree')
cv=u.new_object(u.CanvasPanel,outer=tree,name='RootCanvas')
sl=u.get_default_object(u.SystemLibrary)
try:
    r=sl.call_method('SetObjectPropertyByName',(tree,'RootWidget',cv));print('LK set',r)
except Exception as e:print('LK err',e)
print('LK find',u.find_object(w,'WidgetTree.RootCanvas'))
try:print('LK bp compile',u.BlueprintEditorLibrary.compile_blueprint(w))
except Exception as e:print('LK cerr',e)
tb=u.new_object(u.TextBlock,outer=tree,name='T1');tb.set_text('x')
try:
    print('LK add',cv.add_child(tb))
except Exception as e:print('LK aerr',e)
print('LK children',[c.get_name() for c in cv.get_all_children()])
A.delete_asset(p)
u.SystemLibrary.quit_editor()
