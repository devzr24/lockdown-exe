# Course, etape 4 : ouvrir la pause met fin a la demande de course (la touche relachee pendant la pause n'arrive jamais au jeu). A lancer sur une copie, apres run_step1. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
g=graph(pc,'OpenPause');assert not any(n.get_node_title()=='SetRunWanted' for n in g.list_all_nodes()),'deja applique'
n=next(n for n in g.list_all_nodes() if n.get_node_title().replace(' ','')=='SetGamePaused');r=getter(g,gm);k=call(g,yfunc(gm,'SetRunWanted'));put(k,'self',src(r,'ReturnValue'));val(k,'Wanted','false');val(k,'Sticky','false')
before(g,n,[r,k]);layout(g,entry(g));assert B.compile_blueprint(pc);save(pc);print('LK PASS run_step4');u.SystemLibrary.quit_editor()
