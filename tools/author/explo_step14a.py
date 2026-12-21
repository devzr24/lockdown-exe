import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# BP_Pickup : la batterie passe du cylindre au boitier du cahier (28 x 18 x 18 cm, poignee, deux bornes, voyant vert).
# Axes : pivot au centre de l'empreinte, Z=0 sur le support ; +X vers la face avant (voyant). Unites en cm ; le cube de base mesure 100 cm.
b=u.load_asset('/Game/Blueprints/BP_Pickup');c=Ctx(b)
CUBE=u.load_asset('/Engine/BasicShapes/Cube');CYL=u.load_asset('/Engine/BasicShapes/Cylinder')
M=lambda p:u.load_asset(p)
GRAY=M('/Game/LOCKDOWN/Materials/M_Gray');RED=M('/Game/LOCKDOWN/Materials/M_LampRed');GREEN=M('/Game/LOCKDOWN/Materials/M_LampGreen')
BLACK=M('/Game/LOCKDOWN/Environment/Megakit/Props/M_Black')
for mt in (GRAY,RED,GREEN,BLACK):assert mt
def part(name,mesh,loc,scale,mat,rot=None):
    k=c.comp(u.StaticMeshComponent,name)
    k.set_editor_property('static_mesh',mesh);k.set_editor_property('relative_location',V(*loc));k.set_editor_property('relative_scale3d',V(*scale))
    if rot:k.set_editor_property('relative_rotation',u.Rotator(*rot))
    k.set_material(0,mat);k.set_collision_profile_name('NoCollision');k.set_editor_property('cast_shadow',True);return k
# corps : profondeur X 18, largeur Y 28, hauteur Z 18 ; sol a Z=0
hs=ss_.k2_gather_subobject_data_for_blueprint(b)
bodyc=None
for h in hs:
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    if o and o.get_name().startswith('Body') and isinstance(o,u.StaticMeshComponent):bodyc=o
assert bodyc,'composant Body introuvable'
bodyc.set_editor_property('static_mesh',CUBE);bodyc.set_editor_property('relative_scale3d',V(0.18,0.28,0.18));bodyc.set_editor_property('relative_location',V(0,0,9));bodyc.set_material(0,GRAY)
# poignee : deux montants de 3 cm de jour et une barre de 12 cm de large, hauteur totale 22 cm
part('HandlePostL',CUBE,(0,-5.5,19.5),(0.015,0.015,0.03),BLACK)
part('HandlePostR',CUBE,(0,5.5,19.5),(0.015,0.015,0.03),BLACK)
part('HandleBar',CUBE,(0,0,21.5),(0.02,0.12,0.015),BLACK)
# bornes basses : rouge sourde et metal sombre, sur le dessus cote avant
part('TerminalRed',CYL,(5.5,-9,19.5),(0.03,0.03,0.03),RED)
part('TerminalMetal',CYL,(5.5,9,19.5),(0.03,0.03,0.03),BLACK)
# voyant vert : pastille de 1 cm sur la face avant, coin haut pres de la poignee (X = +9 = face avant)
part('LedGreen',CYL,(9.3,5,15.5),(0.01,0.01,0.004),GREEN,rot=(0,90,0))
assert B.compile_blueprint(b);save(b);print('LK step14a OK')
u.SystemLibrary.quit_editor()
