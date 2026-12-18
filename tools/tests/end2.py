import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,c,native
from paste import exp
B=u.BlueprintEditorLibrary
base=u.get_default_object(u.SystemLibrary)
w=u.load_asset('/Game/UI/WBP_End');tree=u.find_object(w,'WidgetTree')
win=u.find_object(tree,'TitleWin');par=win.get_parent();print('LK parent',par.get_name(),par.get_class().get_name(),par.get_children_count())
font=u.find_object(tree,'TitleWin').get_editor_property('font')
def addtext(n,size,col,wrap=True):
    if u.find_object(tree,n) is not None:return
    nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,n)
    t=u.new_object(u.TextBlock,outer=tree,name=n);par.add_child(t)
    fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(w),nf)
    base.call_method('SetBoolPropertyByName',(t,'bIsVariable',True))
    f=font;f.set_editor_property('size',size);t.set_font(f);t.set_color_and_opacity(u.SlateColor(u.LinearColor(*col)));t.set_auto_wrap_text(wrap);t.set_text('')
addtext('StatsText',20,(0.7,0.95,0.8,1))
addtext('CreditsText',13,(0.55,0.65,0.6,1))
B.compile_blueprint(w);u.EditorAssetLibrary.save_asset('/Game/UI/WBP_End');print('LK end widgets')
from ui import *
w=u.load_asset('/Game/UI/WBP_End')
g=graph(w,'Refresh')
if not any('StatsText' in n.get_name() for n in g.list_all_nodes()):
    def tx(v):
        t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',v);return src(t,'ReturnValue')
    def sel(a,b,pick):
        n=call(g,'/Script/Engine.KismetMathLibrary:SelectString');put(n,'A',a);put(n,'B',b);put(n,'bPickA',pick);return src(n,'ReturnValue')
    ser=calc(g,'GreaterEqual_IntInt',A=sv(g,'RelayCount'),B=sv(g,'RequiredSignals'))
    title=sel('B6 SACRIFIÉ',sel('SERVEUR SAUVÉ','ÉVACUATION',ser),calc(g,'EqualEqual_ByteByte',A=sv(g,'FinalChoice'),B='2'))
    t1=ui(g,'TextBlock','SetText',widgetmember(g,'TitleWin'),InText=tx(title))
    t2=ui(g,'TextBlock','SetText',widgetmember(g,'TitleLose'),InText='SILENCE RADIO')
    gmn=getter(g,gm);nl=getv(g,'NightLengthSeconds',gm);put(nl,'self',src(gmn,'ReturnValue'))
    el=calc(g,'Max',A='0',B=calc(g,'Round',A=calc(g,'Subtract_DoubleDouble',A=src(nl,'NightLengthSeconds'),B=sv(g,'Remaining'))))
    s1=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');put(s1,'InInt',sv(g,'RelayCount'));val(s1,'Prefix','SIGNAUX RELAYÉS · ')
    s2=call(g,'/Script/Engine.KismetStringLibrary:BuildString_Int');put(s2,'InInt',el);val(s2,'Prefix','   TEMPS ÉCOULÉ · ');val(s2,'Suffix',' s')
    ap=call(g,'/Script/Engine.KismetStringLibrary:Concat_StrStr');put(ap,'A',src(s1,'ReturnValue'));put(ap,'B',src(s2,'ReturnValue'))
    t3=ui(g,'TextBlock','SetText',widgetmember(g,'StatsText'),InText=tx(src(ap,'ReturnValue')))
    cr='CRÉDITS · Modèles 3D CC BY 4.0 (Sketchfab) : CRT Monitor, James.Harness · Modular Industrial Electrical Switchboard, readmftah517 · Sci-Fi Walkie-Talkie, CraigG124 · CC0 - Lever, plaggy. Moteur : Unreal Engine.'
    t4=ui(g,'TextBlock','SetText',widgetmember(g,'CreditsText'),InText=cr)
    anchor=[n for n in g.list_all_nodes() if n.get_name()=='K2Node_CallFunction_15'][0]
    nxt=anchor.find_then_pin().list_connected_pins()[0].get_owning_node();anchor.find_then_pin().break_pin_links()
    go(g,anchor,[gmn,t1,t2,t3,t4,nxt]);layout(g,entry(g))
assert B.compile_blueprint(w);save(w);print('LK end2 done')
u.SystemLibrary.quit_editor()
