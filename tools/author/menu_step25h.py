# Retouches apres essai en paquet : glyphes fleches absents de Share Tech Mono ; « Oui / Non » centre en hauteur
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
for name,text in (('WBP_MainMenu','Flèches  Naviguer      Entrée  Valider'),('WBP_End','Flèches  Naviguer      Entrée  Valider')):
    T=Tree(name);t=T.get('FooterLeft');t.set_text(text);T.save();print('LK footer',name)
for name in ('WBP_MainMenu','WBP_Pause'):
    T=Tree(name)
    for n in ('OptionsState','OptionsButtonLabel'):T.get(n).slot.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER)
    T.save();print('LK align',name)
u.SystemLibrary.quit_editor()
