import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from actors import *
# Lisibilite des platines du sas : plaque sombre, titre d'etat en deux lignes (~10 cm), commande detaillee dessous.
b=u.load_asset('/Game/Blueprints/BP_ExitPanel');c=Ctx(b)
names=[str(ss_.k2_find_subobject_data_from_handle(h).get_variable_name()) if False else '' for h in []]
hs=ss_.k2_gather_subobject_data_for_blueprint(b)
objs={}
for h in hs:
    o=u.SubobjectDataBlueprintFunctionLibrary.get_object(ss_.k2_find_subobject_data_from_handle(h))
    try:objs[o.get_name().replace('_GEN_VARIABLE','')]=o
    except Exception:pass
print('LK comps',sorted(objs))
lab=objs['Label']
lab.set_editor_property('relative_location',V(0,-14,6));lab.set_editor_property('world_size',11.0)
lab.set_editor_property('text_render_color',u.Color(255,255,200,255));lab.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
if 'Cmd' not in objs:
    cm=txtcomp(c,'Cmd',V(0,-14,-16),u.Rotator(0,0,-90),5.0,u.Color(235,235,235,255));cm.set_editor_property('vertical_alignment',u.VerticalTextAligment.EVRTA_TEXT_CENTER)
if 'Plate' not in objs:
    pl=c.comp(u.StaticMeshComponent,'Plate');pl.set_editor_property('static_mesh',u.load_asset('/Engine/BasicShapes/Cube'))
    pl.set_editor_property('relative_location',V(0,-11,0));pl.set_editor_property('relative_scale3d',V(0.96,0.02,0.42))
    pl.set_material(0,u.load_asset('/Game/LOCKDOWN/Environment/Megakit/Props/M_Black'));pl.set_collision_profile_name('NoCollision')
objs['Hit'].set_editor_property('box_extent',V(48,10,24))
g=graph(b,'Refresh');clean(g);e=entry(g)
cat=lambda a,x:strcall(g,'Concat_StrStr',A=a,B=x)
istr=lambda v:strcall(g,'Conv_IntToString',InInt=calc(g,'Round',A=v))
def rules(name):
    n=getv(g,name,gm);put(n,'self',gval(g,'Rules'));return src(n,name)
powered=sv(g,'ExitPowered');running=calc(g,'Greater_DoubleDouble',A=sv(g,'ManualExitRemaining'),B='0')
ispay=strcall(g,'EqualEqual_StrStr',A=gval(g,'Mode'),B='PAY')
NL='\n'
sel=lambda a,b_,p:calc(g,'SelectString',A=a,B=b_,bPickA=p)
state=sel('SAS B4'+NL+'EN SERVICE','SAS B4'+NL+'HORS TENSION',powered)
man_big=sel('SAS B4'+NL+'EN SERVICE',sel(cat('MANUEL'+NL,cat(istr(sv(g,'ManualExitRemaining')),' s')),'COMMANDE'+NL+'MANUELLE',running),powered)
big=sel(state,man_big,ispay)
pay_cmd=sel('PASSAGE OUVERT',cat('E : ALIMENTER · ',cat(istr(rules('RestoreExitCost')),' u')),powered)
man_cmd=sel('',sel('E : ANNULER',cat('E : ',cat(istr(rules('ManualExitSeconds')),' s · GRATUIT')),running),powered)
cmd=sel(pay_cmd,man_cmd,ispay)
s1=settext(g,'Label',big);s2=settext(g,'Cmd',cmd);seq(e,s1);seq(s1,s2)
b1=branch(g,powered);seq(s2,b1)
go(g,b1,[lightcolor(g,'Voyant',('0.2','1.0','0.35'))])
b2=branch(g,running);seq(b1,b2,'else')
go(g,b2,[lightcolor(g,'Voyant',('1.0','0.6','0.1'))]);go(g,b2,[lightcolor(g,'Voyant',('1.0','0.15','0.1'))],'else')
layout(g,e)
assert B.compile_blueprint(b);save(b);print('LK step10a OK')
u.SystemLibrary.quit_editor()
