import unreal as u,math
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
V=u.Vector;R=u.Rotator
MK='/Game/LOCKDOWN/Environment/Megakit/'
# ---- nettoyage
for a in list(ea.get_all_level_actors()):
    l=a.get_actor_label()
    if l in('Sol','Plafond') or l.startswith('Mur') or l.startswith('Cloison') or l.startswith('K_') or l.startswith('P_') or l.startswith('Porte_') or l.startswith('Trappe_'):ea.destroy_actor(a)
cube=u.load_asset('/Engine/BasicShapes/Cube.Cube');gray=u.load_asset('/Game/LOCKDOWN/Materials/M_Gray')
def proxy(label,cx,cy,cz,sx,sy,sz):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(cx,cy,cz));a.set_actor_label(label)
    c=a.static_mesh_component;c.set_static_mesh(cube);c.set_material(0,gray);c.set_mobility(u.ComponentMobility.MOVABLE)
    a.set_actor_scale3d(V(sx/100,sy/100,sz/100));a.set_actor_hidden_in_game(True);a.set_folder_path('Collision');return a
def kit(label,path,x,y,z,yaw=0,roll=0):
    a=ea.spawn_actor_from_class(u.StaticMeshActor,V(x,y,z));a.set_actor_label(label)
    c=a.static_mesh_component;c.set_static_mesh(u.load_asset(MK+path));c.set_collision_profile_name('NoCollision');c.set_mobility(u.ComponentMobility.MOVABLE)
    a.set_actor_rotation(R(roll,0,yaw),False);a.set_folder_path('Megakit');return a
W,H,T,CELL,TH,GAP=3600,2400,500,1200,120,420
proxy('Sol',W/2,H/2,-10,W,H,20);proxy('Plafond',W/2,H/2,T+10,W,H,20)
proxy('MurS',W/2,0,T/2,W,TH,T);proxy('MurN',W/2,H,T/2,W,TH,T);proxy('MurO',0,H/2,T/2,TH,H,T);proxy('MurE',W,H/2,T/2,TH,H,T)
DOORS_V={(1200,600):'b1 b2',(2400,600):'b2 b3',(2400,1800):'b4 b5',(1200,1800):'b5 b6'}   # (x,yc)
DOORS_H={(3000,1200):'b3 b4'}                                                              # (xc,y)
# proxies de cloisons
for x in (1200,2400):
    for yc in (600,1800):
        y0=yc-600
        proxy('CloisonV_%d_%d_a'%(x,yc),x,y0+(yc-GAP/2-y0)/2,T/2,TH,yc-GAP/2-y0,T)
        proxy('CloisonV_%d_%d_b'%(x,yc),x,yc+GAP/2+(y0+CELL-yc-GAP/2)/2,T/2,TH,y0+CELL-yc-GAP/2,T)
proxy('CloisonH_a',(3000-GAP/2)/2,1200,T/2,3000-GAP/2,TH,T);proxy('CloisonH_b',3000+GAP/2+(W-3000-GAP/2)/2,1200,T/2,W-3000-GAP/2,TH,T)
THR={(2,0),(3,0),(5,0),(6,0),(8,0),(2,1),(3,1),(5,1),(6,1),(8,1),(7,2),(7,3),(6,2),(6,3),(2,2),(2,3),(3,2),(3,3),(5,2),(5,3),(8,2),(8,3)} if False else {(2,1),(3,1),(5,1),(6,1),(2,4),(3,4),(5,4),(6,4),(7,2),(7,3)}
# ---- sols et plafonds
for i in range(9):
    for j in range(6):
        x,y=200+400*i,200+400*j
        kit('K_Sol_%d_%d'%(i,j),'Platforms/Platform_Metal' if (i,j) in THR else 'Platforms/Platform_Simple',x,y,0)
        kit('K_Plaf_%d_%d'%(i,j),'Platforms/Platform_DarkPlates',x,y,T,roll=180)
# ---- murs : (pivot facteur 216 ; face visible a +-60 de la ligne)
def wall(tag,X,Y,facing):
    # facing : direction de la face visible (+x, -x, +y, -y) ; (X,Y) = point de la ligne
    d={'+x':(216,0,0),'-x':(-216,0,180),'+y':(0,216,90),'-y':(0,-216,-90)}[facing]
    for nm in ('Walls/WallAstra_Straight','Walls/TopSimple_Straight'):
        kit('K_%s_%s'%(tag,nm.split('_')[0].split('/')[1]) if False else 'K_%s_%s'%(tag,nm.split('/')[1]),nm,X+d[0],Y+d[1],0,d[2])
for k in range(9):    # perimetre sud et nord, cloison horizontale
    xc=200+400*k
    wall('S%d'%k,xc,0,'+y');wall('N%d'%k,xc,H,'-y')
    if k!=7:wall('HN%d'%k,xc,1200,'+y');wall('HS%d'%k,xc,1200,'-y')
for k in range(6):
    yc=200+400*k
    wall('W%d'%k,0,yc,'+x');wall('E%d'%k,W,yc,'-x')
for x in (1200,2400):
    for j in range(2):
        for kk in (0,2):
            yc=j*1200+200+400*kk
            wall('VE%d_%d_%d'%(x,j,kk),x,yc,'+x');wall('VW%d_%d_%d'%(x,j,kk),x,yc,'-x')
# ---- portes
door=u.load_class(None,'/Game/Blueprints/BP_Door.BP_Door_C')
def mkdoor(label,did,x,y,yaw,scale=1.0,hatch=False):
    a=ea.spawn_actor_from_class(door,V(x,y,0));a.set_actor_label(label);a.set_actor_rotation(R(0,0,yaw),False);a.set_editor_property('DoorId',did)
    if hatch:
        a.set_actor_scale3d(V(scale,scale,scale))
        for c in a.get_components_by_class(u.StaticMeshComponent):
            if c.get_name() in('Frame','PanelB'):c.set_visibility(False)
    a.set_folder_path('Portes');return a
for (x,yc),did in DOORS_V.items():mkdoor('Porte_%s'%did.replace(' ','-'),did,x,yc,90)
for (xc,y),did in DOORS_H.items():mkdoor('Porte_%s'%did.replace(' ','-'),did,xc,y,0)
mkdoor('Trappe_b1-b5_B1','b1 b5',900,1138,0,0.5,True);mkdoor('Trappe_b1-b5_B5','b1 b5',1500,1262,180,0.5,True)
mkdoor('Trappe_b3-b6_B3','b3 b6',2540,1138,0,0.5,True);mkdoor('Trappe_b3-b6_B6','b3 b6',600,1262,180,0.5,True)
# ---- leviers
LEV={'B1-B2':(1124,310,180),'B2-B3':(2324,310,180),'B3-B4':(3290,1124,-90),'B4-B5':(2476,1510,0),'B5-B6':(1276,1510,0),'B1-B5':(800,1124,-90),'B3-B6':(2650,1124,-90)}
for a in ea.get_all_level_actors():
    l=a.get_actor_label()
    if l.startswith('Levier_') and l[7:] in LEV:
        x,y,yaw=LEV[l[7:]];a.set_actor_location(V(x,y,0),False,False);a.set_actor_rotation(R(0,0,yaw),False)
    if l=='EcranMural':a.set_actor_location(V(600,78,195),False,False)
    if l=='AideMurale':a.set_actor_location(V(962,75,260),False,False)
    if l.startswith('Nom_'):
        p=a.get_actor_location();a.set_actor_location(V(p.x,p.y,480),False,False)
    if l.startswith('Lumiere_B'):
        p=a.get_actor_location();a.set_actor_location(V(p.x,p.y,440),False,False)
    if l.startswith('Zone_B'):
        p=a.get_actor_location();a.set_actor_location(V(p.x,p.y,250),False,False)
        b=a.get_component_by_class(u.BoxComponent);e=b.get_editor_property('box_extent');b.set_editor_property('box_extent',V(e.x,e.y,250))
print('LK saved',ls.save_current_level())
u.SystemLibrary.quit_editor()
