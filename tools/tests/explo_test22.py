import unreal as u
# La plaque B6 ne doit recouvrir aucun petit objet pose sur le meme mur (panneau, affiche)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
acts=list(ea.get_all_level_actors())
pl=[a for a in acts if a.get_actor_label()=='Repere_B6_Plaque'][0]
o,e=pl.get_actor_bounds(False)
print('LK plaque',pl.get_actor_location(),o,e)
bad=[]
for a in acts:
    if a==pl:continue
    ao,ae=a.get_actor_bounds(False)
    # petit objet proche du mur de la plaque
    if max(ae.x,ae.y,ae.z)>80 or max(ae.y,ae.z)<1 or abs(ao.x-o.x)>40:continue
    if abs(ao.y-o.y)<ae.y+e.y:
        print('LK voisin',a.get_actor_label(),ao,ae)
        if abs(ao.z-o.z)<ae.z+e.z:bad.append(a.get_actor_label())
ok=abs(pl.get_actor_location().z-230)<1 and not bad
print('LK PASS' if ok else 'LK FAIL',bad)
u.SystemLibrary.quit_editor()
