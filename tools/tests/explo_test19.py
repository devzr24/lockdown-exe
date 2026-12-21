import unreal as u,time
# Decor B5 : acteurs presents, dans la zone, sans chevaucher survivants, batterie, panneau d'ordre ni support
level=u.get_editor_subsystem(u.LevelEditorSubsystem);ed=u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
acts=ed.get_all_level_actors()
deco=[a for a in acts if a.get_actor_label().startswith('Deco_B5_')]
labels=sorted(a.get_actor_label() for a in deco);print('LK deco',labels)
assert labels==['Deco_B5_Armoire','Deco_B5_Etagere_1','Deco_B5_Etagere_2','Deco_B5_Fuite','Deco_B5_Panneau_Acces','Deco_B5_Panneau_Danger'],labels
def bb(a):
    o,e=a.get_actor_bounds(False);return (o.x-e.x,o.x+e.x,o.y-e.y,o.y+e.y,o.z-e.z,o.z+e.z)
def hit(p,q,m=0):return p[0]<q[1]-m and q[0]<p[1]-m and p[2]<q[3]-m and q[2]<p[3]-m and p[4]<q[5] and q[4]<p[5]
others=[a for a in acts if a.get_actor_label().startswith(('Survivant_G2','Batterie_B5','Support_B5','Ordre_G2_B5'))]
assert len(others)>=6,len(others)
for a in deco:
    b=bb(a);print('LK',a.get_actor_label(),[round(x) for x in b])
    if 'Fuite' in a.get_actor_label():continue
    if 'Panneau_Danger' not in a.get_actor_label():
        assert 1260<=b[0] and b[1]<=2345 and 1260<=b[2] and b[3]<=2345,('hors zone',a.get_actor_label(),b)
    for o in others:
        assert not hit(b,bb(o),0),('chevauche',a.get_actor_label(),o.get_actor_label())
d=[a for a in deco if 'Fuite' in a.get_actor_label()][0]
mat=d.decal.get_decal_material();print('LK decal',mat.get_name() if mat else None);assert mat and mat.get_name()=='M_Leak01'
for n in ('Etagere_1','Armoire'):
    a=[x for x in deco if n in x.get_actor_label()][0]
    assert a.static_mesh_component.static_mesh is not None and a.static_mesh_component.static_mesh.get_num_triangles(0)>50
exp=['Deco_B2_Fuite','Deco_B2_Panneau_Acces','Deco_B2_Panneau_Danger','Deco_B3_Panneau_Acces','Deco_B3_Panneau_Danger','Deco_B4_Panneau_Acces','Deco_B4_Panneau_Danger']
have={a.get_actor_label() for a in acts}
assert set(exp)<=have,set(exp)-have
zones={'B2':(1200,2400,0,1200),'B3':(2400,3600,0,1200),'B4':(2400,3600,1200,2400)}
for a in acts:
    l=a.get_actor_label()
    if l.startswith(('Deco_B2_','Deco_B3_','Deco_B4_')) and l!='Deco_B2_Fumee':
        z=l[5:7];b=bb(a);x0,x1,y0,y1=zones[z]
        assert x0-5<=b[0] and b[1]<=x1+5 and y0-5<=b[2] and b[3]<=y1+5,('hors zone',l,b)
        for o in acts:
            n=o.get_actor_label()
            if n.startswith(('Batterie_','Support_','Ordre_','Survivant','Levier','Panneau_Sas','Compteur','Sig_','Deco_Chariot')) and hit(b,bb(o)):raise AssertionError(('chevauche',l,n))
print('LK PASS test19')
u.SystemLibrary.quit_editor()
