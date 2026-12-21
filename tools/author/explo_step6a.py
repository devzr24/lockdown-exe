import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
# Intro : regles du mode exploration (idempotent)
w=u.load_asset('/Game/UI/WBP_Intro');tree=u.find_object(w,'WidgetTree')
new={'Sub':'Sauvez G1 (2 personnes) et G2 (3) en les envoyant vers B4 avant l’aube.',
'Head0':'1  ·  EXPLORER ET RECHARGER','Body0':'Fouillez les zones : une batterie au sol (E) recharge votre énergie. Vous partez avec 20 sur 100.',
'Head1':'2  ·  REMETTRE LE SAS EN SERVICE','Body1':'Au panneau de B3 : E alimente le sas (−30 d’énergie) ou lance la commande manuelle (20 s, gratuite, restez en B3).',
'Head2':'3  ·  ENVOYER LES SURVIVANTS','Body2':'G1 est en B3, G2 en B5. Sas en service, visez leur panneau et pressez E. Levier : E verrouille une porte (10). Marche : ZQSD.'}
for n,t in new.items():
    x=u.find_object(tree,n);x.set_editor_property('text',t);print('LK set',n)
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Intro');print('LK intro saved')
u.SystemLibrary.quit_editor()
