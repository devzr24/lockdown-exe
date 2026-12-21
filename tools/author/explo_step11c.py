import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# Textes de la platine manuelle : maintien
b=u.load_asset('/Game/Blueprints/BP_ExitPanel')
g=graph(b,'Refresh');n=0
for nd in g.list_all_nodes():
    for p in nd.list_input_pins():
        v=str(p.get_pin_value())
        if v=='E : ANNULER':p.set_pin_value('RELÂCHER : ANNULER');n+=1
        elif v=='E : ':p.set_pin_value('MAINTENIR E : ');n+=1
print('LK textes',n);assert n==2
assert B.compile_blueprint(b);save(b);print('LK step11c OK');u.SystemLibrary.quit_editor()
