# Plan de l'aile, etape 1 : GS.ObjectiveZoneId (0 = pas de cible) publie par GM.SetPhase et GM.UpdateArrived, aux memes endroits et conditions que ObjectiveText. A lancer sur une copie.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
if 'ObjectiveZoneId' not in map(str,B.list_member_variable_names(gs)):
    assert graph(gs).add_member_variable('ObjectiveZoneId',Bt('int'),'0');assert B.compile_blueprint(gs);save(gs)
def origin(n,p):q=inp(n,p).list_connected_pins()[0];return src(q.get_owning_node(),str(q.get_pin_name()))
def nxt(n):return n.find_then_pin().list_connected_pins()[0].get_owning_node()
def titles(g):return [n.get_node_title() for n in g.list_all_nodes()]
g=graph(gm,'SetPhase')
if 'Set ObjectiveZoneId' not in titles(g):
    t=by(g,'Set ObjectiveText');pick=both(g,gval(g,'ExploMode'),calc(g,'EqualEqual_ByteByte',A=src(entry(g),'NewPhase'),B='1'))
    before(g,nxt(t),[ss(g,'ObjectiveZoneId',calc(g,'SelectInt',A='3',B='0',bPickA=pick))]);layout(g,entry(g))
g=graph(gm,'UpdateArrived')
if 'Set ObjectiveZoneId' not in titles(g):
    sel={str(inp(n,'A').get_pin_value())[:10]:n for n in g.list_all_nodes() if n.get_node_title()=='SelectString' and str(inp(n,'A').get_pin_value()).startswith('Envoyez')}
    assert set(sel)=={'Envoyez G1','Envoyez G2'},sel
    z=calc(g,'SelectInt',A='3',B=sv(g,'ObjectiveZoneId'),bPickA=origin(sel['Envoyez G1'],'bPickA'));z=calc(g,'SelectInt',A='5',B=z,bPickA=origin(sel['Envoyez G2'],'bPickA'))
    before(g,nxt(by(g,'Set ObjectiveText')),[ss(g,'ObjectiveZoneId',z)]);layout(g,entry(g))
assert B.compile_blueprint(gm);save(gm);print('LK PASS plan_step1');u.SystemLibrary.quit_editor()
