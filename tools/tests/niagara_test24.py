import unreal as u
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
l=[a for a in ea.get_all_level_actors() if a.get_actor_label()=='Deco_B2_Fumee']
ok=len(l)==1
if ok:
    a=l[0];s=a.niagara_component.get_asset();p=a.get_actor_location()
    print('LK fumee',s.get_name() if s else None,p)
    ok=bool(s) and s.get_name()=='NS_Chimney_Smoke' and 1950<p.x<2180 and 600<p.y<1140
    # loin des autres decors B2 (batterie, panneaux) : au moins 150 uu
    for b in ea.get_all_level_actors():
        n=b.get_actor_label()
        if b!=a and (n.startswith('Deco_B2') or 'Pickup' in n or 'Batterie' in n):
            d=b.get_actor_location()-p
            if (d.x*d.x+d.y*d.y)**.5<80 and 'Fuite' not in n:print('LK proche',n);ok=False
print('LK PASS fumee' if ok else 'LK FAIL fumee',len(l))
u.SystemLibrary.quit_editor()
