# PC : focus clavier sur le bouton principal du menu et de la pause
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
def rewire(gname,cls,button):
    g=graph(pc,gname)
    create=next(n for n in g.list_all_nodes() if n.get_node_title().replace('\n',' ').startswith('Create') and cls in str(inp(n,'WidgetType').get_pin_value()))
    ui_=next(c_.get_owning_node() for c_ in out(create,'ReturnValue').list_connected_pins() if str(c_.get_pin_name())=='Focus')
    assert not ui_.find_then_pin().list_connected_pins()
    w=u.load_asset('/Game/UI/'+cls)
    k=paste(g,'DynamicCast','TargetType="/Script/UMG.WidgetBlueprintGeneratedClass\'/Game/UI/%s.%s_C\'"'%(cls,cls))
    wire(create,'ReturnValue',k,'Object')
    asp=next(str(p.get_pin_name()) for p in k.list_output_pins() if str(p.get_pin_name()).startswith('As'))
    get=getv(g,button,w);put(get,'self',src(k,asp))
    f=call(g,UMG+'Widget:SetKeyboardFocus');put(f,'self',src(get,button))
    go(g,ui_,[k,f])
rewire('OpenPause','WBP_Pause','ResumeButton')
rewire('EventGraph','WBP_MainMenu','PlayButton')
assert B.compile_blueprint(pc);save(pc);print('LK s25g OK')
u.SystemLibrary.quit_editor()
