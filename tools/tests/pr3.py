import unreal as u
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
def d(x,i):
    s=str(x.get_editor_property('visibility')).split('.')[-1]
    sl=x.get_editor_property('slot');sc=''
    if sl and sl.get_class().get_name()=='CanvasPanelSlot':
        ld=sl.get_editor_property('layout_data');sc=' off=%s anch=%s'%(ld.get_editor_property('offsets'),ld.get_editor_property('anchors'))
    t=''
    if x.get_class().get_name()=='TextBlock':t=' %r'%str(x.get_editor_property('text'))[:50]
    print('LK '+'  '*i+x.get_name(),x.get_class().get_name(),s,sc,t)
    if hasattr(x,'get_children_count'):
        for k in range(x.get_children_count()):d(x.get_child_at(k),i+1)
    elif hasattr(x,'get_content') and x.get_content():d(x.get_content(),i+1)
d(u.find_object(tree,'RootCanvas'),0)
u.SystemLibrary.quit_editor()
