import unreal as u
A=u.EditorAssetLibrary
def mk(name,parent):
    p='/Game/Blueprints/'+name
    if A.does_asset_exist(p):A.delete_asset(p)
    f=u.BlueprintFactory();f.set_editor_property('parent_class',parent)
    return u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Blueprints',u.Blueprint,f)
b=mk('BP_ProbeX',u.Character)
print('LK bp',b)
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem)
hs=ss.k2_gather_subobject_data_for_blueprint(b)
print('LK handles',[str(ss.k2_find_subobject_data_from_handle(h)) for h in hs][:5])
root=hs[0]
pr=u.AddNewSubobjectParams(parent_handle=root,new_class=u.CameraComponent,blueprint_context=b)
h,fail=ss.add_new_subobject(pr);print('LK add',h,fail)
d=ss.k2_find_subobject_data_from_handle(h)
obj=u.SubobjectDataBlueprintFunctionLibrary.get_object(d);print('LK obj',obj)
for cls in (u.WidgetInteractionComponent,):
    pr=u.AddNewSubobjectParams(parent_handle=root,new_class=cls,blueprint_context=b);print('LK add2',ss.add_new_subobject(pr))
print('LK input nodes',[x for x in dir(u) if x.startswith('K2Node_Input')])
u.BlueprintEditorLibrary.compile_blueprint(b);A.save_loaded_asset(b,False)
A.delete_asset('/Game/Blueprints/BP_ProbeX')
