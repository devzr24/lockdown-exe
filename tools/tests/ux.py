import unreal as u
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem)
def comps(path,cls):
    b=u.load_asset(path);out=[]
    for h in ss.k2_gather_subobject_data_for_blueprint(b):
        o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss.k2_find_subobject_data_from_handle(h))
        if isinstance(o,cls):out.append(o)
    return b,out
b,ws=comps('/Game/Blueprints/BP_WallScreen',u.WidgetComponent)
for o in ws:o.set_editor_property('relative_scale3d',u.Vector(1,0.3646,0.3646))
u.BlueprintEditorLibrary.compile_blueprint(b);u.EditorAssetLibrary.save_loaded_asset(b,False)
b,wi=comps('/Game/Blueprints/BP_FPPawn',u.WidgetInteractionComponent)
for o in wi:
    o.set_editor_property('show_debug',True);o.set_editor_property('debug_color',u.LinearColor(1,0.1,0.1,1))
    print('LK dbg',o.get_editor_property('show_debug'))
u.BlueprintEditorLibrary.compile_blueprint(b);u.EditorAssetLibrary.save_loaded_asset(b,False)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
V=u.Vector
for a in ea.get_all_level_actors():
    l=a.get_actor_label()
    if l=='EcranMural':a.set_actor_location(V(600,15,195),False,False)
    elif l=='Bureau':a.set_actor_location(V(250,250,45),False,False)
    elif l=='Joueur':a.set_actor_location(V(600,330,92),False,False)
    elif isinstance(a,u.PlayerStart):a.set_actor_location(V(600,330,92),False,False)
t=ea.spawn_actor_from_class(u.TextRenderActor,V(900,12,200));t.set_actor_label('AideMurale')
t.set_actor_rotation(u.Rotator(0,0,90),False)
c=t.get_component_by_class(u.TextRenderComponent)
c.set_text('ZQSD / flèches : marcher\nSouris : viser (point rouge)\nClic gauche ou E : cliquer')
c.set_editor_property('world_size',14.0);c.set_editor_property('text_render_color',u.Color(230,230,230,255))
print('LK saved',ls.save_current_level());u.SystemLibrary.quit_editor()
