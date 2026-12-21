import unreal as u,os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import graph
o=open(os.path.join(os.environ['TEMP'],'obj21b.txt'),'w',encoding='utf-8')
for bp,gn in (('/Game/Blueprints/GM_Lockdown','SetPhase'),):
    g=graph(u.load_asset(bp),gn)
    for n in g.list_all_nodes():
        vals=[]
        for p in n.list_input_pins():
            try:
                v=p.get_pin_value()
                if v and len(v)>2:vals.append(str(p.get_pin_name())+'='+v)
            except Exception:pass
        o.write('%s | %s\n'%(n.get_node_title(),vals))
o.close();u.SystemLibrary.quit_editor()
