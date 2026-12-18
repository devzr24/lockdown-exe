import unreal as u
w=u.load_asset('/Game/UI/WBP_End');tree=u.find_object(w,'WidgetTree')
try:
    ws=tree.call_method('GetAllWidgets',())
except Exception as e:
    print('LK err',e);ws=[]
for x in ws:
    extra=''
    if isinstance(x,u.TextBlock):extra=str(x.get_text()).replace('\n',' / ')[:70]
    print('LK',x.get_name(),x.get_class().get_name(),extra)
u.SystemLibrary.quit_editor()
