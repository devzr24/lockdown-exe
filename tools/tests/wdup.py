import unreal as u
A=u.EditorAssetLibrary
for p in ('/Game/UI/WBP_Probe3D','/Game/UI/WBP_Main3D'):
    if A.does_asset_exist(p):A.delete_asset(p)
print('LK dup',A.duplicate_asset('/Game/UI/WBP_Main','/Game/UI/WBP_Main3D'))
wb=u.load_asset('/Game/UI/WBP_Main3D')
tree=u.find_object(wb,'WidgetTree')
import re
for fn in ('get_objects_with_outer','get_all_objects_with_outer'):
    print('LK has',fn,hasattr(u,fn))
try:
    objs=u.EditorAssetLibrary  # placeholder
except Exception:pass
print('LK tree',tree)
print('LK children',[x for x in dir(u.WidgetBlueprintLibrary) if not x.startswith('_')][:40])
u.SystemLibrary.quit_editor()
