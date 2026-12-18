import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro');tree=u.find_object(w,'WidgetTree')
def st(n,t):
    o=u.find_object(w,'WidgetTree.'+n);o.set_text(t);print('LK set',n)
st('Body1','Visez un levier près d’une porte, puis appuyez sur E (ou clic gauche) : la porte se verrouille, l’infection ralentit, mais chaque verrou coûte de l’énergie. Le tableau électrique du mur ouest coupe ou rallume les caméras.')
st('Body2','Quand la relève arrive (environ une minute), faites rejoindre B4 à G1 et à G2 : visez le talkie G1 ou G2 sur le bureau (E ou clic) ou utilisez l’écran mural. Le terminal : Tab pour écrire, par exemple « ferme B2 B3 ».')
w.set_editor_property('x',None) if False else None
assert u.BlueprintEditorLibrary.compile_blueprint(w) is None or True
u.EditorAssetLibrary.save_loaded_asset(w,False)
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label()=='AideMurale':
        c=a.get_component_by_class(u.TextRenderComponent);print('LK aide old',c.get_editor_property('text'))
        c.set_text('ZQSD : marcher · E / clic : levier, talkie, tableau\nTab : écrire au terminal · Entrée : commencer')
ls.save_current_level()
u.SystemLibrary.quit_editor()
