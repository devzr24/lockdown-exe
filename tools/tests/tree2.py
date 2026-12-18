import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(w,'WidgetTree')
x=u.find_object(tree,'ConsoleInput');print('LK cons',x)
p=x
for i in range(6):
    p=p.get_parent()
    if not p:break
    print('LK parent',i,p.get_name(),p.get_class().get_name(),p.get_children_count() if hasattr(p,'get_children_count') else '')
par=x.get_parent()
for i in range(par.get_children_count()):
    c=par.get_child_at(i);t=str(c.get_text()).replace('\n',' / ')[:60] if isinstance(c,u.TextBlock) else ''
    print('LK sib',i,c.get_name(),c.get_class().get_name(),t)
u.SystemLibrary.quit_editor()
