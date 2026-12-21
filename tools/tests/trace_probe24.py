import unreal as u,os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import graph
o=open(os.path.join(os.environ['TEMP'],'trace24.txt'),'w',encoding='utf-8')
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp,'PointerPress')
for n in g.list_all_nodes():
    if n.get_node_title() in ('Line Trace By Channel','Get Camera','Get LeverReach','BreakHitResult','vector * vector','GetForwardVector'):
        o.write('NODE %s class %s\n'%(n.get_node_title(),n.get_class().get_name()))
        for p in n.list_all_pins():
            try:v=p.get_pin_value()
            except Exception:v='?'
            o.write('   %s | %s | val %r | linked %d\n'%(p.get_pin_name(),p.get_pin_type_display_string(),v,len(p.list_connected_pins())))
o.close();u.SystemLibrary.quit_editor()
