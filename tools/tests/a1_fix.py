import os,sys,csv,io,functools
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
from radio import strcall
# 1. texte de relÃ¨ve dans le GM
g=graph(gm,'StartRescue')
n=g.find_node_by_name('K2Node_VariableSet_8') if hasattr(g,'find_node_by_name') else next(x for x in g.list_all_nodes() if x.get_name()=='K2Node_VariableSet_8')
p=n.find_input_pin('RadioMessage');old=str(p.get_pin_value());assert 'environ une minute' in old
new=old.replace('dans environ une minute','dans moins d\\\'une minute') if "dans \\'une" in old else old.replace('environ une minute','moins d\'une minute')
print('LK old',old[:260]);print('LK set',p.set_pin_value(new),'->',str(p.get_pin_value())[:260])
print('LK compile after text',B.compile_blueprint(gm))
# 2. BillCameras : sans debit en mode B
g,e=fresh('BillCameras')
count=functools.reduce(lambda a,b:calc(g,'Add_IntInt',A=a,B=b),[calc(g,'SelectInt',A='1',B='0',bPickA=sv(g,cam(z))) for z in zones])
elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'LastBilling'))
cost=calc(g,'Multiply_DoubleDouble',A=elapsed,B=calc(g,'Multiply_DoubleDouble',A=gval(g,'CameraEnergyCost'),B=count))
energy=calc(g,'FMax',A='0',B=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=cost))
gate=branch(g,calc(g,'EqualEqual_IntInt',A=calc(g,'Conv_ByteToInt',InByte=sv(g,'ControlMode')),B='1'));seq(e,gate)
go(g,gate,[gset(g,'LastBilling',clock(g))])
go(g,gate,[ss(g,'Energy',energy),gset(g,'LastBilling',clock(g)),selfcall(g,'CheckPower')],'else')
layout(g,e);print('LK billcameras ok')
save(gm);print('LK gm saved')
# 3. troncature du refus
lv=u.load_asset('/Game/Blueprints/BP_DoorLever');g=graph(lv,'Interact')
l=next(x for x in g.list_all_nodes() if x.get_node_title()=='Left');print('LK left',l.find_input_pin('Count').set_pin_value('52'),l.find_input_pin('Count').get_pin_value());save(lv)
# 4. disjoncteur : texte neutre, sans promesse
bk=u.load_asset('/Game/Blueprints/BP_Breaker');g=graph(bk,'Refresh');clean(g);e=entry(g)
on=anyof(g,[sv(g,cam(z)) for z in zones])
br=branch(g,on);seq(e,br)
def comp_(g,name):return src(getv(g,name),name)
def pcall(g,path,**kw):
    n=call(g,path)
    for k,v in kw.items():put(n,k,v)
    return n
def settext(g,s_):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',s_)
    st=pcall(g,'/Script/Engine.TextRenderComponent:K2_SetText',self=comp_(g,'Label'))
    wire(t,'ReturnValue',st,'Value') if inp(st,'Value').is_valid() else wire(t,'ReturnValue',st,'Text');return st
def lightcolor(g,rgb):
    n=pcall(g,'/Script/Engine.LightComponent:SetLightColor',self=comp_(g,'Voyant'));val(n,'NewLightColor','(R=%s,G=%s,B=%s,A=1.0)'%rgb);return n
s1=settext(g,'DISJONCTEUR\nRÉSERVÉ : SANS EFFET POUR LE MOMENT')
go(g,br,[lightcolor(g,('0.2','1.0','0.35')),s1]);go(g,br,[lightcolor(g,('1.0','0.15','0.1')),s1],'else')
layout(g,e);save(bk);print('LK breaker ok')
# 5. intro
w=u.load_asset('/Game/UI/WBP_Intro')
def st(n,t):u.find_object(w,'WidgetTree.'+n).set_text(t)
st('Body1','Visez un levier près d’une porte, puis appuyez sur E (ou clic gauche) : la porte se verrouille et l’infection ralentit. Chaque verrou coûte 10 d’énergie et ne dure que 20 secondes.')
st('Body2','Quand la relève arrive (moins d’une minute), faites rejoindre B4 à G1 et à G2 : visez le talkie G1 ou G2 sur le bureau (E ou clic) ou utilisez l’écran mural. Le terminal : Tab pour écrire, par exemple « ferme B2 B3 ».')
u.BlueprintEditorLibrary.compile_blueprint(w);assert A.save_loaded_asset(w,False);print('LK intro ok')
# 6. DT_Balance
dt=u.load_asset('/Game/Data/DT_Balance');s_=u.load_asset('/Game/Data/S_Balance')
rows=list(csv.reader(io.StringIO(dt.export_to_csv_string())))
rows[1][rows[0].index('DoorHoldSeconds')]='20';rows[1][rows[0].index('ExitOpenSeconds')]='45'
o=io.StringIO();csv.writer(o,lineterminator='\n').writerows(rows);tmp=os.path.join(os.environ['TEMP'],'bal_a1.csv');open(tmp,'w',encoding='utf-8').write(o.getvalue())
assert dt.fill_from_csv_file(tmp,s_);assert A.save_loaded_asset(dt,False);print('LK dt ok',rows[1])
u.SystemLibrary.quit_editor()
