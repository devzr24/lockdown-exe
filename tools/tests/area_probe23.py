import unreal as u,os
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
o=open(os.path.join(os.environ['TEMP'],'area23.txt'),'w',encoding='utf-8')
c=(1900,2050)
for a in ea.get_all_level_actors():
    l=a.get_actor_location()
    if abs(l.x-c[0])<650 and abs(l.y-c[1])<550:
        org,ext=a.get_actor_bounds(False)
        o.write('%s | %s | org %.0f,%.0f,%.0f ext %.0f,%.0f,%.0f\n'%(a.get_actor_label()[:34],a.get_class().get_name()[:18],org.x,org.y,org.z,ext.x,ext.y,ext.z))
o.close();u.SystemLibrary.quit_editor()
