# Crédits CC BY du prologue, du couloir et des civils (spec 23) : panneaux Crédits du menu et du bilan. Police 12 pour tenir dans le panneau.
import os, sys
sys.path.insert(0, os.environ['LOCK_AUTHOR'])
from menu25 import *
for name in ('WBP_MainMenu', 'WBP_End'):
    T = Tree(name)
    t = T.get('CreditsText')
    T.style(t, 12, INK, wrap=True)
    t.set_text(CREDITS_PANEL)
    if name == 'WBP_End':
        g = graph(T.w, 'Refresh')
        n = next(x for x in g.list_all_nodes() if x.get_name() == 'K2Node_CallFunction_36')
        val(n, 'InText', CREDITS_PANEL)
    T.save()
    print('LK credit', name, all(k in str(t.get_text()) for k in ('Jagobo', 'abhayexe', '00amza', 'White Noise')))
print('LK PASS seq_step16')
u.SystemLibrary.quit_editor()
