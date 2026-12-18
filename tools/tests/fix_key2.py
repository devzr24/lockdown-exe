import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn')
print('LK B funcs',[x for x in dir(B) if 'type' in x])
t=B.get_struct_type(u.Key.static_struct())
if 'PointerKey' not in map(str,B.list_member_variable_names(fp,False)):
    assert graph(fp).add_member_variable('PointerKey',t,'')
assert B.compile_blueprint(fp) is not False
d=u.get_default_object(fp.generated_class());K=u.Key();K.set_editor_property('key_name','LeftMouseButton');d.set_editor_property('PointerKey',K)
for name in ('PointerPress','PointerRelease'):
    f=graph(fp,name)
    for n in f.list_all_nodes():
        if str(n.get_node_title()) in ('PressPointerKey','ReleasePointerKey'):
            gv=getv(f,'PointerKey');p=inp(n,'Key');p.break_pin_links();wire(gv,'PointerKey',n,'Key');gv.set_node_pos((0,200))
save(fp);print('LK saved',d.get_editor_property('PointerKey').export_text())
u.SystemLibrary.quit_editor()
