import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(w,'WidgetTree')
tp=u.find_object(tree,'TerminalPanel');tp.set_visibility(u.SlateVisibility.COLLAPSED)
def walk(x,d=0):
    if isinstance(x,u.TextBlock):
        t=str(x.get_text())
        if 'erminal' in t or 'Tab' in t:print('LK text',x.get_name(),repr(t[:80]))
    if isinstance(x,u.PanelWidget):
        for i in range(x.get_children_count()):walk(x.get_child_at(i),d+1)
walk(u.find_object(tree,'RootCanvas'))
u.BlueprintEditorLibrary.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_Main3D');print('LK saved')
u.SystemLibrary.quit_editor()
