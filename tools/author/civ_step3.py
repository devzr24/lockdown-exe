# Carte : les cinq survivants deviennent les civils. Vetements gardes (AliveMat et DeadMat vides), tailles variees.
import unreal as u
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D')
by={a.get_actor_label():a for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()}
for lab,n,h in (('G1_1','005',.92),('G1_2','006',.985),('G2_1','010',.97),('G2_2','013',.91),('G2_3','012',1.)):
    a=by['Survivant_'+lab];m=u.load_asset('/Game/LOCKDOWN/Characters/Civils/Civil_%s/SKM_Civil_%s'%(n,n));assert m
    for k,v in (('MeshAsset',m),('AliveMat',None),('DeadMat',None)):a.set_editor_property(k,v)
    a.set_actor_scale3d(u.Vector(h,h,h));c=a.get_component_by_class(u.SkeletalMeshComponent);c.set_skeletal_mesh_asset(m)
    print('LK',lab,n,a.get_editor_property('GroupId'))
assert L.save_current_level();print('LK PASS civ_step3');u.SystemLibrary.quit_editor()
