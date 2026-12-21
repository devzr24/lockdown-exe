import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# --- BP_Pickup : la boite de visee ne bloque plus le joueur (visibilite seulement)
b=u.load_asset('/Game/Blueprints/BP_Pickup')
for h in ss_.k2_gather_subobject_data_for_blueprint(b):
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    if isinstance(o,u.BoxComponent) and o.get_name().startswith('Hit'):
        o.set_collision_enabled(u.CollisionEnabled.QUERY_ONLY)
        o.set_collision_response_to_all_channels(u.CollisionResponseType.ECR_IGNORE)
        o.set_collision_response_to_channel(u.CollisionChannel.ECC_VISIBILITY,u.CollisionResponseType.ECR_BLOCK)
        print('LK Hit collision set',o.get_name())
save(b)
# --- trois batteries (positions de docs/placements_exploration_acteurs.csv, au sol en attendant le decor)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
for a in list(ea.get_all_level_actors()):
    if a.get_actor_label().startswith('Batterie_'):ea.destroy_actor(a)
cls=u.load_class(None,'/Game/Blueprints/BP_Pickup.BP_Pickup_C')
for label,slot,amt,pos in [('Batterie_B2','B2_Armoire',25.0,(1800,1000,0)),('Batterie_B4','B4_Chariot',15.0,(3290,2040,0)),('Batterie_B5','B5_Maintenance',25.0,(1640,2180,0))]:
    a=ea.spawn_actor_from_class(cls,V(*pos));a.set_actor_label(label)
    a.set_editor_property('SlotId',slot);a.set_editor_property('Amount',amt);a.set_folder_path('Objets')
ls.save_current_level();print('LK batteries placed')
u.SystemLibrary.quit_editor()
