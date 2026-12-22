# Trajet B3 -> sas -> B4 -> passage -> cour de service, à pied en PIE (add_movement_input). Lecture seule.
# S=explo : sas hors tension, puis RestoreExit. S=night1 : fermé, ouverture de 45 s, puis levier (RequestDoorToggle).
import unreal as u, time, os, traceback
S = os.environ.get('S', 'explo')
gmc = u.load_class(None, '/Game/Blueprints/GM_Lockdown.GM_Lockdown_C')
ROW0 = u.get_default_object(gmc).get_editor_property('BalanceRow')
u.get_default_object(gmc).set_editor_property('BalanceRow', 'Night1_Explo' if S == 'explo' else 'Night1')
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
ed = u.get_editor_subsystem(u.UnrealEditorSubsystem)
assert level.load_level('/Game/Maps/L_Night1_3D')
level.editor_request_begin_play()
start, st = time.monotonic(), {}


def end():
    u.get_default_object(gmc).set_editor_property('BalanceRow', ROW0)
    level.editor_request_end_play()
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)
    u.SystemLibrary.quit_editor()


def run(world, gm, gs):
    P = gs.get_editor_property
    now = lambda: u.GameplayStatics.get_time_seconds(world)
    gm.call_method('BeginShift', (False,))
    yield 8
    pawn = u.GameplayStatics.get_player_controller(world, 0).get_controlled_pawn()
    zs = []

    def walk(x, y, limit):
        """Marche vers (x, y) ; rend vrai si on arrive à moins de 30 cm avant `limit` secondes de jeu."""
        t0 = now()
        while now() - t0 < limit:
            p = pawn.get_actor_location()
            zs.append(p.z)
            d = u.Vector(x - p.x, y - p.y, 0)
            if d.length() < 30:
                return True
            pawn.add_movement_input(u.MathLibrary.normal(d), 1.0)
            yield 0
        return False

    def where():
        p = pawn.get_actor_location()
        return round(p.x), round(p.y), round(p.z)

    def put(x, y):
        pawn.set_actor_location(u.Vector(x, y, 92), False, False)
    put(3000, 900)
    yield 20
    print('LK', S, 'sas verrouille au depart', P('ExitDoorLocked'), 'zone', P('PlayerZoneId'))
    if not P('ExitDoorLocked'):
        print('LK fermeture', gm.call_method('RequestDoorToggle', ('b3 b4', 0)))
        yield 40
    assert P('ExitDoorLocked')
    ok = yield from walk(3000, 1500, 4)
    print('LK sas ferme : arret en', where())
    assert not ok and where()[1] < 1200, 'le sas ferme ne bloque pas'
    put(3000, 900)
    yield 5
    if S == 'explo':
        gm.call_method('RequestPickup', ('B2_Armoire', 25.0))
        yield 3
        gm.call_method('RestoreExit', ())
    else:
        u.GameplayStatics.set_global_time_dilation(world, 10)   # Nuit 1 : le sas s'ouvre seul à ExitOpenSeconds (45 s)
        t0 = now()
        while P('ExitDoorLocked') and now() - t0 < 70:
            yield 2
        u.GameplayStatics.set_global_time_dilation(world, 1)
        print('LK ouverture normale apres', round(now() - t0), 's')
    yield 60
    assert not P('ExitDoorLocked')
    zs.clear()
    t0 = now()
    for n, x, y in (('B4', 3000, 1500), ('avant seuil', 2901, 2250), ('seuil', 2901, 2470), ('auvent', 2901, 2800), ('entree cour', 2901, 3150), ('cour', 2901, 3500)):
        ok = yield from walk(x, y, 12)
        print('LK', n, ok, where(), 'zone', P('PlayerZoneId'))
        assert ok, n
    print('LK duree', round(now() - t0, 1), 's, z', round(min(zs), 1), round(max(zs), 1))
    assert max(zs) - min(zs) < 6, 'marche ou saut'
    for n, x, y in (('ouest', 1900, 3500), ('est', 3900, 3500), ('nord', 2450, 4300), ('sud ouest', 2450, 2700), ('sud est', 3350, 2700)):
        put(2600 if x < 2900 else 3200, 3500)
        yield 5
        ok = yield from walk(x, y, 8)
        w = where()
        print('LK limite', n, w)
        assert not ok and 2290 < w[0] < 3510 and 3050 < w[1] < 3910, n
    put(2901, 3500)
    yield 5
    for n, x, y in (('auvent', 2901, 2700), ('seuil', 2901, 2250), ('B4', 3000, 1500), ('B3', 3000, 900)):
        ok = yield from walk(x, y, 12)
        assert ok, 'retour ' + n
    print('LK retour', where(), 'zone', P('PlayerZoneId'))
    assert P('PlayerZoneId') == 3
    if S == 'night1':
        gm.call_method('RequestDoorToggle', ('b3 b4', 0))
        yield 60
        ok = yield from walk(3000, 1500, 4)
        print('LK reverrouille', P('ExitDoorLocked'), 'arret en', where())
        assert P('ExitDoorLocked') and not ok and where()[1] < 1200
    print('LK PASS exit_walk', S)


def check():
    if time.monotonic() - start > 170:
        raise RuntimeError('timeout')
    world = ed.get_game_world()
    if not world:
        return
    gm, gs = u.GameplayStatics.get_game_mode(world), u.GameplayStatics.get_game_state(world)
    if not gm or not gs or not gs.get_editor_property('Ready'):
        return
    if 'gen' not in st:
        st.update(gen=run(world, gm, gs), wait=30)
    if st['wait'] > 0:
        st['wait'] -= 1
        return
    try:
        st['wait'] = next(st['gen'])
    except StopIteration:
        end()


def tick(dt):
    try:
        check()
    except Exception:
        print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
        end()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
