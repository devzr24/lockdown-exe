import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_rules import *
groups=['G1','G2']
def member(i):return 'Group' if i=='G1' else 'SecondGroup'
def get(g,i):
    b=paste(g,'BreakStruct','StructType="'+S+'"');put(b,'S_Group',sv(g,member(i)))
    return {str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def isstate(g,i,j):return calc(g,'EqualEqual_ByteByte',A=get(g,i)['Status'],B=str(j))
def write(g,i,j,delta=None):
    d=get(g,i);d['Status']='NewEnumerator'+str(j)
    if j==3:d['ZoneId']='B4'
    if delta:
        op='Add_DoubleDouble' if delta=='RetryMoraleGain' else 'Subtract_DoubleDouble'
        d['Morale']=calc(g,'FClamp',Value=calc(g,op,A=d['Morale'],B=gval(g,delta)),Min='0',Max='100')
    return ss(g,member(i),group(g,d))
def feedback(g,s):return ss(g,'RadioMessage',s)
def sound(g,tone):
    n=relay(g);val(n,'PitchMultiplier',tone);return n
def init_groups():
    g,e=fresh('InitMorale')
    r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
    br=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',br,'S_Balance')
    fields={str(p.get_pin_name()).split('_')[0]:src(br,str(p.get_pin_name())) for p in br.list_output_pins()}
    go(g,e,[r]+[gset(g,k,fields[k]) for k in ['G1StartMorale','G2StartMorale','ThreatMoraleLoss','BlockedMoraleLoss','RetryMoraleGain']]);layout(g,e)
    g,e=fresh('StartRescue')
    steps=[selfcall(g,'InitMorale'),gset(g,'NightStart',clock(g)),ss(g,'Remaining',calc(g,'FCeil',A=gval(g,'NightLengthSeconds')))]
    for i,size,zone in [('G1','2','B3'),('G2','3','B5')]:
        moral=calc(g,'FClamp',Value=gval(g,i+'StartMorale'),Min='0',Max='100')
        steps.append(ss(g,member(i),group(g,dict(Id=i,Size=size,ZoneId=zone,Morale=moral,Status='NewEnumerator0'))))
    go(g,e,steps+[feedback(g,'Deux groupes attendent. Le moral indique les chances de suivre un ordre.'),timer(g,'Dawn',gval(g,'NightLengthSeconds'))]);layout(g,e)
def requests():
    g,e=fresh('RequestMove')
    a=seq(e,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'Destination'),B='B4')))
    a=seq(a,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'GroupId'),B='G1')))
    seq(a,selfcall(g,'OrderG1'))
    b=seq(a,branch(g,calc(g,'EqualEqual_NameName',A=src(e,'GroupId'),B='G2')),'else');seq(b,selfcall(g,'OrderG2'));layout(g,e)
    for i,door,expiry,zone in [('G1','ExitDoorLocked','ExpireExitDoor','B3'),('G2','LockedB45','Expire45','B5')]:
        g,e=fresh('Order'+i)
        valid=seq(e,branch(g,both(g,isstate(g,i,0),not_(g,sv(g,i+'Waiting')))))
        a=active(g,valid);a=seq(a,selfcall(g,expiry))
        blocked=seq(a,branch(g,sv(g,door)))
        go(g,blocked,[feedback(g,i+' · Ouvrez la porte '+zone+'–B4.'),notify(g)])
        energy=seq(blocked,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RadioEnergyCost'))),'else')
        go(g,energy,[feedback(g,'Énergie insuffisante pour transmettre.'),notify(g)],'else')
        cost=calc(g,'Subtract_DoubleDouble',A=sv(g,'Energy'),B=gval(g,'RadioEnergyCost'))
        paid=go(g,energy,[ss(g,'Energy',cost),selfcall(g,'CheckPower')])
        chance=get(g,i)['Morale'];draw=calc(g,'Multiply_DoubleDouble',A=calc(g,'RandomFloat'),B='100')
        ok=seq(paid,branch(g,anyof(g,[calc(g,'GreaterEqual_DoubleDouble',A=chance,B='100'),calc(g,'Less_DoubleDouble',A=draw,B=chance)])))
        go(g,ok,[write(g,i,1),feedback(g,i+' · Reçu, on se dirige vers B4.'),notify(g),sound(g,'1.1')])
        go(g,ok,[ss(g,i+'Waiting','true'),feedback(g,i+' refuse. Réessayez au prochain pas.'),notify(g),sound(g,'0.65')],'else');layout(g,e)
def resolve():
    for i,door,zone in [('G1','ExitDoorLocked','B3'),('G2','LockedB45','B5')]:
        g,e=fresh('Resolve'+i)
        alive=seq(e,branch(g,anyof(g,[isstate(g,i,0),isstate(g,i,1)])))
        danger=calc(g,'GreaterEqual_IntInt',A=sv(g,zone+'Infection'),B='3')
        exitdanger=both(g,isstate(g,i,1),both(g,not_(g,sv(g,door)),calc(g,'GreaterEqual_IntInt',A=sv(g,'B4Infection'),B='3')))
        lost=seq(alive,branch(g,anyof(g,[danger,exitdanger])))
        go(g,lost,[ss(g,i+'Waiting','false'),write(g,i,2),feedback(g,i+' · Contact perdu.'),sound(g,'0.55')])
        move=seq(lost,branch(g,isstate(g,i,1)),'else')
        closed=seq(move,branch(g,sv(g,door)))
        go(g,closed,[write(g,i,0,'BlockedMoraleLoss'),feedback(g,i+' · Trajet interrompu en '+zone+'.'),sound(g,'0.8')])
        go(g,closed,[write(g,i,3),feedback(g,i+' · Évacuation confirmée en B4.'),sound(g,'1.3')],'else')
        wait=seq(move,branch(g,sv(g,i+'Waiting')),'else')
        go(g,wait,[ss(g,i+'Waiting','false'),write(g,i,0,'RetryMoraleGain'),feedback(g,i+' · On vous écoute à nouveau.')])
        threat=seq(wait,branch(g,calc(g,'Greater_IntInt',A=sv(g,zone+'Infection'),B='0')),'else')
        seq(threat,write(g,i,0,'ThreatMoraleLoss'));layout(g,e)
    g,e=fresh('ResolveGroup')
    go(g,e,[selfcall(g,'ResolveG1'),selfcall(g,'ResolveG2'),selfcall(g,'GroupLossCheck')]);layout(g,e)
    g,e=fresh('GroupLossCheck');lost=seq(e,branch(g,both(g,isstate(g,'G1',2),isstate(g,'G2',2))))
    go(g,lost,[charge(g),selfcall(g,'StopDevices'),ss(g,'Finished','true'),ss(g,'Outcome','Défaite · Aucun survivant')]+[timer(g,n) for n in ['AdvanceNight','Dawn','ExpireDoorIfDue','ExpireExitDoor']]+[sound(g,'0.55')]);layout(g,e)
    g=graph(gm,'Dawn');end=by(g,'Set Outcome')
    counts=[calc(g,'SelectInt',A='0',B=get(g,i)['Size'],bPickA=isstate(g,i,2)) for i in groups]
    put(end,'Outcome',textint(g,calc(g,'Add_IntInt',A=counts[0],B=counts[1]),'Aube · ',' survivants sur 5'));layout(g,entry(g))
if __name__=='__main__':
    init_groups();requests();resolve();save(gm);print('LK rules ready')

