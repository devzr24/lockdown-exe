import unreal as u
for path in ('/Game/UI/WBP_Main3D','/Game/UI/WBP_Intro'):
    w=u.load_asset(path);tree=u.find_object(w,'WidgetTree');root=u.find_object(tree,'RootCanvas')
    def walk(x):
        if isinstance(x,u.TextBlock):
            t=str(x.get_text())
            if 'tableau' in t.lower() or 'clic' in t.lower():print('LK',path,x.get_name(),repr(t))
        if isinstance(x,u.PanelWidget):
            for i in range(x.get_children_count()):walk(x.get_child_at(i))
        elif hasattr(x,'get_content') and x.get_content():walk(x.get_content())
    walk(root)
u.SystemLibrary.quit_editor()
