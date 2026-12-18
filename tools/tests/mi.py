import unreal as u
for p in ('Walls/MI_PaddedWall','Walls/MI_Trim_01','Platforms/MI_Trim_02','Props/M_Light'):
    m=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/'+p);print('LK',p,m.get_class().get_name(),'parent',m.get_editor_property('parent') if hasattr(m,'parent') or True else '')
    try:
        print('LK  tex',[str(x) for x in m.get_editor_property('texture_parameter_values')],'vec',[(str(x.get_editor_property('parameter_info').get_editor_property('name')),x.get_editor_property('parameter_value')) for x in m.get_editor_property('vector_parameter_values')])
    except Exception as e:print('LK err',e)
for a in u.EditorAssetLibrary.list_assets('/Game/LOCKDOWN/Environment',recursive=True):
    if 'Texture' in str(u.load_asset(a).get_class().get_name()):print('LK TEX',a)
u.SystemLibrary.quit_editor()
