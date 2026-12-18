import unreal as u
for n in ('Hyphen','Subtract','Six','Underscore','Minus','Equals','Period','Comma'):
    k=u.Key();k.set_editor_property('key_name',n)
    try:t=str(u.KismetInputLibrary.key_get_display_name(k))
    except Exception as e:t='ERR '+str(e)[:60]
    print('LK key',n,repr(t),[hex(ord(c)) for c in t])
u.SystemLibrary.quit_editor()
