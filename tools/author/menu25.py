# Montage UMG de la maquette des menus (docs/assets_ui/maquette_menus_720p.html).
# Cotes en pixels a 1280 x 720 ; converties en unites UMG (x 1,5 : courbe DPI par defaut = 0,666 a 720p).
import os,sys,ctypes as c
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
import unreal as u
from structure import fn,P,native
from paste import paste,exp
from wing_rules import *
from ui import widgetmember,ui

K_=1.5
UMG='/Script/UMG.'
STR='/Script/Engine.KismetStringLibrary:'
CLICK='/Game/LOCKDOWN/Audio/UI/SW_UI_Click.SW_UI_Click'
VOID=u.get_default_object(u.SystemLibrary)
TRANSIENT=u.find_object(None,'/Engine/Transient')

def col(h,a=1.0):
    def lin(v):
        v/=255.0
        return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
    return u.LinearColor(lin(int(h[1:3],16)),lin(int(h[3:5],16)),lin(int(h[5:7],16)),a)
INK='#f0f1e8';MUTED='#aec1c4';BG='#081219';PANEL='#12232c';LINE='#36505a';AMBER='#f4c76a';MINT='#a5dcc5';RED='#f3a195';BLUE='#a4caed'

def brush(fill,outline=None,width=0.0,radius=3.0,alpha=1.0):
    b=u.SlateBrush()
    b.set_editor_property('draw_as',u.SlateBrushDrawType.ROUNDED_BOX)
    b.set_editor_property('tint_color',u.SlateColor(col(fill,alpha)))
    o=u.SlateBrushOutlineSettings()
    o.set_editor_property('corner_radii',u.Vector4(radius,radius,radius,radius))
    o.set_editor_property('rounding_type',u.SlateBrushRoundingType.FIXED_RADIUS)
    o.set_editor_property('color',u.SlateColor(col(outline or fill,alpha if outline is None else 1.0)))
    o.set_editor_property('width',width*K_)
    b.set_editor_property('outline_settings',o)
    return b

class Tree:
    def __init__(self,name):
        self.path='/Game/UI/'+name
        self.w=u.load_asset(self.path);assert self.w,name
        self.t=u.find_object(self.w,'WidgetTree');assert self.t
    def _name(self,n):
        buf=c.create_string_buffer(32);fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(buf,n);return buf
    def register(self,n):
        fn('UMGEditor',exp('UMGEditor','?OnVariableAdded@UWidgetBlueprint@'),None,P,P)(native(self.w),self._name(n))
    def get(self,n):
        v=u.find_object(self.t,n);assert v,n;return v
    def strip(self,keep):
        # detache les widgets conserves, puis retire tous les autres de l'arbre
        old=[x for x in u.ObjectIterator(u.Widget) if x.get_outer()==self.t]
        kept=[x for x in old if x.get_name() in keep]
        assert len(kept)==len(keep),(keep,[x.get_name() for x in kept])
        labels=[]
        for x in kept:
            if isinstance(x,u.Button):labels+=list(x.get_all_children())
        for x in kept:x.remove_from_parent()
        removed=fn('UMGEditor',exp('UMGEditor','?OnVariableRemoved@UWidgetBlueprint@'),None,P,P)
        for x in old:
            if x in kept or x in labels:continue
            n=x.get_name();x.remove_from_parent()
            removed(native(self.w),self._name(n));x.rename(None,TRANSIENT)
    def make(self,cls,n,var=False):
        v=u.new_object(cls,outer=self.t,name=n);assert v.get_name()==n,(n,v.get_name())
        self.register(n)
        if var:VOID.call_method('SetBoolPropertyByName',(v,'bIsVariable',True))
        return v
    def place(self,parent,v,x,y,w,h,anchor=(0,0),z=0):
        if v.get_parent()!=parent:parent.add_child(v)
        s=v.slot
        a=u.Vector2D(*anchor)
        s.set_anchors(u.Anchors(minimum=a,maximum=a));s.set_alignment(u.Vector2D(0,0));s.set_auto_size(False)
        s.set_offsets(u.Margin((x-anchor[0]*1280)*K_,(y-anchor[1]*720)*K_,w*K_,h*K_));s.set_z_order(z)
        return v
    def full(self,parent,v,z=0):
        if v.get_parent()!=parent:parent.add_child(v)
        s=v.slot
        s.set_anchors(u.Anchors(minimum=u.Vector2D(0,0),maximum=u.Vector2D(1,1)));s.set_offsets(u.Margin(0,0,0,0));s.set_z_order(z)
        return v
    def layer(self,parent,n,z=0,var=True,hidden=False):
        v=self.make(u.CanvasPanel,n,var)
        v.set_visibility(u.SlateVisibility.COLLAPSED if hidden else u.SlateVisibility.SELF_HIT_TEST_INVISIBLE)
        return self.full(parent,v,z)
    def box(self,parent,n,x,y,w,h,fill,outline=None,width=0.0,anchor=(0,0),alpha=1.0,z=0,radius=2.0):
        v=self.make(u.Border,n);v.set_brush(brush(fill,outline,width,radius,alpha));v.set_brush_color(u.LinearColor(1,1,1,1))
        return self.place(parent,v,x,y,w,h,anchor,z)
    def style(self,t,px,color,mono=False,bold=False,wrap=False,right=False,center=False):
        f=t.get_editor_property('font')
        f.set_editor_property('font_object',u.load_asset('/Game/LOCKDOWN/Fonts/F_ShareTechMono' if mono else '/Engine/EngineFonts/Roboto'))
        f.set_editor_property('typeface_font_name','Regular' if (mono or not bold) else 'Bold')
        f.set_editor_property('size',round(px*1.125))
        t.set_font(f);t.set_color_and_opacity(u.SlateColor(col(color)))
        t.set_editor_property('auto_wrap_text',wrap)
        t.set_editor_property('justification',u.TextJustify.RIGHT if right else (u.TextJustify.CENTER if center else u.TextJustify.LEFT))
    def text(self,parent,n,s,x,y,w,h,px=16,color=INK,var=False,anchor=(0,0),z=0,**kw):
        t=self.make(u.TextBlock,n,var);self.style(t,px,color,**kw);t.set_text(s)
        return self.place(parent,t,x,y,w,h,anchor,z)
    def skin(self,b,primary=False):
        st=b.get_editor_property('widget_style')
        if primary:
            n=brush(AMBER);h=brush('#ffe09a');pr=brush('#dcae52')
        else:
            n=brush('#182a33','#3f5962',1);h=brush('#25404a','#91a9ae',1);pr=brush('#14232b','#91a9ae',1)
        st.set_editor_property('normal',n);st.set_editor_property('hovered',h);st.set_editor_property('pressed',pr);st.set_editor_property('disabled',n)
        st.set_editor_property('normal_padding',u.Margin(0,0,0,0));st.set_editor_property('pressed_padding',u.Margin(0,1,0,-1))
        b.set_editor_property('widget_style',st);b.set_editor_property('background_color',u.LinearColor(1,1,1,1))
    def button(self,parent,n,label,x,y,w,h,primary=False,px=17,anchor=(0,0),center=False,state=None):
        # reutilise le bouton et son libelle s'ils existent ; sinon les cree
        b=u.find_object(self.t,n)
        if b is None:b=self.make(u.Button,n,True)
        self.skin(b,primary);self.place(parent,b,x,y,w,h,anchor)
        lab=u.find_object(self.t,n+'Label')
        if lab is None:lab=self.make(u.TextBlock,n+'Label',True)
        self.style(lab,px,'#101719' if primary else INK,bold=primary,center=center);lab.set_text(label)
        if state is None:
            if lab.get_parent()!=b:b.add_child(lab)
            holder=lab
        else:
            row=self.make(u.HorizontalBox,n+'Row')
            lab.remove_from_parent();row.add_child(lab)
            sz=u.SlateChildSize();sz.set_editor_property('size_rule',u.SlateSizeRule.FILL);sz.set_editor_property('value',1.0)
            lab.slot.set_size(sz)
            st=self.make(u.TextBlock,state,True);self.style(st,15,MUTED,mono=True);st.set_text('Non');row.add_child(st)
            b.add_child(row);holder=row
        s=holder.slot;s.set_padding(u.Margin(18*K_,6,18*K_,6))
        s.set_horizontal_alignment(u.HorizontalAlignment.H_ALIGN_FILL);s.set_vertical_alignment(u.VerticalAlignment.V_ALIGN_CENTER)
        return b
    def footer(self,parent,left,y=627):
        self.box(parent,'FooterLine',64,y,1152,1,LINE,anchor=(0,1))
        self.text(parent,'FooterLeft',left,64,y+15,800,24,14,MUTED,mono=True,anchor=(0,1),var=True)
    def backdrop(self,root,tex,alpha=1.0):
        im=self.make(u.Image,'Backdrop')
        b=u.SlateBrush();b.set_editor_property('resource_object',u.load_asset('/Game/UI/Textures/'+tex))
        im.set_brush(b);im.set_opacity(alpha)
        return self.full(root,im,-10)
    def dialog(self,root,n,title,h,buttons,w=590):
        # calque modal : voile bloquant, panneau centre, boutons en bas
        L=self.layer(root,n,z=20,hidden=True)
        veil=self.make(u.Border,n+'Veil');veil.set_brush(brush('#01070c',radius=0,alpha=0.87));veil.set_brush_color(u.LinearColor(1,1,1,1));self.full(L,veil)
        x=(1280-w)/2;y=(720-h)/2
        self.box(L,n+'Box',x,y,w,h,'#142630','#76959e',1,anchor=(.5,.5))
        self.text(L,n+'Title',title,x+30,y+26,w-60,34,26,INK,mono=True,anchor=(.5,.5))
        bw=(w-60-12*(len(buttons)-1))/len(buttons)
        for i,(bn,label,prim) in enumerate(buttons):
            self.button(L,bn,label,x+30+i*(bw+12),y+h-30-50,bw,50,prim,anchor=(.5,.5),center=True)
        return L,x,y
    def save(self):
        assert B.compile_blueprint(self.w),self.path
        assert u.EditorAssetLibrary.save_loaded_asset(self.w,False)

# ---------- Graphes
def selfpin(g):return src(paste(g,'Self',''),'self')
def snd(g):
    n=call(g,'/Script/Engine.GameplayStatics:PlaySound2D');val(n,'Sound',CLICK);return n
def vis(g,name,show):
    n=call(g,UMG+'Widget:SetVisibility');put(n,'self',widgetmember(g,name));val(n,'InVisibility','SelfHitTestInvisible' if show else 'Collapsed');return n
def enable(g,name,on):
    n=call(g,UMG+'Widget:SetIsEnabled');put(n,'self',widgetmember(g,name));val(n,'bInIsEnabled','true' if on else 'false');return n
def focus(g,name):
    n=call(g,UMG+'Widget:SetKeyboardFocus');put(n,'self',widgetmember(g,name));return n
def openlevel(g,lv):
    n=call(g,'/Script/Engine.GameplayStatics:OpenLevel');val(n,'LevelName',lv);return n
def unpause(g):
    n=call(g,'/Script/Engine.GameplayStatics:SetGamePaused');val(n,'bPaused','false');return n
def of(g,owner,var,target):
    n=getv(g,var,owner);put(n,'self',target);return src(n,var)
def S(g,*parts):
    # concatene des litteraux et des broches String
    acc=None
    for p in parts:
        if acc is None:acc=p;continue
        n=call(g,STR+'Concat_StrStr');put(n,'A',acc);put(n,'B',p);acc=src(n,'ReturnValue')
    return acc
def i2s(g,pin):
    n=call(g,STR+'Conv_IntToString');put(n,'InInt',pin);return src(n,'ReturnValue')
def rnd(g,pin):return calc(g,'Round',A=pin)
def f2s(g,pin):return i2s(g,rnd(g,pin))
def mmss(g,sec):
    pad=calc(g,'SelectString',A='0',B='',bPickA=calc(g,'Less_IntInt',A=calc(g,'Percent_IntInt',A=sec,B='60'),B='10'))
    return S(g,i2s(g,calc(g,'Divide_IntInt',A=sec,B='60')),':',pad,i2s(g,calc(g,'Percent_IntInt',A=sec,B='60')))
def settext(g,name,pin):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',pin)
    return ui(g,'TextBlock','SetText',widgetmember(g,name),InText=src(t,'ReturnValue'))
def event(g,name):return paste(g,'CustomEvent','CustomFunctionName="%s"'%name)
BTN='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
def hook(g,btn,name):
    bind=paste(g,'AddDelegate',BTN);put(bind,'self',widgetmember(g,btn))
    ev=event(g,name);wire(ev,'OutputDelegate',bind,'Delegate');return bind,ev
STATE='DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")'
def on_state(g,name):
    # evenement appele par GS.OnStateChanged ; renvoie (get GS, bind, evenement)
    bind=paste(g,'AddDelegate',STATE);gsn=getter(g,gs);put(bind,'self',src(gsn,'ReturnValue'))
    ev=event(g,name);wire(ev,'OutputDelegate',bind,'Delegate');return gsn,bind,ev
def unbind_on_destruct(w,g,name_event):
    des=g.find_event_node('Destruct') or B.add_event_override(w,'Destruct',(0,0))
    n=paste(g,'RemoveDelegate',STATE);gsn=getter(g,gs);put(n,'self',src(gsn,'ReturnValue'))
    wire(name_event,'OutputDelegate',n,'Delegate');go(g,des,[gsn,n])
def escape(w,actions):
    # OnKeyDown : Echap ou B manette. actions = [(calque ou None, evenement a appeler)]
    B.add_function_override(w,'OnKeyDown')
    assert B.compile_blueprint(w)
    g=graph(w,'OnKeyDown');start=entry(g)
    ret=next(n for n in g.list_all_nodes() if n.get_class().get_name()=='K2Node_FunctionResult')
    g.remove_nodes([n for n in g.list_all_nodes() if n not in (start,ret)])
    gk=call(g,'/Script/Engine.KismetInputLibrary:GetKey');wire(start,'InKeyEvent',gk,'Input')
    def iskey(k):
        n=call(g,'/Script/Engine.KismetInputLibrary:EqualEqual_KeyKey');put(n,'A',src(gk,'ReturnValue'));val(n,'B',k);return src(n,'ReturnValue')
    def reply(kind,exec_from,pin):
        r=g.add_return_node();h=call(g,UMG+'WidgetBlueprintLibrary:'+kind);put(r,'ReturnValue',src(h,'ReturnValue'));wire(exec_from,pin,r,'execute')
    br=branch(g,calc(g,'BooleanOR',A=iskey('Escape'),B=iskey('Gamepad_FaceButton_Right')))
    g.remove_nodes([ret]);seq(start,br);reply('Unhandled',br,'else')
    prev,pin=br,'then'
    for layer,ev in actions:
        call_ev=call(g,yfunc(w,ev))
        if layer is None:
            seq(prev,call_ev,pin);reply('Handled',call_ev,'then');prev=None;break
        iv=call(g,UMG+'Widget:IsVisible');put(iv,'self',widgetmember(g,layer))
        b2=branch(g,src(iv,'ReturnValue'));seq(prev,b2,pin);seq(b2,call_ev);reply('Handled',call_ev,'then');prev,pin=b2,'else'
    if prev is not None:reply('Unhandled',prev,pin)
    layout(g,start)

CREDITS=('CRÉDITS · Modèles 3D CC BY 4.0 : CRT Monitor, James.Harness · Modular Industrial Electrical Switchboard, readmftah517 · '
 'Sci-Fi Walkie-Talkie, CraigG124 · CC0 - Lever, plaggy · Server Rack, Full Barrel Productions · Hospital Trolley, creative_beast. '
 'Bureau : 90s Stylized Office, ilyagum (Fab). Niagara Examples Pack — Epic Games (Fab). Interphone : Eltis intercom - processed scan, Yo.Ri (Sketchfab), CC BY 4.0, mis à l’échelle. Auvent : Corrugated Metal Shelter — reisskerr, CC BY 4.0, mis à l’échelle. Couloir et mobilier : Post Soviet Hospital Corridor, White Noise Team (Fab), CC BY 4.0, modifié. Civils : Citizen NPC Pack 1, 00amza, CC BY 4.0, modifié. Zombie : ZOMBIE 3D MODEL FREE, Oscar Creativo, CC BY 4.0, modifié. '
 'Forêt : Pine Forest at Sunset, Jagobo, CC BY 4.0, modifié. Sentier : Countryside Scene Free, abhayexe, CC BY 4.0, modifié. Moteur : Unreal Engine.')
CREDITS_PANEL=CREDITS.replace('CRÉDITS · ','').replace(' · ','\n').replace('. ','.\n')
COMMANDS=[('Z Q S D · flèches','Se déplacer · Maj maintenue : courir'),('Souris','Regarder et viser'),('E · clic gauche','Utiliser l’objet visé (maintenir au panneau manuel)'),
 ('Échap','Mettre en pause'),('Manette','Sticks : marcher, regarder · clic du stick gauche : courir · A ou RT : utiliser'),('F · X (manette)','Allumer ou éteindre la lampe torche')]

def commands_dialog(T,root):
    L,x,y=T.dialog(root,'CommandsLayer','Commandes',430,[('CloseCommandsButton','Retour',True)])
    for i,(k,v) in enumerate(COMMANDS):
        T.text(L,'CmdKey%d'%i,k,x+30,y+82+i*46,170,22,15,AMBER,anchor=(.5,.5))
        T.text(L,'CmdText%d'%i,v,x+210,y+82+i*46,350,44,15,INK,anchor=(.5,.5),wrap=True)
def credits_dialog(T,root,textname='CreditsText'):
    L,x,y=T.dialog(root,'CreditsLayer','Crédits',480,[('CloseCreditsButton','Retour',True)])
    t=u.find_object(T.t,textname)
    if t is None:t=T.make(u.TextBlock,textname,True)
    T.style(t,14,INK,wrap=True);t.set_text(CREDITS_PANEL);T.place(L,t,x+30,y+76,530,300,(.5,.5))
def confirm_dialog(T,root,name,title,msg,yes):
    L,x,y=T.dialog(root,name+'Layer',title,240,[(name+'StayButton','Rester',True),(name+'YesButton',yes,False)])
    T.text(L,name+'Msg',msg,x+30,y+78,530,60,17,MUTED,anchor=(.5,.5),wrap=True)
