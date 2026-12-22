# Éditeur gardé ouvert : exécute chaque fichier %TEMP%\lockdown_s4\live\*.cmd.py, puis le renomme en .done.
# Un fichier nommé stop.cmd.py ferme l'éditeur.
import unreal as u, os, glob, time, traceback
D = os.path.join(os.environ['TEMP'], 'lockdown_s4', 'live')
os.makedirs(D, exist_ok=True)
G = {'u': u, 'LIVE': True}
last = [time.monotonic()]
busy = [False]  # load_level et save font tourner Slate : pas de réentrée.


def tick(dt):
    if busy[0] or time.monotonic() - last[0] < 0.5:
        return
    busy[0] = True
    try:
        run_pending()
    finally:
        busy[0] = False


def run_pending():
    last[0] = time.monotonic()
    for f in sorted(glob.glob(os.path.join(D, '*.cmd.py'))):
        stop = os.path.basename(f) == 'stop.cmd.py'
        try:
            if not os.path.exists(f):
                continue
            code = open(f, encoding='utf-8').read()
            os.replace(f, f[:-7] + '.done.py')
            exec(compile(code, f, 'exec'), G)
            print('LK PASS', os.path.basename(f))
        except Exception:
            print('LK FAIL ' + traceback.format_exc().replace('\n', ' | '))
        if stop:
            u.unregister_slate_post_tick_callback(handle)
            u.EditorPythonScripting.set_keep_python_script_alive(False)
            u.SystemLibrary.quit_editor()


u.EditorPythonScripting.set_keep_python_script_alive(True)
handle = u.register_slate_post_tick_callback(tick)
print('LK LIVE pret')
