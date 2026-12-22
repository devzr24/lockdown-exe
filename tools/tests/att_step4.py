# Attaque, etape 4 : L_Night1_3D, l'infecte du foyer de B2 s'ecarte de la ligne batterie - porte B3 (il y etait a 44 cm). Lui seul bouge. Rejouable. A lancer sur une copie.
import unreal as u,os,math
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');x,y=2200,1000
a=next(a for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors() if a.get_actor_label()=='Infecte_B2_Foyer')
a.set_actor_location_and_rotation(u.Vector(x,y,0),u.Rotator(pitch=0,yaw=math.degrees(math.atan2(600-y,1200-x)),roll=0),False,False)
assert L.save_current_level();print('LK PASS att_step4',a.get_actor_location());u.SystemLibrary.quit_editor()
