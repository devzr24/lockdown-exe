import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
# GM.UpdateArrived : en Exploration, le sous-titre radio donne l'etat des sauvetages au lieu de repeter la confirmation
g=graph(gm,'UpdateArrived')
if any(n.get_node_title()=='Set RadioMessage' for n in g.list_all_nodes()):
    print('LK deja la')
else:
    notif=next(n for n in g.list_all_nodes() if n.get_node_title()=='NotifyStateChanged')
    cnt=sv(g,'ArrivedCount')
    some=strcall(g,'Concat_StrStr',A=strcall(g,'Conv_IntToString',InInt=cnt),B=' sur 5 en sécurité. L’autre groupe attend votre ordre.')
    msg=calc(g,'SelectString',A='Les cinq survivants sont en sécurité.',B=some,bPickA=calc(g,'GreaterEqual_IntInt',A=cnt,B='5'))
    m=calc(g,'SelectString',A=msg,B=sv(g,'RadioMessage'),bPickA=gval(g,'ExploMode'))
    before(g,notif,[ss(g,'RadioMessage',m)])
assert B.compile_blueprint(gm);save(gm);print('LK step17d OK')
u.SystemLibrary.quit_editor()
