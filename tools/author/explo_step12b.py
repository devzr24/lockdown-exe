import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
# GM : HideWall — masque l'ecran mural et son aide (acteurs etiquetes MurEcran / MurAide) ; appelee seulement en ExploMode
if not B.find_graph(gm,'HideWall'):func(gm,'HideWall')
save(gm)
g,e=fresh('HideWall')
prev=e
for tag in ['MurEcran','MurAide']:
    a=call(g,'/Script/Engine.GameplayStatics:GetAllActorsWithTag');val(a,'Tag',tag)
    el=call(g,'/Script/Engine.KismetArrayLibrary:Array_Get');wire(a,'OutActors',el,'TargetArray');val(el,'Index','0')
    h=call(g,'/Script/Engine.Actor:SetActorHiddenInGame');put(h,'self',src(el,'Item'));val(h,'bNewHidden','true')
    c=call(g,'/Script/Engine.Actor:SetActorEnableCollision');put(c,'self',src(el,'Item'));val(c,'bNewActorEnableCollision','false')
    prev=go(g,prev,[a,h,c])
layout(g,e)
assert B.compile_blueprint(gm);save(gm);print('LK step12b OK')
u.SystemLibrary.quit_editor()
