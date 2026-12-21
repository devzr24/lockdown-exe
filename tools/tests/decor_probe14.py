import os,unreal as u
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','decor_probe14.txt'),'w',encoding='utf-8')
def W(s):
    out.write(str(s)+'\n')
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
skip=('Mur','Sol','Plafond','Sig','Nom_','Guide_','Cloison','Porte_Fond')
for a in ea.get_all_level_actors():
    l=a.get_actor_label();c=a.get_class().get_name();p=a.get_actor_location()
    if c in ('WorldSettings','Brush','LightmassImportanceVolume','SkyAtmosphere','ExponentialHeightFog','SkyLight','DirectionalLight','AtmosphericFog','PostProcessVolume'):
        continue
    if l.startswith(skip):
        continue
    mesh=''
    try:
        m=a.get_components_by_class(u.StaticMeshComponent)
        if m and m[0].static_mesh:
            mesh=m[0].static_mesh.get_name()
    except Exception:
        pass
    W('%s [%s] (%d,%d,%d) %s'%(l,c,round(p.x),round(p.y),round(p.z),mesh))
out.close();u.SystemLibrary.quit_editor()
