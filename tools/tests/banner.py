import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import lib,unreal as u
lib.w=u.load_asset('/Game/UI/WBP_Main3D')
from story import *
from console_rules import concat,choice
from morale_ui import tail
from radioui import as_text
w=lib.w
if not widget('StatusBanner'):
    shell=widget('Shell3D')
    kids=[shell.get_child_at(i) for i in range(shell.get_children_count())]
    b=create(u.TextBlock,'StatusBanner',shell,True)
    f=widget('EnergyHint').get_editor_property('font');f.set_editor_property('size',34.0);b.set_font(f)
    b.set_text('EN ATTENTE — choisissez un départ');b.set_color_and_opacity(u.SlateColor(u.LinearColor(1.0,0.78,0.2,1.0)))
    b.set_editor_property('justification',u.TextJustify.CENTER);b.set_auto_wrap_text(True)
    for k in kids:shell.add_child(k)
    s=b.get_editor_property('slot');s.set_editor_property('padding',u.Margin(0,6,0,10));s.set_editor_property('horizontal_alignment',u.HorizontalAlignment.H_ALIGN_FILL)
    assert B.compile_blueprint(w)
g=graph(w,'RefreshStory')
if True:
    e=entry(g);first=e.find_then_pin().list_connected_pins()[0];e.find_then_pin().break_pin_links()
    conv=call(g,'/Script/Engine.KismetTextLibrary:Conv_TextToString');put(conv,'InText',sv(g,'Outcome'))
    txt=choice(g,sv(g,'Finished'),concat(g,'NUIT TERMINÉE · ',src(conv,'ReturnValue')),choice(g,sv(g,'ShiftStarted'),'NUIT EN COURS','EN ATTENTE — choisissez un départ'))
    st=ui(g,'TextBlock','SetText',widgetmember(g,'StatusBanner'),InText=as_text(g,txt))
    seq(e,st);link(st.find_then_pin(),inp(first.get_owning_node(),str(first.get_pin_name())))
    layout(g,e)
save(w);print('LK banner saved')
u.SystemLibrary.quit_editor()
