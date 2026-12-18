import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from structure import fn,P,c,native
from paste import exp
ref=u.load_asset('/Game/UI/WBP_Main3D')
SRC=u.find_object(ref,'WidgetTree.EnergyHint')
BRUSH=u.find_object(ref,'WidgetTree.Img_Background').get_editor_property('background')
V2=u.Vector2D
class W:
    def __init__(s,name):
        p='/Game/UI/'+name
        assert not A.does_asset_exist(p),'delete file first'
        f=u.WidgetBlueprintFactory();f.set_editor_property('parent_class',u.UserWidget)
        s.w=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/UI',u.WidgetBlueprint,f)
        s.tree=u.find_object(s.w,'WidgetTree');s.root=u.new_object(u.CanvasPanel,outer=s.tree,name='RootCanvas')
        u.get_default_object(u.SystemLibrary).call_method('SetObjectPropertyByName',(s.tree,'RootWidget',s.root))
    def make(s,cls,name,variable=False):
        v=u.new_object(cls,outer=s.tree,name=name)
        if variable:
            nf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nf,name)
            fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(s.w),nf)
            u.get_default_object(u.SystemLibrary).call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
        return v
    def text(s,name,value,parent,size=24,color=(0.92,0.92,0.92),variable=False,wrap=True,pad=(0,0,0,0)):
        t=s.make(u.TextBlock,name,variable);f=SRC.get_editor_property('font');f.set_editor_property('size',size)
        t.set_editor_property('font',f);t.set_text(value);t.set_auto_wrap_text(wrap)
        t.set_color_and_opacity(u.SlateColor(specified_color=u.LinearColor(*color,1.0)))
        sl=parent.add_child(t)
        if hasattr(sl,'set_padding'):sl.set_padding(u.Margin(*pad))
        return t
    def button(s,name,label,parent,size=26,color=(0.15,0.55,0.25),variable=True):
        b=s.make(u.Button,name,variable);b.set_background_color(u.LinearColor(*color,1.0))
        sl=parent.add_child(b)
        if hasattr(sl,'set_padding'):sl.set_padding(u.Margin(12,10,12,10))
        s.text(name+'Label',label,b,size,(1,1,1),False,False)
        return b
    def screen(s,alpha=0.9):
        d=s.make(u.Border,'Dim');d.set_editor_property('background',BRUSH);d.set_brush_color(u.LinearColor(0.01,0.02,0.03,alpha))
        sl=s.root.add_child_to_canvas(d);sl.set_anchors(u.Anchors(minimum=V2(0,0),maximum=V2(1,1)));sl.set_offsets(u.Margin(0,0,0,0))
        sb=s.make(u.SizeBox,'Width');sb.set_width_override(1100)
        sl=s.root.add_child_to_canvas(sb);sl.set_anchors(u.Anchors(minimum=V2(0.5,0.5),maximum=V2(0.5,0.5)));sl.set_alignment(V2(0.5,0.5));sl.set_auto_size(True);sl.set_position(V2(0,0))
        col=s.make(u.VerticalBox,'Col');sb.add_child(col);return col
def build_intro():
    w=W('WBP_Intro');col=w.screen(0.92)
    w.text('Title','LOCKDOWN.EXE',col,72,(0.95,0.75,0.2),wrap=False)
    w.text('Sub','Une nuit. Deux groupes de survivants à sortir par B4. Tenez jusqu’à l’aube.',col,28,(0.8,0.85,0.9),pad=(0,0,0,28))
    for i,(h,body) in enumerate([
        ('1  ·  MARCHER','Z Q S D (ou les flèches) pour avancer, la souris pour regarder. Les noms des zones B1 à B6 sont au plafond.'),
        ('2  ·  VERROUILLER UNE PORTE','Visez un levier proche d’une porte, puis appuyez sur E (ou clic gauche). Une porte verrouillée ralentit l’infection mais coûte de l’énergie.'),
        ('3  ·  GUIDER LES SURVIVANTS','Quand la relève arrive (environ une minute), ordonnez à G1 et G2 de rejoindre B4 : sur l’écran mural, ou au terminal (Tab pour écrire, par exemple « ferme B2 B3 »).')]):
        w.text('Head%d'%i,h,col,30,(0.55,0.85,1.0),wrap=False,pad=(0,6,0,2))
        w.text('Body%d'%i,body,col,24,(0.92,0.92,0.92),pad=(0,0,0,10))
    row=w.make(u.HorizontalBox,'Buttons');sl=col.add_child(row);sl.set_padding(u.Margin(0,24,0,0))
    w.button('StartGuided','COMMENCER (partie guidée, conseillé)',row,28,(0.15,0.55,0.25))
    w.button('StartFree','Commencer sans aide',row,22,(0.25,0.3,0.4))
    assert B.compile_blueprint(w.w);assert A.save_loaded_asset(w.w,False);print('LK intro ui')
def build_end():
    w=W('WBP_End');col=w.screen(0.9)
    w.text('Head','FIN DE NUIT',col,36,(0.7,0.75,0.8),wrap=False)
    w.text('TitleWin','VICTOIRE',col,84,(0.35,0.9,0.45),True,wrap=False)
    w.text('TitleLose','DÉFAITE',col,84,(0.95,0.3,0.25),True,wrap=False)
    w.text('Stats1','',col,34,(0.95,0.95,0.95),True,pad=(0,16,0,2))
    w.text('Stats2','',col,34,(0.95,0.95,0.95),True,pad=(0,0,0,2))
    w.text('Stats3','',col,34,(0.95,0.95,0.95),True,pad=(0,0,0,16))
    w.text('Outcome','',col,26,(0.8,0.85,0.9),True)
    w.text('Epilogue','',col,22,(0.7,0.75,0.8),True,pad=(0,0,0,24))
    w.button('ReplayButton','REJOUER',col,40,(0.15,0.55,0.25))
    assert B.compile_blueprint(w.w);assert A.save_loaded_asset(w.w,False);print('LK end ui')
if __name__=='__main__':
    which=os.environ.get('WHICH','both')
    if which in('both','intro'):build_intro()
    if which in('both','end'):build_end()
    u.SystemLibrary.quit_editor()
