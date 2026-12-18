import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro');tree=u.find_object(w,'WidgetTree')
x=u.find_object(tree,'StartGuided');root=x
while root.get_parent():root=root.get_parent()
print('LK root',root.get_name())
def walk(x,d=0):
    if isinstance(x,u.TextBlock):print('LK',x.get_name(),repr(str(x.get_text())))
    if isinstance(x,u.PanelWidget):
        for i in range(x.get_children_count()):walk(x.get_child_at(i),d+1)
    elif hasattr(x,'get_content') and x.get_content():walk(x.get_content(),d+1)
walk(root)
u.SystemLibrary.quit_editor()
