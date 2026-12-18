import unreal as u,os
A=u.EditorAssetLibrary
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
# --- materiau gris
mp='/Game/LOCKDOWN/Materials/M_Gray'
if not A.does_asset_exist(mp):
    m=u.AssetToolsHelpers.get_asset_tools().create_asset('M_Gray','/Game/LOCKDOWN/Materials',u.Material,u.MaterialFactoryNew())
    ml=u.MaterialEditingLibrary
    c=ml.create_material_expression(m,u.MaterialExpressionConstant3Vector,-300,0);c.set_editor_property('constant',u.LinearColor(0.35,0.36,0.38,1))
    ml.connect_material_property(c,'',u.MaterialProperty.MP_BASE_COLOR)
    r=ml.create_material_expression(m,u.MaterialExpressionConstant,-300,200);r.set_editor_property('r',0.9)
    ml.connect_material_property(r,'',u.MaterialProperty.MP_ROUGHNESS)
    ml.recompile_material(m);A.save_loaded_asset(m,False)
gray=u.load_asset(mp)
assert ls.new_level('/Game/Maps/L_Night1_3D')
cube=u.load_asset('/Engine/BasicShapes/Cube.Cube')
V=u.Vector
def box(label,cx,cy,cz,sx,sy,sz):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(cx,cy,cz));a.set_actor_label(label)
    c=a.static_mesh_component;c.set_static_mesh(cube);c.set_material(0,gray);c.set_mobility(u.ComponentMobility.MOVABLE)
    a.set_actor_scale3d(V(sx/100,sy/100,sz/100));return a
W,H,T=3600,2400,400
CELL=1200;DOOR=300
box('Sol',W/2,H/2,-10,W,H,20);box('Plafond',W/2,H/2,T+10,W,H,20)
for n,(x,y,sx,sy) in {'MurS':(W/2,0,W,20),'MurN':(W/2,H,W,20),'MurO':(0,H/2,20,H),'MurE':(W,H/2,20,H)}.items():box(n,x,y,T/2,sx,sy,T)
# cloisons verticales (x=1200, 2400) avec une porte au milieu de chaque piece
for i,x in enumerate((CELL,2*CELL)):
    for j in range(2):
        y0=j*CELL;seg=(CELL-DOOR)/2
        box('CloisonV%d_%d_a'%(i,j),x,y0+seg/2,T/2,20,seg,T);box('CloisonV%d_%d_b'%(i,j),x,y0+CELL-seg/2,T/2,20,seg,T)
# cloison horizontale (y=1200)
seg=(CELL-DOOR)/2
for i in range(3):
    x0=i*CELL
    box('CloisonH%d_a'%i,x0+seg/2,CELL,T/2,seg,20,T);box('CloisonH%d_b'%i,x0+CELL-seg/2,CELL,T/2,seg,20,T)
# zones : B1..B3 en bas (poste de controle en B1), B6..B4 en haut
cells={1:(0,0),2:(1,0),3:(2,0),4:(2,1),5:(1,1),6:(0,1)}
zv=u.load_class(None,'/Game/Blueprints/BP_ZoneVolume.BP_ZoneVolume_C')
for z,(i,j) in cells.items():
    cx,cy=CELL*i+CELL/2,CELL*j+CELL/2
    a=ea.spawn_actor_from_class(zv,V(cx,cy,T/2));a.set_actor_label('Zone_B%d'%z)
    a.set_editor_property('ZoneId',z);a.set_editor_property('IsConsoleZone',z==1)
    b=a.get_component_by_class(u.BoxComponent);b.set_editor_property('box_extent',V(CELL/2-40,CELL/2-40,T/2))
    l=ea.spawn_actor_from_class(u.PointLight,V(cx,cy,T-60));l.set_actor_label('Lumiere_B%d'%z)
    lc=l.get_component_by_class(u.PointLightComponent);lc.set_mobility(u.ComponentMobility.MOVABLE);lc.set_editor_property('intensity',2500.0);lc.set_editor_property('attenuation_radius',1400.0)
    print('LK zone',z,a.get_editor_property('ZoneId'),a.get_editor_property('IsConsoleZone'))
# poste de controle : bureau, ecran mural, pawn
box('Bureau',600,420,45,260,90,90)
sc=ea.spawn_actor_from_class(u.load_class(None,'/Game/Blueprints/BP_WallScreen.BP_WallScreen_C'),V(600,15,210));sc.set_actor_label('EcranMural')
sc.set_actor_rotation(u.Rotator(0,0,90),False)
pw=ea.spawn_actor_from_class(u.load_class(None,'/Game/Blueprints/BP_FPPawn.BP_FPPawn_C'),V(600,800,92));pw.set_actor_label('Joueur')
pw.set_actor_rotation(u.Rotator(0,-90,0),False)
ps=ea.spawn_actor_from_class(u.PlayerStart,V(600,800,92))
world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
ws=world.get_world_settings();ws.set_editor_property('default_game_mode',u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C'))
print('LK screen scale',sc.get_actor_scale3d(),sc.get_actor_rotation())
print('LK saved',ls.save_current_level())
u.SystemLibrary.quit_editor()
