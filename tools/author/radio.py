import sys,os,csv,io
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from morale import *
def unpack(g,row):
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Event.S_Event"');put(b,'S_Event',row)
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def strcall(g,name,**args):
    n=call(g,'/Script/Engine.KismetStringLibrary:'+name)
    for k,v in args.items():put(n,k,v)
    return src(n,'ReturnValue')
def eq(g,a,b):return strcall(g,'EqualEqual_StrStr',A=a,B=b)
def result(g,msg):return ss(g,'CallResult',msg)
def start():
    g,e=fresh('StartRadio')
    r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',b,'S_Balance')
    fields={str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
    go(g,e,[r]+[gset(g,k,fields[k]) for k in ['RadioMoraleGain','BackupEnergy','RelayCost']]+[gset(g,'CallIndex','1'),selfcall(g,'PollRadio')]);layout(g,e)
    g,e=fresh('PollRadio')
    a=seq(e,branch(g,not_(g,anyof(g,[sv(g,'Finished'),sv(g,'CallPending')]))))
    row=new(g,'Utilities|GetDataTableRow');val(row,'DataTable','/Game/Data/DT_Events.DT_Events')
    num=strcall(g,'Conv_IntToString',InInt=gval(g,'CallIndex'))
    put(row,'RowName',strcall(g,'Conv_StringToName',InString=num))
    seq(a,row);data=unpack(g,src(row,'ReturnValue'))
    when=calc(g,'Multiply_DoubleDouble',A=data['Minute'],B='60')
    elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'NightStart'))
    due=seq(row,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=elapsed,B=when)))
    go(g,due,[ss(g,'CurrentCall',src(row,'ReturnValue')),ss(g,'CallPending','true'),result(g,'Choisissez une réponse.'),sound(g,'1.45')]);layout(g,e)
    g,e=fresh('CompleteCall');go(g,e,[ss(g,'CallPending','false'),gset(g,'CallIndex',calc(g,'Add_IntInt',A=gval(g,'CallIndex'),B='1')),notify(g),sound(g,'1.15')]);layout(g,e)
def effects():
    for i in groups:
        g,e=fresh('Boost'+i);b=seq(e,branch(g,isstate(g,i,0)))
        data=get(g,i);data['Morale']=calc(g,'FMin',A='100',B=calc(g,'Add_DoubleDouble',A=data['Morale'],B=gval(g,'RadioMoraleGain')))
        seq(b,ss(g,member(i),group(g,data)));layout(g,e)
    g,e=fresh('UseBackup')
    energy=calc(g,'FMin',A=sv(g,'InitialEnergy'),B=calc(g,'Add_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'BackupEnergy')))
    go(g,e,[ss(g,'Energy',energy),result(g,'Réserve raccordée.'),selfcall(g,'CompleteCall')]);layout(g,e)
    for name,cost in [('RelaySignal','RelayCost'),('Reassure','RadioEnergyCost')]:
        g,e=fresh(name);origin=e
        if name=='Reassure':
            origin=seq(e,branch(g,anyof(g,[isstate(g,i,0) for i in groups])))
            go(g,origin,[result(g,'Aucun groupe en attente.'),notify(g)],'else')
        ok=seq(origin,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,cost))))
        go(g,ok,[result(g,'Énergie insuffisante. Autre réponse ?'),notify(g),sound(g,'0.7')],'else')
        work=[ss(g,'Energy',calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,cost))),selfcall(g,'CheckPower')]
        if name=='Reassure':work+=[selfcall(g,'BoostG1'),selfcall(g,'BoostG2'),result(g,'Groupes en attente rassurés.')]
        else:work+=[ss(g,'RelayCount',calc(g,'Add_IntInt',A=sv(g,'RelayCount'),B='1')),result(g,'Signal reçu par le central.')]
        go(g,ok,work+[selfcall(g,'CompleteCall')]);layout(g,e)
def apply():
    g,e=fresh('ApplyChoice')
    data=unpack(g,sv(g,'CurrentCall'));index=src(e,'Choice')
    def match(i):return calc(g,'EqualEqual_IntInt',A=index,B=str(i))
    valid=seq(e,branch(g,both(g,sv(g,'CallPending'),anyof(g,[match(i) for i in [1,2,3]]))))
    origin=active(g,valid)
    effect=calc(g,'SelectString',A=data['Consequence1'],B=calc(g,'SelectString',A=data['Consequence2'],B=data['Consequence3'],bPickA=match(2)),bPickA=match(1))
    p='then'
    for code,name in [('Support','Reassure'),('Reserve','UseBackup'),('Relay','RelaySignal')]:
        origin=seq(origin,branch(g,eq(g,effect,code)),p);seq(origin,selfcall(g,name));p='else'
    go(g,origin,[result(g,'Canal libéré.'),selfcall(g,'CompleteCall')],'else');layout(g,e)
def integrate():
    for name,fn in [('StartRescue','StartRadio'),('AdvanceNight','PollRadio')]:
        g=graph(gm,name)
        if any(n.get_node_title()==fn for n in g.list_all_nodes()):continue
        if name=='StartRescue':seq(by(g,'Set Timer by Function Name'),selfcall(g,fn))
        else:before(g,by(g,'NotifyStateChanged'),[selfcall(g,fn)])
        layout(g,entry(g))
if __name__=='__main__':
    rows=list(csv.reader(io.StringIO(u.load_asset('/Game/Data/DT_Events').export_to_csv_string())))
    assert len(rows)==13 and rows[1][-3:] == ['Support','Relay','Skip']
    print('LK data reloaded')
    start();effects();apply();integrate();save(gm);print('LK calls saved')

