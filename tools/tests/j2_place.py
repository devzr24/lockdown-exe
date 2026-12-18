import unreal as u
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
cls=u.load_class(None,'/Game/Blueprints/BP_Survivor.BP_Survivor_C')
for a in ea.get_all_level_actors():
    if a.get_class().get_name()=='BP_Survivor_C':ea.destroy_actor(a)
V=u.Vector
# (groupe, depart, via, sortie, yaw)
rows=[('G1',V(2940,520,0),V(3000,1200,0),V(2940,1700,0),90),('G1',V(3060,600,0),V(3000,1200,0),V(3070,1760,0),90),
 ('G2',V(1720,1860,0),V(2400,1800,0),V(2880,1760,0),0),('G2',V(1800,1740,0),V(2400,1800,0),V(2920,1840,0),0),('G2',V(1880,1840,0),V(2400,1800,0),V(2960,1700,0),0)]
n={'G1':0,'G2':0}
for gid,p,via,ex,yaw in rows:
    n[gid]+=1
    a=ea.spawn_actor_from_class(cls,p,u.Rotator(0,0,yaw))
    a.set_actor_label('Survivant_%s_%d'%(gid,n[gid]))
    a.set_editor_property('GroupId',gid);a.set_editor_property('Via',via);a.set_editor_property('Exit',ex)
    a.set_editor_property('AliveMat',u.load_asset('/Game/LOCKDOWN/Materials/MI_Surv_'+gid))
    a.set_folder_path('Survivants')
print('LK placed',len(rows))
level.save_current_level();print('LK saved')
u.SystemLibrary.quit_editor()
