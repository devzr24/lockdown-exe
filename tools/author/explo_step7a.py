import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
MSG='Fouillez les zones : batteries au sol, panneau du sas en B3. G1 est en B3, G2 en B5.'
# ---- 1. BeginShift : pas de verrou d'office en mode exploration, message adapte
g=graph(gm,'BeginShift')
sd=next(n for n in g.list_all_nodes() if n.get_node_title()=='SetDoorLocked')
br=inp(sd,'execute').list_connected_pins()[0].get_owning_node();assert br.get_node_title()=='Branch'
cond=inp(br,'Condition')
if not any(p.get_owning_node().get_node_title()=='AND Boolean' for p in cond.list_connected_pins()):
    old=cond.list_connected_pins()[0];cond.break_pin_links()
    put(br,'Condition',both(g,old,not_(g,gval(g,'ExploMode'))))
    nxt=out(br,'else').list_connected_pins()[0];out(br,'else').break_pin_links()
    eb=branch(g,gval(g,'ExploMode'));link(out(br,'else'),inp(eb,'execute'))
    m=ss(g,'RadioMessage',MSG);link(out(eb,'then'),inp(m,'execute'));link(out(m,'then'),nxt);link(out(eb,'else'),nxt)
    print('LK BeginShift patch')
# ---- 2. PollRadio : pas d'appel radio en mode exploration
g=graph(gm,'PollRadio');e=entry(g)
if not any(n.get_node_title()=='Get ExploMode' for n in g.list_all_nodes()):
    first=e.find_then_pin().list_connected_pins()[0];e.find_then_pin().break_pin_links()
    b=branch(g,gval(g,'ExploMode'));link(e.find_then_pin(),inp(b,'execute'));link(out(b,'else'),first);print('LK PollRadio garde')
save(gm);assert B.compile_blueprint(gm);save(gm)
# ---- 3. niveau : retrait des reperes de l'ancien parcours
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
assert ls.load_level('/Game/Maps/L_Night1_3D')
n=0
for a in list(ea.get_all_level_actors()):
    l=a.get_actor_label()
    if l.startswith('Guide_'):ea.destroy_actor(a);n+=1
    elif l=='AideMurale':
        a.get_components_by_class(u.TextRenderComponent)[0].set_editor_property('text','ZQSD : marcher · E : levier, batterie, panneau, ordre\nTab : écrire au terminal · Entrée : commencer')
print('LK reperes retires',n)
ls.save_current_level();print('LK step7a OK')
u.SystemLibrary.quit_editor()
