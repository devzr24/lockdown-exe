# Le gabarit du joueur passe-t-il du départ à B1, et la clôture l'arrête-t-elle ? Lecture seule.
import unreal as u
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
world = u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
pawn = [a for a in actors.get_all_level_actors() if a.get_actor_label() == 'Joueur'][0]


def hit(a, b):
    h = u.SystemLibrary.capsule_trace_single(world, u.Vector(*a), u.Vector(*b), 42, 88, u.TraceTypeQuery.TRACE_TYPE_QUERY1,
                                             False, [pawn], u.DrawDebugTrace.NONE, True)
    if not h:
        return None
    t = h.to_tuple()
    return t[9].get_actor_label() if t[9] else '?'


s = pawn.get_actor_location()
start = (s.x, s.y, 94)
YF = -1322     # façade ; porte x 221..339, couloir, puis ouverture d'origine de B1 x 110..290
P = [start, (280, YF - 110, 94), (280, YF + 130, 94), (245, -900, 94), (200, -600, 94), (200, -60, 94), (200, 350, 94)]
r = [hit(a, b) for a, b in zip(P, P[1:])]
print('LK depart', start, 'trajet', r)
block = [hit(start, (-600, s.y, 94)), hit(start, (1500, s.y, 94)), hit((100, s.y, 94), (100, -2600, 94)), hit((420, -2300, 94), (1300, -2300, 94)), hit((420, -2300, 94), (-600, -2300, 94))]
portail = hit(start, (420, -2400, 94))
print('LK limites', block, 'portail', portail)
r.append(portail)
print('LK PASS' if not any(r) and all(block) else 'LK FAIL')
u.SystemLibrary.quit_editor()
