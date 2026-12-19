import unreal as u,math
level=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
for a in eas.get_all_level_actors():
    if a.get_actor_label().startswith('Guide_'):eas.destroy_actor(a)
cls=u.load_class(None,'/Game/Blueprints/BP_GuideMarker.BP_GuideMarker_C');assert cls
def flat(label,mode,x,y,z,tx,ty,text):
    yaw=math.degrees(math.atan2(ty-y,tx-x))+90
    return label,mode,(x,y,z),(90,yaw,0),text
def wall(label,mode,x,y,z,yaw,text):return label,mode,(x,y,z),(0,yaw,0),text
spec=[
 wall('Guide_Plaque_depart',0,735,83,170,90,'B2-B3 déjà verrouillée\nFaites demi-tour\npour protéger G2'),
 flat('Guide_Fleche_conduit',1,700,860,2,800,1124,'CONDUIT G2 »'),
 flat('Guide_Fleche_sortie_poste',2,930,550,2,1200,600,'B2 · LEVIER G1 »'),
 flat('Guide_Fleche_levier_G1',2,1910,535,2,2324,310,'LEVIER G1 »'),
 flat('Guide_Retour_depuis_B2',3,1580,660,2,1200,600,'RADIOS · B1 »'),
 flat('Guide_Retour_dans_B1',3,720,680,2,300,800,'RADIOS »'),
 wall('Guide_Plaque_radios_B2',3,1310,600,175,0,'B1 · RADIOS'),
 wall('Guide_Rappel_radios_B1',3,1030,600,175,0,'« RADIOS\nau fond, à gauche'),
 wall('Guide_Message_B1B2_verrouillee',4,1310,600,175,0,'Passage vers B1 verrouillé ·\nAttendez sa réouverture.'),
]
for label,mode,loc,rot,text in spec:
    a=eas.spawn_actor_from_class(cls,u.Vector(*loc),u.Rotator(roll=rot[2],pitch=rot[0],yaw=rot[1]))
    a.set_actor_label(label);a.set_editor_property('Mode',mode)
    c=a.get_components_by_class(u.TextRenderComponent)[0];c.set_editor_property('text',u.Text(text))
    if label in ('Guide_Plaque_radios_B2','Guide_Rappel_radios_B1','Guide_Message_B1B2_verrouillee'):c.set_editor_property('world_size',30.0 if mode==3 else 24.0)
    print('LK placed',label,mode,loc,rot)
assert level.save_current_level();print('LK n_guide4c done')
u.SystemLibrary.quit_editor()
