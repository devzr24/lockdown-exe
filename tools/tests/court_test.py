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
r = [hit(start, (200, -220, 94)), hit((200, -220, 94), (200, 350, 94))]
print('LK depart', start, 'trajet', r)
block = [hit(start, (-600, s.y, 94)), hit(start, (1300, s.y, 94)), hit(start, (s.x, -1500, 94))]
print('LK limites', block)
print('LK PASS' if r == [None, None] and all(block) else 'LK FAIL')
u.SystemLibrary.quit_editor()
