import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
for b in (gs,gm):
    d=u.get_default_object(b.generated_class());print('LK ##',b.get_name())
    names=[x for x in dir(d) if not x.startswith('_')]
    print('LK',' '.join(names))
    for n in names:
        try:
            v=d.get_editor_property(n);print('LK P',n,repr(v)[:70])
        except Exception:pass
u.SystemLibrary.quit_editor()
