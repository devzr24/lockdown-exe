import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from rescue_rules import not_
b=u.load_asset('/Game/Blueprints/BP_ZoneLight')
g=graph(b,'Refresh')
sl=[n for n in g.list_all_nodes() if n.get_node_title()=='SetLightColor'][0]
lc=[n for n in g.list_all_nodes() if n.get_node_title()=='Lerp (LinearColor)'][0]
if not any(n.get_node_title().startswith('Select Color') or n.get_node_title()=='SelectColor' for n in g.list_all_nodes()):
    K='/Script/Engine.KismetMathLibrary:'
    ph=sv(g,'Phase')
    sc=call(g,K+'SelectColor');val(sc,'A','(R=1.0,G=0.82,B=0.55,A=1.0)')
    put(sc,'B',src(lc,'ReturnValue'))
    put(sc,'bPickA',calc(g,'EqualEqual_ByteByte',A=ph,B='3'))
    pin=inp(sl,'NewLightColor');pin.break_pin_links();link(out(sc,'ReturnValue'),pin)
    layout(g,entry(g))
assert B.compile_blueprint(b);save(b);print('LK d_dawn done')
u.SystemLibrary.quit_editor()
