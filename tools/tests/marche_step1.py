# L_Night1_3D : depart du prologue avance sur le meme sentier (pathgeo.DEPART). Deplace Pro_Depart, Pro_Limite_Depart et la plaque ; rien d'autre. Rejouable. A lancer sur une copie.
import unreal as u,os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.environ['LOCK_AUTHOR']+'/../tests')
import pathgeo as pg
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git') or os.environ.get('ESSAI')=='1','copie du projet seulement'
L=u.get_editor_subsystem(u.LevelEditorSubsystem);assert L.load_level('/Game/Maps/L_Night1_3D')
A={a.get_actor_label():a for a in u.get_editor_subsystem(u.EditorActorSubsystem).get_all_level_actors()}
i=pg.DEPART;x,y=pg.S[i];c=pg.cap(i);r=math.radians(c)
A['Pro_Depart'].set_actor_location_and_rotation(u.Vector(x,y,92),u.Rotator(pitch=0,yaw=c,roll=0),False,False)
A['Pro_Limite_Depart'].set_actor_location_and_rotation(u.Vector(x-310*math.cos(r),y-310*math.sin(r),200),u.Rotator(pitch=0,yaw=c-90,roll=0),False,False)
# plaque : au bord du sentier, 9 m plus loin, tournee vers le depart. Le groupe garde sa forme.
L_=next(j for j in range(i,len(pg.S)) if pg.length(pg.S[i:j+1])>=900);t=math.radians(pg.cap(L_));cote=float(os.environ.get('COTE','-1'))
px,py=pg.S[L_][0]-math.sin(t)*cote*270,pg.S[L_][1]+math.cos(t)*cote*270
G=[a for n,a in A.items() if n.startswith(('Pro_Plaque_Sentier','Pro_Plaque_Pied_'))];print('LK plaque',sorted(a.get_actor_label() for a in G))
f=next(a for n,a in A.items() if n=='Pro_Plaque_Pied_1').get_actor_location();e=A['Pro_Plaque_Pied_-1'].get_actor_location();ox,oy=(f.x+e.x)/2,(f.y+e.y)/2
anc=math.degrees(math.atan2(f.y-e.y,f.x-e.x));neuf=math.degrees(math.atan2(py-y,px-x))-90;d=neuf-anc;q=math.radians(d)
for a in G:
    p=a.get_actor_location();dx,dy=p.x-ox,p.y-oy;o=a.get_actor_rotation()
    a.set_actor_location_and_rotation(u.Vector(px+dx*math.cos(q)-dy*math.sin(q),py+dx*math.sin(q)+dy*math.cos(q),p.z),u.MathLibrary.compose_rotators(o,u.Rotator(pitch=0,yaw=d,roll=0)),False,False)
print('LK depart',round(x),round(y),round(c),'reste',round(pg.length(pg.S[i:])),'cm ; plaque',round(px),round(py))
assert L.save_current_level();print('LK PASS marche_step1');u.SystemLibrary.quit_editor()
