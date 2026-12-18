import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from groupdata import *
from rules import *
en=u.load_asset('/Game/Data/E_ControlMode');ep=native(en)
t=c.create_string_buffer(64);fn('Core','?FromString@FText@@SA?AV1@PEB_W@Z',P,P,c.c_wchar_p)(t,'FirstPerson')
print('LK rename',fn('UnrealEd',exp('UnrealEd','?SetEnumeratorDisplayName@FEnumEditorUtils@'),c.c_bool,P,c.c_int,P)(ep,1,t))
print('LK saved',A.save_loaded_asset(en,False))
en=u.load_asset('/Game/Data/E_ControlMode')
print('LK names',[str(x) for x in en.get_editor_property('display_name_map')] if False else [en.get_display_name_text_by_index(i) if hasattr(en,'get_display_name_text_by_index') else '?' for i in range(2)])
u.SystemLibrary.quit_editor()
