import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
# RequestLocalSend n'existe qu'en exploration : retire la phrase radio qui double le bandeau
g=graph(gm,'RequestLocalSend');n=0
for nd in g.list_all_nodes():
    p=next((q for q in nd.list_input_pins() if str(q.get_pin_name())=='RadioMessage'),None)
    if p is not None and 'Sas B4 ferm' in str(p.get_pin_value()):
        p.set_pin_value('');n+=1
print('LK vidées',n);assert n==2
assert B.compile_blueprint(gm);save(gm);print('LK step10d OK');u.SystemLibrary.quit_editor()
