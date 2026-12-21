import os,unreal as u
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','label_probe13.txt'),'w',encoding='utf-8')
def W(s):
    out.write(str(s)+'\n')
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    l=a.get_actor_label();c=a.get_class().get_name()
    if l.startswith(('Ordre_','Compteur')) or c in ('BP_Survivor_C','BP_FPPawn_C','PlayerStart') or 'Survivor' in l or 'G1' in l or 'G2' in l:
        W('ACT %s [%s] loc=%s rot=%s'%(l,c,a.get_actor_location(),a.get_actor_rotation()))
        if l.startswith(('Ordre_','Compteur')):
            for t in a.get_components_by_class(u.TextRenderComponent):
                W('   TXT %s rel_loc=%s rel_rot=%s size=%s col=%s text=%r'%(t.get_name(),t.get_editor_property('relative_location'),t.get_editor_property('relative_rotation'),t.get_editor_property('world_size'),t.get_editor_property('text_render_color'),str(t.get_editor_property('text'))))
            for m in a.get_components_by_class(u.StaticMeshComponent):
                W('   MESH %s rel_loc=%s scale=%s'%(m.get_name(),m.get_editor_property('relative_location'),m.get_editor_property('relative_scale3d')))
            for b in a.get_components_by_class(u.BoxComponent):
                W('   BOX %s rel_loc=%s ext=%s'%(b.get_name(),b.get_editor_property('relative_location'),b.get_editor_property('box_extent')))
fp=u.load_class(None,'/Game/Blueprints/BP_FPPawn.BP_FPPawn_C')
d=u.get_default_object(fp)
for cam in d.get_components_by_class(u.CameraComponent):
    W('CAM rel_loc=%s'%cam.get_editor_property('relative_location'))
for cap in d.get_components_by_class(u.CapsuleComponent):
    W('CAPSULE half_height=%s'%cap.get_editor_property('capsule_half_height'))
out.close();u.SystemLibrary.quit_editor()
