import unreal as u
print('LK subsys '+str([x for x in dir(u) if 'Subobject' in x]))
print('LK factory '+str([x for x in dir(u) if x.endswith('Factory') and ('Blueprint' in x or 'World' in x)]))
print('LK widgetcomp '+str([x for x in dir(u) if 'WidgetInteraction' in x or 'WidgetComponent' in x]))
print('LK input '+str([x for x in dir(u) if 'InputAxis' in x or 'InputKey' in x][:10]))
print('LK pcdefault '+str(u.get_default_object(u.load_class(None,'/Script/Engine.PlayerController')) is not None))
pc=u.load_asset('/Game/Blueprints/PC_Lockdown');print('LK pc parent '+str(pc.get_editor_property('parent_class')))
