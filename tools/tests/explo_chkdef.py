import unreal as u
c=u.get_default_object(u.load_class(None,'/Game/Blueprints/GM_Lockdown.GM_Lockdown_C'))
print('LK defaut BalanceRow =',c.get_editor_property('BalanceRow'))
u.SystemLibrary.quit_editor()
