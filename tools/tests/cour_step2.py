# B4 : le compteur physique passe sur le mur clair du fond, face a l'entrée du sas, agrandi. Position lue par trace. Rejouable. A lancer sur une copie. La regle de comptage ne change pas.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D');S=u.get_editor_subsystem(u.EditorActorSubsystem);W=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world();X=float(os.environ.get('CX','3230'));Z=float(os.environ.get('CZ','262'));k=1.8
a={a.get_actor_label():a for a in S.get_all_level_actors()}['Compteur_B4'];Y=[]
for x in(X-65,X,X+65):
    h=u.SystemLibrary.line_trace_single(W,u.Vector(x,1500,Z-50),u.Vector(x,2400,Z-50),u.TraceTypeQuery.TRACE_TYPE_QUERY1,True,[a],u.DrawDebugTrace.NONE,True);t=h.to_tuple() if h else None;Y.append(t and t[4].y);print('LK mur',x,t and round(t[4].y),t and t[9] and t[9].get_actor_label())
for b in S.get_all_level_actors():
    o,e=b.get_actor_bounds(False)
    if b!=a and max(e.x,e.y)<500 and abs(o.x-X)<e.x+75 and 2050<o.y+e.y and o.y-e.y<2400 and o.z+e.z>150 and o.z-e.z<320:print('LK proche',b.get_actor_label(),[round(v) for v in o.to_tuple()],[round(v) for v in e.to_tuple()])
y=min(v for v in Y if v);a.set_actor_location_and_rotation(u.Vector(X,y-2-10*k*1.1,Z),u.Rotator(),False,False);a.set_actor_scale3d(u.Vector(k,k,k));print('LK compteur',a.get_actor_location(),[round(v) for v in a.get_actor_bounds(False)[1].to_tuple()])
assert L.save_current_level();print('LK PASS cour_step2');u.SystemLibrary.quit_editor()
