import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from mail_ui import *
def cut(g,n):
    a=inp(n,'execute').list_connected_pins()[0];b=n.find_then_pin().list_connected_pins();g.remove_nodes([n])
    if b:link(a,b[0])
def gate(g,condition):
    e=entry(g);first=e.find_then_pin().list_connected_pins()[0];e.find_then_pin().break_pin_links()
    b=seq(e,branch(g,condition));link(b.find_then_pin(),first)
    loc(e,-1100,0);loc(b,-620,0)
def table(g):
    r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Balance.DT_Balance');val(r,'RowName','Night1')
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"');wire(r,'ReturnValue',b,'S_Balance')
    return r,{str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def run():
    g=graph(gm);cut(g,by(g,'Set Timer by Function Name'))
    g=graph(gm,'StartRescue');cut(g,by(g,'Set Timer by Function Name'))
    r,f=table(g);before(g,by(g,'StartRadio'),[r,ss(g,'RequiredSignals',f['RequiredSignals'])]);layout(g,entry(g))
    for name in ['SetDoorLocked','SetExitDoorLocked','RequestMove','ApplyChoice','Terminal','SettleNight']+['Lock'+x for x in extra]+['Watch'+z for z in zones]:
        g=graph(gm,name);gate(g,sv(g,'ShiftStarted'))
    g,e=fresh('BeginShift');g.add_graph_input_parameter('Guided',B.get_basic_type_by_name('bool'),'false');e=entry(g)
    a=seq(e,branch(g,both(g,sv(g,'Ready'),not_(g,sv(g,'ShiftStarted')))))
    r,f=table(g)
    a=go(g,a,[r,gset(g,'NightStart',clock(g)),gset(g,'LastBilling',clock(g)),ss(g,'ShiftStarted','true'),timer(g,'AdvanceNight',f['SimInterval'],True),timer(g,'Dawn',gval(g,'NightLengthSeconds'))])
    b=seq(a,branch(g,src(e,'Guided')))
    lock=selfcall(g,'SetDoorLocked');val(lock,'Wanted','true')
    go(g,b,[lock,feedback(g,'Guidez G1 et G2 vers B4. Si un groupe refuse, réessayez dès que son bouton se rallume.'),notify(g)])
    go(g,b,[notify(g),sound(g,'1.1')],'else');layout(g,e)
    g,e=fresh('ChooseEnding');allowed=both(g,sv(g,'Finished'),sv(g,'FinalDecision'))
    a=seq(e,branch(g,allowed));b=seq(a,branch(g,src(e,'Sacrifice')))
    for p,caption,tone in [('then','RÉSEAU REPRIS · Vous coupez B6. Le central reprend les portes. Le journal local est perdu, mais les signaux transmis permettent de retrouver la fausse alerte.','0.65'),('else','ÉVACUATION · La relève prend en charge les survivants à B4. Vous conservez le serveur et son journal. L’aile reste isolée pour l’enquête.','1.3')]:
        go(g,b,[ss(g,'FinalDecision','false'),ss(g,'Epilogue',caption),notify(g),sound(g,tone)],p)
    layout(g,e)
    g,e=fresh('DawnDecision');a=go(g,e,[ss(g,'CallPending','false'),ss(g,'CallResult','Canal fermé.'),ss(g,'FinalDecision','true')])
    eligible=seq(a,branch(g,calc(g,'GreaterEqual_IntInt',A=sv(g,'RelayCount'),B=sv(g,'RequiredSignals'))))
    seq(eligible,ss(g,'Epilogue','Le central peut reprendre le réseau. Couper B6 effacera les preuves locales. Quelle consigne laissez-vous à la relève ?'))
    n=selfcall(g,'ChooseEnding');val(n,'Sacrifice','false');seq(eligible,n,'else');layout(g,e)
    g=graph(gm,'Dawn');before(g,by(g,'NotifyStateChanged'),[selfcall(g,'DawnDecision')]);layout(g,entry(g))
    g=graph(gm,'GroupLossCheck');go(g,tail(by(g,'Set Outcome')),[ss(g,'CallPending','false'),ss(g,'CallResult','Canal fermé.'),ss(g,'Epilogue','SILENCE RADIO · Aucun groupe n’a rejoint la sortie. Au prochain essai, protégez B3 et donnez les deux ordres avant la propagation.')]);layout(g,entry(g))
    g=graph(gm,'Replay');gate(g,not_(g,sv(g,'FinalDecision')))
    save(gm);print('LK story rules saved')
if __name__=='__main__':run()

