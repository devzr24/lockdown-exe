# BP_ExitPanel : pupitre en tole, plus d'ecran noir.
import unreal as u
b=u.load_asset('/Game/Blueprints/BP_ExitPanel');V=u.Vector
ss=u.get_engine_subsystem(u.SubobjectDataSubsystem);L=u.SubobjectDataBlueprintFunctionLibrary;C={}
for h in ss.k2_gather_subobject_data_for_blueprint(b):
    d=ss.k2_find_subobject_data_from_handle(h);o=L.get_object(d)
    if o:C[str(L.get_variable_name(d))]=o
print('LK',sorted(C))
def s(n,**k):
    for p,v in k.items():C[n].set_editor_property(p,v)
# boitier et ecran retires : la tole, le bouton et le levier sont des acteurs de la carte (exit_step3). Ici : textes a l'encre, voyant, zone de visee.
for n in ['P%d'%i for i in range(6)]+['Plate']:s(n,visible=False,hidden_in_game=True)
ink=u.load_asset('/Game/LOCKDOWN/Environment/Exterior/Signs/M_ExtPlaqueTexteNet');assert ink
s('Label',relative_location=V(17,-6.4,8),world_size=10.5,text_material=ink,vertical_alignment=u.VerticalTextAligment.EVRTA_TEXT_CENTER)
s('Cmd',relative_location=V(17,-6.4,-16),world_size=5.4,text_material=ink,vertical_alignment=u.VerticalTextAligment.EVRTA_TEXT_CENTER)
s('Hit',box_extent=V(60,10,28),relative_location=V(0,-4,0))
s('Voyant',relative_location=V(-38,-16,19),intensity=25.0,attenuation_radius=70.0)
assert u.BlueprintEditorLibrary.compile_blueprint(b) is not False
assert u.EditorAssetLibrary.save_loaded_asset(b,False);print('LK PASS aff_step1');u.SystemLibrary.quit_editor()
