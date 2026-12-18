import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D')
tree=u.find_object(w,'WidgetTree')
def walk(x,d):
    try:
        t=''
        if isinstance(x,u.TextBlock):t=str(x.get_text()).replace('\n',' / ')[:90]
        print('LK',' '*d+x.get_name(),x.get_class().get_name(),str(x.get_editor_property('visibility')).split('.')[-1],t)
    except Exception as e:print('LK',' '*d+x.get_name(),'err',e)
    if isinstance(x,u.PanelWidget):
        for c in x.get_all_children():walk(c,d+1)
walk(u.find_object(w,'WidgetTree.RootCanvas'),0)
u.SystemLibrary.quit_editor()
