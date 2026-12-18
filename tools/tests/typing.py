import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
fp=u.load_asset('/Game/Blueprints/BP_FPPawn');g=graph(fp)
KT=B.get_struct_type(u.Key.static_struct())
names=set(map(str,B.list_member_variable_names(fp,False)))
if 'Typing' not in names:assert g.add_member_variable('Typing',B.get_basic_type_by_name('bool'),'false')
if 'TabKey' not in names:assert g.add_member_variable('TabKey',KT,'')
assert B.compile_blueprint(fp) is not False
d=u.get_default_object(fp.generated_class());TK=u.Key();TK.set_editor_property('key_name','Tab');d.set_editor_property('TabKey',TK)
KIL='/Script/Engine.KismetInputLibrary:'
WIC='/Script/UMG.WidgetInteractionComponent:'
SL='/Script/Engine.KismetStringLibrary:'
# --- ForwardKey(Key)
if not B.find_graph(fp,'ForwardKey'):
    f=func(fp,'ForwardKey');f.add_graph_input_parameter('Key',KT,'')
if not B.find_graph(fp,'ToggleTyping'):func(fp,'ToggleTyping')
assert B.compile_blueprint(fp) is not False
f=graph(fp,'ForwardKey');clean(f);e=entry(f)
def ptr():
    n=getv(f,'ScreenPointer');return n
b1=branch(f,src(getv(f,'Typing'),'Typing'));seq(e,b1)
m=call(f,KIL+'Key_IsMouseButton');wire(e,'Key',m,'Key')
b2=branch(f,src(m,'ReturnValue'));seq(b1,b2)       # then = Typing
gp=call(f,KIL+'Key_IsGamepadKey');wire(e,'Key',gp,'Key')
b3=branch(f,src(gp,'ReturnValue'));seq(b2,b3,'else')
eq=call(f,KIL+'EqualEqual_KeyKey');wire(e,'Key',eq,'A');wire(getv(f,'TabKey'),'TabKey',eq,'B')
b4=branch(f,src(eq,'ReturnValue'));seq(b3,b4,'else')
pr=call(f,WIC+'PressAndReleaseKey');wire(ptr(),'ScreenPointer',pr,'self');wire(e,'Key',pr,'Key');seq(b4,pr,'else')
dn=call(f,KIL+'Key_GetDisplayName');wire(e,'Key',dn,'Key')
ts=call(f,'/Script/Engine.KismetTextLibrary:Conv_TextToString');wire(dn,'ReturnValue',ts,'InText')
lo=call(f,SL+'ToLower');wire(ts,'ReturnValue',lo,'SourceString')
ln=call(f,SL+'Len');wire(lo,'ReturnValue',ln,'S')
one=call(f,K+'EqualEqual_IntInt');wire(ln,'ReturnValue',one,'A');val(one,'B','1')
b5=branch(f,src(one,'ReturnValue'));seq(pr,b5)
c1=call(f,WIC+'SendKeyChar');wire(ptr(),'ScreenPointer',c1,'self');wire(lo,'ReturnValue',c1,'Characters');seq(b5,c1)
sp=call(f,SL+'EqualEqual_StriStri');wire(lo,'ReturnValue',sp,'A');val(sp,'B','space bar')
b6=branch(f,src(sp,'ReturnValue'));seq(b5,b6,'else')
c2=call(f,WIC+'SendKeyChar');wire(ptr(),'ScreenPointer',c2,'self');val(c2,'Characters',' ');seq(b6,c2)
layout(f,e)
# --- ToggleTyping
t=graph(fp,'ToggleTyping');clean(t);te=entry(t)
nt=call(t,K+'Not_PreBool');wire(getv(t,'Typing'),'Typing',nt,'A')
st=setv(t,'Typing');put(st,'Typing',src(nt,'ReturnValue'));seq(te,st)
ct=call(t,'/Script/Engine.Pawn:GetController')
mv=call(t,'/Script/Engine.Controller:SetIgnoreMoveInput');wire(ct,'ReturnValue',mv,'self');wire(getv(t,'Typing'),'Typing',mv,'bNewMoveInput');seq(st,mv)
lk=call(t,'/Script/Engine.Controller:SetIgnoreLookInput');wire(ct,'ReturnValue',lk,'self');wire(getv(t,'Typing'),'Typing',lk,'bNewLookInput');seq(mv,lk)
layout(t,te)
assert B.compile_blueprint(fp) is not False
# --- evenements : Tab et AnyKey (noeuds InputKey, comme l'Echap de PC_Lockdown)
ev=paste(g,'InputKey','InputKey=Tab')
print('LK tab pins',pins(ev))
c=call(g,yfunc(fp,'ToggleTyping'));link(out(ev,'Pressed'),inp(c,'execute'));c.set_node_pos((400,1200));ev.set_node_pos((0,1200))
ev2=paste(g,'InputKey','InputKey=AnyKey')
c2=call(g,yfunc(fp,'ForwardKey'));wire(ev2,'Key',c2,'Key');link(out(ev2,'Pressed'),inp(c2,'execute'));c2.set_node_pos((400,1500));ev2.set_node_pos((0,1500))
save(fp);print('LK saved')
u.SystemLibrary.quit_editor()
