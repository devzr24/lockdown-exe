import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
o=open(os.path.join(os.environ['TEMP'],'near19.txt'),'w',encoding='utf-8')
acts=ea.get_all_level_actors()
c=[a for a in acts if a.get_actor_label()=='Panneau_Sas_Manuel'][0].get_actor_location()
o.write('manuel %s\n'%c)
for a in acts:
    l=a.get_actor_location()
    d=((l.x-c.x)**2+(l.y-c.y)**2)**.5
    if d<500 and not a.get_class().get_name().startswith(('StaticMeshActor','Light','Point','Spot')):
        t=[str(x.get_editor_property('text')).replace('\n','~') for x in a.get_components_by_class(u.TextRenderComponent)]
        o.write('%s | %s | %s | %.0f,%.0f,%.0f | %s\n'%(a.get_actor_label(),a.get_class().get_name(),str(a.get_actor_rotation().yaw)[:6],l.x,l.y,l.z,t))
o.close();u.SystemLibrary.quit_editor()
