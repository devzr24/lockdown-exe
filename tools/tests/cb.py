import unreal as u
w=u.load_asset('/Game/UI/WBP_Main')
print('LK cbs',[(x.get_name(),x.get_editor_property('is_variable')) for x in w.get_editor_property('widget_tree').get_all_widgets() if isinstance(x,u.CheckBox)])
u.SystemLibrary.quit_editor()
