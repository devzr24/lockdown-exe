import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp)
for n in g.list_all_nodes():
    t=str(n.get_node_title())
    if t in ('PressPointerKey','ReleasePointerKey'):
        p=inp(n,'Key');print('LK before',t,'-')
        assert p.set_pin_value('(KeyName=LeftMouseButton)')
save(fp)
# verifier que la valeur est une cle valide
k=u.Key();k.import_text('(KeyName=LeftMouseButton)');print('LK keytext',k.export_text(),u.InputLibrary.key_is_valid(k) if hasattr(u,'InputLibrary') else '')
u.SystemLibrary.quit_editor()
