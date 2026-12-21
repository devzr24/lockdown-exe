import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
g=graph(gm,'RequestLocalSend')
MAP={'Le sas B4 est fermé. Remets-le en service, puis reviens.':'Redonnez l’ordre après avoir alimenté le sas.',
'G1 · En route vers le sas.':'G1 évacué.','G2 · En route vers le sas.':'G2 évacué.'}
n=0
for node in g.list_all_nodes():
    if node.get_node_title()=='Set HintText':
        p=inp(node,'HintText');v=str(p.get_pin_value())
        if v in MAP:val(node,'HintText',MAP[v]);n+=1;print('LK',v,'->',MAP[v])
print('LK remplaces',n);assert n==4
save(gm);assert B.compile_blueprint(gm);save(gm);print('LK step8a OK')
u.SystemLibrary.quit_editor()
