import unreal as u
w=u.load_asset('/Game/UI/WBP_Intro')
tree=u.find_object(w,'WidgetTree')
for ch in tree.get_all_widgets() if hasattr(tree,'get_all_widgets') else []:
    if isinstance(ch,u.TextBlock):print('LK',ch.get_name(),str(ch.get_text()).replace('\n',' / ')[:300])
u.SystemLibrary.quit_editor()
