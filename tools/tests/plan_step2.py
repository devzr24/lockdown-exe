# Plan de l'aile, etape 2 : WBP_Hud, en bas a gauche. Zone du joueur allumee, zone de l'objectif entouree d'ambre. Affichage seul, sans Tick. A lancer sur une copie, apres plan_step1.
import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from menu25 import *
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
T=Tree('WBP_Hud');w=T.w;root=T.get('Root');HID=u.SlateVisibility.HIT_TEST_INVISIBLE;OFF=u.SlateVisibility.COLLAPSED
assert u.find_object(T.t,'PlanExplo') is None,'deja applique'
CW,CH,GAP,PX,PY=80,58,4,8,8;W=4+2*PX+3*CW+2*GAP;H=2*PY+2*CH+GAP;X0,Y0=44,-128-H   # au-dessus du message radio (deux lignes au plus, haut a -119) : pas de chevauchement, meme en fenetre etroite
L=T.layer(root,'PlanExplo',z=0,hidden=True)
def put_(v,x,y,wd,h,z):
    L.add_child(v);s=v.slot;a=u.Vector2D(0,1);s.set_anchors(u.Anchors(minimum=a,maximum=a));s.set_alignment(u.Vector2D(0,0));s.set_auto_size(False);s.set_offsets(u.Margin(x,y,wd,h));s.set_z_order(z)
def box(n,b,x,y,wd,h,z,var=False,text=None,ink=INK):
    v=T.make(u.Border,n,var);v.set_brush(b);v.set_brush_color(u.LinearColor(1,1,1,1));v.set_padding(u.Margin(0,0,0,0));put_(v,x,y,wd,h,z)
    if text:
        t=T.make(u.TextBlock,n+'Txt');T.style(t,20,ink,mono=True,center=True);t.set_text(text);v.add_child(t);t.slot.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_CENTER);t.slot.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER)
    return v
box('PlanFond',brush(BG,radius=0,alpha=.8),X0,Y0,W,H,0);box('PlanFilet',brush(MINT,radius=0),X0,Y0,4,H,1)
for i,k in enumerate((1,2,3,6,5,4)):   # B1 B2 B3 en haut, B6 B5 B4 en bas, comme dans l'aile
    x=X0+4+PX+(i%3)*(CW+GAP);y=Y0+PY+(i//3)*(CH+GAP)
    box('PlanZone%d'%k,brush(PANEL,LINE,1,radius=0),x,y,CW,CH,2,text='B%d'%k,ink=MUTED)
    box('PlanIci%d'%k,brush(MINT,radius=0),x+7,y+7,CW-14,CH-14,3,True,'B%d'%k,BG).set_visibility(OFF)
    box('PlanBut%d'%k,brush(AMBER,AMBER,2,radius=0,alpha=0.0),x,y,CW,CH,4,True).set_visibility(OFF)
assert B.compile_blueprint(w)
g=graph(w,'Refresh');e=entry(g)
def setvis(target,cond):
    by_=call(g,K+'Conv_IntToByte');put(by_,'InInt',calc(g,'SelectInt',A='3',B='1',bPickA=cond))
    en=paste(g,'CastByteToEnum','Enum="/Script/CoreUObject.Enum\'/Script/UMG.ESlateVisibility\'"\nbSafe=True');put(en,next(str(p.get_pin_name()) for p in en.list_input_pins()),src(by_,'ReturnValue'))
    n=call(g,UMG+'Widget:SetVisibility');put(n,'self',widgetmember(g,target));put(n,'InVisibility',src(en,next(str(p.get_pin_name()) for p in en.list_output_pins())));return n
eq=lambda v,k:calc(g,'EqualEqual_IntInt',A=sv(g,v),B=str(k))
night=both(g,both(g,sv(g,'ExploActive'),sv(g,'ShiftStarted')),both(g,not_(g,sv(g,'Finished')),eq('SeqState',0)))
steps=[setvis('PlanExplo',night)]+[setvis('Plan%s%d'%(n,k),eq(v,k)) for n,v in(('Ici','PlayerZoneId'),('But','ObjectiveZoneId')) for k in range(1,7)]
first=e.find_then_pin().list_connected_pins()[0].get_owning_node();before(g,first,steps);layout(g,e);assert B.compile_blueprint(w)
# changement de zone : GS.OnPlayerZoneChanged ne passe pas par OnStateChanged
g=graph(w);Z=STATE.replace('OnStateChanged','OnPlayerZoneChanged');N=g.list_all_nodes()
ev=event(g,'OnZoneChanged')   # le dispatcher n'a pas de parametre
seq(ev,call(g,yfunc(w,'Refresh')))
def hook_(kind,n):   # apres le lien (ou la rupture) existant sur OnStateChanged
    d=paste(g,kind,Z);put(d,'self',sv_state(g));wire(ev,'OutputDelegate',d,'Delegate');q=n.find_then_pin().list_connected_pins()
    before(g,q[0].get_owning_node(),[d]) if q else seq(n,d)
sv_state=lambda g:gval(g,'State')
hook_('AddDelegate',next(n for n in N if n.get_node_title().startswith('Bind Event to On State')));hook_('RemoveDelegate',next(n for n in N if n.get_node_title().startswith('Unbind Event from On State')))
assert B.compile_blueprint(w);T.save();print('LK PASS plan_step2',W,H);u.SystemLibrary.quit_editor()
