# Signal du sas en B3, etape 2 : pose BP_SasSignal et masque la lampe verte fixe et l'ancien bouton (masques, pas supprimes). Rejouable. A lancer sur une copie.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem);A={a.get_actor_label():a for a in S.get_all_level_actors()}
if 'Signal_Sas' in A:S.destroy_actor(A['Signal_Sas'])
A['SigLum_B4'].get_component_by_class(u.LightComponent).set_visibility(False)
for n in('SigLum_B4_Mesh','Sortie_Pupitre_Bouton'):A[n].set_actor_hidden_in_game(True);A[n].static_mesh_component.set_visibility(False)
a=S.spawn_actor_from_class(u.load_class(None,'/Game/Blueprints/BP_SasSignal.BP_SasSignal_C'),u.Vector(3000,1170,372));a.set_actor_label('Signal_Sas');a.set_folder_path('Objets')
assert L.save_current_level();print('LK PASS sas_step2');u.SystemLibrary.quit_editor()
