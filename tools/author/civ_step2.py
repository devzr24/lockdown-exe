# BP_Survivor : variable DeadMat (defaut MI_Surv_Dead) au lieu du materiau fixe ; vide = garder les vetements.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
b=u.load_asset('/Game/Blueprints/BP_Survivor')
if 'DeadMat' not in map(str,B.list_member_variable_names(b,False)):
    assert graph(b).add_member_variable('DeadMat',B.get_object_reference_type(u.MaterialInterface.static_class()),'')
    B.set_blueprint_variable_instance_editable(b,'DeadMat',True);assert B.compile_blueprint(b)
    u.get_default_object(b.generated_class()).set_editor_property('DeadMat',u.load_asset('/Game/LOCKDOWN/Materials/MI_Surv_Dead'))
    g=graph(b,'Refresh');k=0
    for n in g.list_all_nodes():
        if n.get_node_title()=='SetMaterial' and 'MI_Surv_Dead' in str(inp(n,'Material').get_pin_value()):val(n,'Material','');put(n,'Material',gval(g,'DeadMat'));k+=1
    assert k==2,k
save(b);print('LK PASS civ_step2',u.get_default_object(b.generated_class()).get_editor_property('DeadMat').get_name());u.SystemLibrary.quit_editor()
