import os,unreal as u
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','bounds_probe14.txt'),'w',encoding='utf-8')
def W(s):
    out.write(str(s)+'\n')
A=u.EditorAssetLibrary
roots=['/Game/LOCKDOWN/Environment/Megakit/Props','/Game/LOCKDOWN/Environment/Props/ServerRack','/Game/LOCKDOWN/Environment/Props/Switchboard','/Game/LOCKDOWN/Environment/Props/HospitalTrolley','/Game/LOCKDOWN/Environment/Props/Crt']
for r in roots:
    try:
        paths=sorted(A.list_assets(r,True,False))
    except Exception as e:
        W('ERR '+r+' '+str(e));continue
    for p in paths:
        m=u.load_asset(p)
        if isinstance(m,u.StaticMesh):
            b=m.get_bounds();o=b.origin;e=b.box_extent
            W('%s | origin(%d,%d,%d) size(%d x %d x %d) zmin %d zmax %d'%(p.split('/Environment/')[1],o.x,o.y,o.z,e.x*2,e.y*2,e.z*2,o.z-e.z,o.z+e.z))
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label() in ('Deco_Chariot_B4','Batterie_B2','Batterie_B4','Batterie_B5'):
        o,e=a.get_actor_bounds(False);W('ACTOR %s origin(%d,%d,%d) size(%d x %d x %d) rot %s scale %s'%(a.get_actor_label(),o.x,o.y,o.z,e.x*2,e.y*2,e.z*2,a.get_actor_rotation().yaw,a.get_actor_scale3d()))
out.close();u.SystemLibrary.quit_editor()
