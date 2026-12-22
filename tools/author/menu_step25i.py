# Credit CC BY obligatoire de l'interphone de la cour (spec 20) : panneaux Credits du menu et du bilan
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
for name in ('WBP_MainMenu','WBP_End'):
    T=Tree(name);t=T.get('CreditsText');t.set_text(CREDITS_PANEL)
    if name=='WBP_End':
        # le bilan reecrit ce texte a l'ouverture (SetText du graphe)
        g=graph(T.w,'Refresh')
        n=next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_CallFunction_36');val(n,'InText',CREDITS_PANEL)
    T.save();print('LK credit',name,'Eltis' in str(t.get_text()))
u.SystemLibrary.quit_editor()
