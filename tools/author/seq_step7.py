# WBP_Hud : fond sombre derriere temps, sauves et reserve ; HUD masque pendant les sequences (SeqState 1 a 5).
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
T=Tree('WBP_Hud');w=T.w;root=T.get('Root')
if u.find_object(T.t,'StatusBg') is None:
    v=T.make(u.Border,'StatusBg',True);v.set_brush(brush(BG,alpha=.72));v.set_brush_color(u.LinearColor(1,1,1,1));root.add_child(v)
    s=v.slot;a=u.Vector2D(1,0);s.set_anchors(u.Anchors(minimum=a,maximum=a));s.set_alignment(u.Vector2D(1,0));s.set_auto_size(False);s.set_offsets(u.Margin(-44,36,270,118));s.set_z_order(-1)
    v.set_visibility(u.SlateVisibility.COLLAPSED);assert B.compile_blueprint(w)
g=graph(w,'Refresh');e=entry(g)
if not any(n.get_node_title()=='Get StatusBg' for n in g.list_all_nodes()):
    def setvis(target,cond):
        by=call(g,K+'Conv_IntToByte');put(by,'InInt',calc(g,'SelectInt',A='3',B='1',bPickA=cond))
        en=paste(g,'CastByteToEnum','Enum="/Script/CoreUObject.Enum\'/Script/UMG.ESlateVisibility\'"\nbSafe=True');put(en,next(str(p.get_pin_name()) for p in en.list_input_pins()),src(by,'ReturnValue'))
        n=call(g,UMG+'Widget:SetVisibility');put(n,'self',target);put(n,'InVisibility',src(en,next(str(p.get_pin_name()) for p in en.list_output_pins())));return n
    first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
    before(g,first,[setvis(selfpin(g),not_(g,calc(g,'InRange_IntInt',Value=sv(g,'SeqState'),Min='1',Max='5'))),setvis(widgetmember(g,'StatusBg'),both(g,sv(g,'ExploActive'),sv(g,'ShiftStarted')))])
    layout(g,e)
T.save();print('LK PASS seq_step7');u.SystemLibrary.quit_editor()
