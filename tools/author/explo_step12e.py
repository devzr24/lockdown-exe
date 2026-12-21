import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM.HideWall : en plus du mur, cache l'ancienne plaque SORTIE · B2 et montre la plaque « B2 · COULOIR → » (Exploration seulement)
g=graph(gm,'HideWall')
assert not any(n.get_node_title()=='SetActorHiddenInGame' and False for n in g.list_all_nodes())
last=[n for n in g.list_all_nodes() if n.get_node_title()=='SetActorEnableCollision'][-1]
assert not out(last,'then').list_connected_pins()
prev=last
for tag,hide in [('SigB1B2','true'),('SigExplo','false')]:
    a=call(g,'/Script/Engine.GameplayStatics:GetAllActorsWithTag');val(a,'Tag',tag)
    el=call(g,'/Script/Engine.KismetArrayLibrary:Array_Get');wire(a,'OutActors',el,'TargetArray');val(el,'Index','0')
    h=call(g,'/Script/Engine.Actor:SetActorHiddenInGame');put(h,'self',src(el,'Item'));val(h,'bNewHidden',hide)
    prev=go(g,prev,[a,h])
layout(g,entry(g))
assert B.compile_blueprint(gm);save(gm);print('LK step12e OK')
u.SystemLibrary.quit_editor()
