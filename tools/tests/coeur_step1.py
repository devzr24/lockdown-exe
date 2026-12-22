# Battements de coeur : WBP_Hud joue SW_Coeur et assombrit les bords selon GS.DangerLevel (1 a 3). Minuteurs, sans Tick. Effets reduits : bords fixes, plus discrets. A lancer sur une copie, apres att_step3. Refuse de s'appliquer deux fois.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
from ui import add
from actors import Bt
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
MEL,EAL=u.MaterialEditingLibrary,u.EditorAssetLibrary;MP='/Game/UI/M_UI_Danger'
if not EAL.does_asset_exist(MP):   # bords rouge sombre, centre transparent
    m=u.AssetToolsHelpers.get_asset_tools().create_asset('M_UI_Danger','/Game/UI',u.Material,u.MaterialFactoryNew());m.set_editor_property('material_domain',u.MaterialDomain.MD_UI);m.set_editor_property('blend_mode',u.BlendMode.BLEND_TRANSLUCENT)
    X=lambda c,x,y:MEL.create_material_expression(m,c,x,y);uv=X(u.MaterialExpressionTextureCoordinate,-1000,0);h=X(u.MaterialExpressionConstant2Vector,-1000,150);h.set_editor_property('r',.5);h.set_editor_property('g',.5)
    d=X(u.MaterialExpressionDistance,-800,50);k=X(u.MaterialExpressionSmoothStep,-550,50);k.set_editor_property('const_min',.42);k.set_editor_property('const_max',.78);c=X(u.MaterialExpressionConstant3Vector,-550,-150);c.set_editor_property('constant',u.LinearColor(.30,.012,.008,1))
    a=X(u.MaterialExpressionVertexColor,-550,250);q=X(u.MaterialExpressionMultiply,-300,120)
    for s,o,t,i in((uv,'',d,'A'),(h,'',d,'B'),(d,'',k,'Value'),(k,'',q,'A'),(a,'A',q,'B')):assert MEL.connect_material_expressions(s,o,t,i),i
    assert MEL.connect_material_property(c,'',u.MaterialProperty.MP_EMISSIVE_COLOR) and MEL.connect_material_property(q,'',u.MaterialProperty.MP_OPACITY);MEL.recompile_material(m);assert EAL.save_loaded_asset(m,False)
T=Tree('WBP_Hud');w=T.w;root=T.get('Root');assert u.find_object(T.t,'DangerBords') is None,'deja applique'
im=T.make(u.Image,'DangerBords',True);b=u.SlateBrush();b.set_editor_property('resource_object',u.load_asset(MP));im.set_brush(b);im.set_visibility(u.SlateVisibility.COLLAPSED);T.full(root,im,-20)
B.compile_blueprint(w);add(w,'DangerVu',Bt('int'))
for n in('Battre','Relacher'):func(w,n)
assert B.compile_blueprint(w)
SEL=lambda g,lv,a,b_,c:calc(g,'SelectFloat',A=c,B=calc(g,'SelectFloat',A=b_,B=a,bPickA=calc(g,'EqualEqual_IntInt',A=lv,B='2')),bPickA=calc(g,'EqualEqual_IntInt',A=lv,B='3'))
def op(g,v):n=call(g,UMG+'Widget:SetRenderOpacity');put(n,'self',widgetmember(g,'DangerBords'));put(n,'InOpacity',v);return n
# Battre : un battement, puis le suivant, plus vite et plus fort de pres
g=graph(w,'Battre');e=entry(g);lv=lambda:sv(g,'DangerLevel')
on=seq(e,branch(g,calc(g,'Greater_IntInt',A=lv(),B='0')));off=vis(g,'DangerBords',False);seq(on,off,'else')
p=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(p,'Sound','/Game/LOCKDOWN/Characters/Infectes/Audio/SW_Coeur.SW_Coeur');put(p,'VolumeMultiplier',SEL(g,lv(),'0.35','0.65','1.0'))
beat=timer(g,'Battre',SEL(g,lv(),'1.0','0.75','0.52'));red=branch(g,sv(g,'ReduceEffects'));go(g,on,[p,vis(g,'DangerBords',True),beat,red])
seq(red,op(g,SEL(g,lv(),'0.2','0.35','0.5')));go(g,red,[op(g,SEL(g,lv(),'0.45','0.75','1.0')),timer(g,'Relacher','0.2')],'else');layout(g,e)
g=graph(w,'Relacher');e=entry(g);seq(e,op(g,SEL(g,sv(g,'DangerLevel'),'0.25','0.45','0.65')));layout(g,e)
# Refresh : ne relance que lorsque le danger commence ou cesse
g=graph(w,'Refresh');e=entry(g);first=e.find_then_pin().list_connected_pins()[0].get_owning_node()
br=branch(g,calc(g,'NotEqual_BoolBool',A=calc(g,'Greater_IntInt',A=sv(g,'DangerLevel'),B='0'),B=calc(g,'Greater_IntInt',A=gval(g,'DangerVu'),B='0')))
e.find_then_pin().break_pin_links();seq(e,br);s2=gset(g,'DangerVu',sv(g,'DangerLevel'));go(g,br,[timer(g,'Battre'),call(g,yfunc(w,'Battre')),s2]);link(out(s2,'then'),inp(first,'execute'));link(out(br,'else'),inp(first,'execute'))
layout(g,e);assert B.compile_blueprint(w);T.save();print('LK PASS coeur_step1');u.SystemLibrary.quit_editor()
