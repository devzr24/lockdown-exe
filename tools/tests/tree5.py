import unreal as u
w=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(w,'WidgetTree')
for n in ('TerminalPanel','RadioHelp','ConsoleInput','TransmitMove'):
    x=u.find_object(tree,n);print('LK vis',n,x.get_visibility() if x else None)
u.SystemLibrary.quit_editor()
