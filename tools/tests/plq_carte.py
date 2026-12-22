# Plaques de L_Night1_3D : etiquettes des acteurs poses alignees sur leur Blueprint (plq_bp.py), enseigne de B6 au-dessus de la porte B5-B6.
# Rejouable : ne recree que les acteurs LK_Plaques. L'ancien texte Repere_B6_Plaque est masque, pas supprime. Sauvegarde seulement avec EXIT_SAVE=1.
import unreal as u, os
L4 = next(d for d in (os.path.join(os.environ['LOCK_AUTHOR'], '..', x) for x in ('lockdown_s4', 'tests')) if os.path.exists(d + '/exit_step2.py'))
exec(open(L4 + '/exit_step2.py', encoding='utf-8').read().split('# 1. Ouverture')[0].replace("if 'LK_Sortie' in", "if 'LK_Plaques' in"))
_base = spawn
_src = open(L4 + '/exit_step3.py', encoding='utf-8').read()
exec(_src[_src.index('SG, BS ='):_src.index('# Plaques. yaw')])


def spawn(cls, label, loc, rot=(0, 0, 0), tag=None):
    a = _base(cls, label, loc, rot, 'LK_Plaques')
    a.set_actor_label('Plq_' + label)
    a.set_folder_path('Plaques')
    return a


n = 0
for a in list(actors.get_all_level_actors()):
    k = a.get_class().get_name()
    if k in ('BP_RescuePoint_C', 'BP_ExitCounter_C', 'BP_RadioHandset_C', 'BP_ChoiceSwitch_C', 'BP_Pickup_C', 'BP_DoorLever_C'):
        d = next(c for c in a.get_components_by_class(u.TextRenderComponent) if c.get_name() == 'Label')
        b = u.load_asset('/Game/Blueprints/' + k[:-2])
        ss = u.get_engine_subsystem(u.SubobjectDataSubsystem)
        L = u.SubobjectDataBlueprintFunctionLibrary
        t = next(o for h in ss.k2_gather_subobject_data_for_blueprint(b) for x in [ss.k2_find_subobject_data_from_handle(h)] for o in [L.get_object(x)] if o and str(L.get_variable_name(x)) == 'Label')
        for p in ('relative_location', 'world_size', 'x_scale', 'text_material', 'horizontal_alignment', 'vertical_alignment'):
            d.set_editor_property(p, t.get_editor_property(p))
        toles = [c for c in a.get_components_by_class(u.StaticMeshComponent) if c.get_name() == 'Tole']
        assert len(toles) == 1, a.get_actor_label()
        n += 1
print('LK etiquettes', n)
r = by['Repere_B6_Plaque']
r.get_component_by_class(u.TextRenderComponent).set_visibility(False)
plate('Plaque_B6', (1254, 1800, 312), 0, 'SALLE SERVEURS · B6', 210, 44, 24, applique=False, texte='M_ExtPlaqueTexteNet')
for s_ in (-1, 1):
    box('Suspente_B6_%d' % s_, (1255, 1257), (1800 + s_ * 80 - 1, 1800 + s_ * 80 + 1), (333, 420), steel, False)
if os.environ.get('EXIT_SAVE') == '1':
    assert level.save_current_level()
    print('LK PASS plq_carte')
    u.SystemLibrary.quit_editor()
