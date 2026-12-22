# Lampe torche, etape 3 : une ligne de plus a l'ecran Commandes (menu principal et pause). A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
for n in('WBP_MainMenu','WBP_Pause'):
    T=Tree(n);assert u.find_object(T.t,'CmdKey5') is None,'deja applique';L=T.get('CommandsLayer');x,y=(1280-590)/2,(720-430)/2
    k,v=COMMANDS[5];T.text(L,'CmdKey5',k,x+30,y+82+5*46,170,22,15,AMBER,anchor=(.5,.5));T.text(L,'CmdText5',v,x+210,y+82+5*46,350,22,15,INK,anchor=(.5,.5));T.save();print('LK',n)
print('LK PASS lampe_step3');u.SystemLibrary.quit_editor()
