# WBP_Hud : objectif et message radio dans un cadre (fond sombre, filet), masques si vides ; message sur 2 lignes au plus ; fond d'etat elargi.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from cadre import *
from radio import strcall
T=Tree('WBP_Hud');w=T.w;root=T.get('Root')
if u.find_object(T.t,'ObjectiveFrame') is None:
    cadre(T,root,T.get('ObjectiveText'),'ObjectiveFrame',(0,0),(44,36),(0,0),420,AMBER)
    cadre(T,root,T.get('SubtitleText'),'SubtitleFrame',(.5,1),(0,-40),(.5,1),960,MINT)
    T.get('StatusBg').slot.set_offsets(u.Margin(-44,36,300,118));assert B.compile_blueprint(w)
g=graph(w,'Refresh')
if not any(n.get_node_title()=='Get ObjectiveFrame' for n in g.list_all_nodes()):
    for t,f,var in (('ObjectiveText','ObjectiveFrame','ObjectiveText'),('SubtitleText','SubtitleFrame','RadioMessage')):
        n=next(n for n in g.list_all_nodes() if n.get_node_title().startswith('SetText') and inp(n,'self').list_connected_pins() and inp(n,'self').list_connected_pins()[0].get_owning_node().get_node_title()=='Get '+t)
        txt=call(g,'/Script/Engine.KismetTextLibrary:Conv_TextToString')
        o=inp(n,'InText').list_connected_pins()[0];put(txt,'InText',src(o.get_owning_node(),str(o.get_pin_name())))
        by=call(g,K+'Conv_IntToByte');put(by,'InInt',calc(g,'SelectInt',A='3',B='1',bPickA=strcall(g,'NotEqual_StrStr',A=src(txt,'ReturnValue'),B='')))
        en=paste(g,'CastByteToEnum','Enum="/Script/CoreUObject.Enum\'/Script/UMG.ESlateVisibility\'"\nbSafe=True');put(en,next(str(p.get_pin_name()) for p in en.list_input_pins()),src(by,'ReturnValue'))
        v=call(g,UMG+'Widget:SetVisibility');put(v,'self',widgetmember(g,f));put(v,'InVisibility',src(en,next(str(p.get_pin_name()) for p in en.list_output_pins())))
        before(g,n.find_then_pin().list_connected_pins()[0].get_owning_node(),[v])
    layout(g,entry(g))
T.save();print('LK PASS aff_step2');u.SystemLibrary.quit_editor()
