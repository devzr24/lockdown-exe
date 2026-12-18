import unreal as u
print('LK2 '+str([x for x in dir(u) if 'Slate' in x or 'LayoutLib' in x]))
g=u.Geometry();print('LK2 '+str([x for x in dir(g) if not x.startswith('_')]))
u.SystemLibrary.quit_editor()
