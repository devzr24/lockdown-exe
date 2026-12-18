import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
V=u.Vector;R=u.Rotator
def cls(n):return u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n))
for a in list(ea.get_all_level_actors()):
    l=a.get_actor_label()
    if l=='Bureau' or l.startswith('Lumiere_B') or l in('BureauControle','Disjoncteur','Radio_G1','Radio_G2') or l.startswith('LumZone_'):
        if l.startswith('Lumiere_B'):
            lc=a.get_component_by_class(u.PointLightComponent);print('LK old light',l,lc.get_editor_property('intensity'),lc.get_editor_property('attenuation_radius'),lc.get_editor_property('cast_shadows'),lc.get_editor_property('light_color'),a.get_actor_location())
        ea.destroy_actor(a)
# lumieres de zone : memes emplacements
for z,(x,y) in {'B1':(600,600),'B2':(1800,600),'B3':(3000,600),'B4':(3000,1800),'B5':(1800,1800),'B6':(600,1800)}.items():
    a=ea.spawn_actor_from_class(cls('BP_ZoneLight'),V(x,y,440));a.set_actor_label('LumZone_'+z);a.set_editor_property('ZoneId',z);a.set_editor_property('BaseIntensity',250.0);lc=a.get_component_by_class(u.PointLightComponent);lc.set_editor_property('intensity_units',u.LightUnits.CANDELAS);lc.set_editor_property('cast_shadows',False);lc.set_editor_property('intensity',250.0);lc.set_editor_property('attenuation_radius',1400.0);a.set_folder_path('Ambiance')
def spawn(c,label,loc,yaw,**props):
    a=ea.spawn_actor_from_class(cls(c),V(*loc));a.set_actor_label(label);a.set_actor_rotation(R(0,0,yaw),False)
    for k,v in props.items():a.set_editor_property(k,v)
    a.set_folder_path('Objets');return a
# bureau contre le mur ouest, face a l'est (yaw 90)
spawn('BP_ControlDesk','BureauControle',(115,800,0),90)
# disjoncteur sur le mur ouest, face a l'est
spawn('BP_Breaker','Disjoncteur',(62,330,150),90)
# combines sur le bureau : (lx,ly)->(115-ly,800+lx)
spawn('BP_RadioHandset','Radio_G1',(155,870,103),90,GroupId='G1')
spawn('BP_RadioHandset','Radio_G2',(157,728,103),90,GroupId='G2')
ls.save_current_level();print('LK placed')
u.SystemLibrary.quit_editor()
