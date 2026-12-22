# WBP_End.Refresh : textes d'issue fondes sur les arrivees a B4, aube fondee sur le temps ecoule.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
wb=u.load_asset('/Game/UI/WBP_End');g=graph(wb,'Refresh')
N={n.get_name():n for n in g.list_all_nodes()}
def cf(i):return N['K2Node_CallFunction_%d'%i]
def op(i):return N['K2Node_PromotableOperator_%d'%i]
R=lambda n:src(n,'ReturnValue')
def fed(n,p):return inp(n,p).list_connected_pins()[0].get_owning_node().get_name()
if any(n.get_node_title()=='Get NightStart' for n in g.list_all_nodes()):
    print('LK deja la');u.SystemLibrary.quit_editor();sys.exit()
# reperes attendus (graphe de l'etape 25)
assert inp(cf(44),'A').get_pin_value().startswith('Évacuation · les 5') and fed(cf(44),'B')==cf(45).get_name()
assert inp(cf(47),'A').get_pin_value().startswith('Les cinq survivants') and fed(cf(47),'B')==cf(48).get_name()
assert inp(cf(9),'A').get_pin_value()=='Aube atteinte : oui' and fed(cf(9),'bPickA')==op(5).get_name()
def reput(n,p,s):inp(n,p).break_pin_links();put(n,p,s)
evac=R(op(12));total=R(op(3));alive=R(op(6));none=R(op(14))
# 1. Aube : temps ecoule reel (Dawn remet Remaining a 0 meme avant l'aube)
gmn=getter(g,gm);before(g,cf(11),[gmn]);GM_=R(gmn)
el=calc(g,'Subtract_DoubleDouble',A=clock(g),B=of(g,gm,'NightStart',GM_))
late=calc(g,'GreaterEqual_DoubleDouble',A=el,B=calc(g,'Subtract_DoubleDouble',A=of(g,gm,'NightLengthSeconds',GM_),B='0.5'))
reput(cf(9),'bPickA',calc(g,'BooleanAND',A=R(op(5)),B=late))
# 2. Resultat : nombre arrive a B4 ; « Defaite » garde le texte du GameMode
some=S(g,i2s(g,evac),' survivants sur ',i2s(g,total),' ont rejoint B4')
oc=calc(g,'SelectString',A='Aucun survivant n’a rejoint B4',B=some,bPickA=none)
reput(cf(44),'B',calc(g,'SelectString',A=oc,B=R(cf(45)),bPickA=alive))
# 3. Epilogue : seulement sans choix de fin particulier (serveur sauve, B6 sacrifie)
plain=calc(g,'BooleanAND',A=alive,B=calc(g,'Not_PreBool',A=calc(g,'BooleanOR',A=R(op(7)),B=R(op(8)))))
ep=calc(g,'SelectString',A='La nuit est terminée et personne n’est arrivé au sas de B4. Au prochain essai, envoyez G1 et G2 vers B4 dès que la sortie est ouverte.',
 B='La relève prend en charge les survivants arrivés à B4. Vous conservez le serveur et son journal. L’aile reste isolée pour l’enquête.',bPickA=none)
reput(cf(47),'B',calc(g,'SelectString',A=ep,B=R(cf(48)),bPickA=plain))
assert B.compile_blueprint(wb);save(wb);print('LK step26a OK')
u.SystemLibrary.quit_editor()
