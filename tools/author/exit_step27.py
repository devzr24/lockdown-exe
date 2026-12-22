# Crédit CC BY obligatoire de l'auvent (spec 22) : panneaux Crédits du menu et du bilan.
import os, sys
sys.path.insert(0, os.environ['LOCK_AUTHOR'])
from menu25 import *
for name in ('WBP_MainMenu', 'WBP_End'):
    T = Tree(name)
    t = T.get('CreditsText')
    t.set_text(CREDITS_PANEL)
    if name == 'WBP_End':
        g = graph(T.w, 'Refresh')
        n = next(x for x in g.list_all_nodes() if x.get_name() == 'K2Node_CallFunction_36')
        val(n, 'InText', CREDITS_PANEL)
    T.save()
    print('LK credit', name, 'reisskerr' in str(t.get_text()))
u.SystemLibrary.quit_editor()
