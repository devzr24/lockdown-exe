# GM.UpdateArrived : objectif, zone du plan et message radio justes quand un groupe est perdu (Exploration). Textes seulement, aucune regle ne change. A lancer sur une copie. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from radio import strcall
S_='/Game/Data/S_Group.S_Group'
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
def parts2(g,var):
    b=paste(g,'BreakStruct','StructType="'+S_+'"');put(b,'S_Group',sv(g,var))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def origin(n,p):
    q=inp(n,p).list_connected_pins()[0];return src(q.get_owning_node(),str(q.get_pin_name()))
def swap(n,p,v):inp(n,p).break_pin_links();put(n,p,v)
g=graph(gm,'UpdateArrived');N=list(g.list_all_nodes())
assert not any('est perdu' in str(p.get_pin_value()) for n in N for p in n.list_input_pins()),'deja applique'
V={'G1':'Group','G2':'SecondGroup'};D={k:parts2(g,v)['Status'] for k,v in V.items()}
st=lambda k,i:calc(g,'EqualEqual_ByteByte',A=D[k],B=str(i))
explo=lambda c:both(g,gval(g,'ExploMode'),c)
fini={k:explo(both(g,st(k,2),st(o,3))) for k,o in (('G1','G2'),('G2','G1'))}                            # k perdu, l'autre arrive
reste={k:explo(both(g,both(g,st(k,2),st(o,0)),sv(g,'ExitPowered'))) for k,o in (('G1','G2'),('G2','G1'))}   # k perdu, l'autre attend, sas en service
# objectif
t=by(g,'Set ObjectiveText');conv=origin(t,'ObjectiveText')[0];s=origin(conv,'InString')
for k,o,z in (('G1','G2','B5'),('G2','G1','B3')):
    s=calc(g,'SelectString',A='%s est perdu. Envoyez %s : il attend en %s.'%(k,o,z),B=s,bPickA=reste[k])
    s=calc(g,'SelectString',A='%s est perdu. Plus personne à envoyer : attendez l’aube.'%k,B=s,bPickA=fini[k])
swap(conv,'InString',s)
# zone du plan
t=by(g,'Set ObjectiveZoneId');z=origin(t,'ObjectiveZoneId')
for k,n in (('G1','5'),('G2','3')):
    z=calc(g,'SelectInt',A=n,B=z,bPickA=reste[k]);z=calc(g,'SelectInt',A='0',B=z,bPickA=fini[k])
swap(t,'ObjectiveZoneId',z)
# message radio
sel=[(n,p) for n in N for p in n.list_input_pins() if 'attend votre ordre' in str(p.get_pin_value())];assert len(sel)==1,sel
n,p=sel[0];b=' sur 5 en sécurité. L’autre groupe attend votre ordre.'
for k in V:b=calc(g,'SelectString',A=' sur 5 en sécurité. Contact perdu avec %s.'%k,B=b,bPickA=st(k,2))
put(n,str(p.get_pin_name()),b)
layout(g,entry(g));assert B.compile_blueprint(gm);save(gm);print('LK PASS perte_step1');u.SystemLibrary.quit_editor()
