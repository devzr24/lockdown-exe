import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro');tree=u.find_object(w,'WidgetTree')
new={'Sub':'Sauvez G1 (2 personnes) et G2 (3) par B4 avant l’aube.',
'Head0':'1  ·  VERROUILLER UNE PORTE','Body0':'Visez un levier : E verrouille sa porte 20 s et coûte 10 d’énergie.',
'Head1':'2  ·  GUIDER LES SURVIVANTS','Body1':'Quand B4 s’ouvre (45 s), visez le talkie G1 ou G2 et pressez E : 3 d’énergie si le groupe accepte.',
'Head2':'3  ·  RÉPONDRE À LA RADIO','Body2':'Pendant un appel, répondez avec 1, 2 ou 3. Marche : ZQSD. L’écran mural se lit seulement.'}
for n,t in new.items():
    x=u.find_object(tree,n);x.set_editor_property('text',t);print('LK set',n,str(x.get_editor_property('text'))[:40])
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Intro');print('LK saved')
u.SystemLibrary.quit_editor()
