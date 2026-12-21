import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
o=open(os.path.join(os.environ['TEMP'],'surv26.txt'),'w',encoding='utf-8')
for a in ea.get_all_level_actors():
    if 'Survivant' in a.get_actor_label():
        m=[];o.write(a.get_actor_label()+' MeshAsset '+str(a.get_editor_property('MeshAsset'))+'\n')
        o.write('%s | %s | %s\n'%(a.get_actor_label(),a.get_class().get_name(),m))
    if a.get_actor_label()=='Repere_B6_Plaque':o.write('plaque z %.0f\n'%a.get_actor_location().z)
o.close();u.SystemLibrary.quit_editor()
