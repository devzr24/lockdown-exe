import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from radioui import *
def concat(g,*items):return functools.reduce(lambda a,b:strcall(g,'Concat_StrStr',A=a,B=b),items)
def choice(g,p,a,b):return calc(g,'SelectString',A=a,B=b,bPickA=p)
def integer(g,x):return strcall(g,'Conv_IntToString',InInt=x)
def box(g,index):
    r=new(g,'Utilities|GetDataTableRow');val(r,'DataTable','/Game/Data/DT_Emails.DT_Emails')
    put(r,'RowName',strcall(g,'Conv_StringToName',InString=integer(g,index)))
    b=paste(g,'BreakStruct','StructType="/Game/Data/S_Email.S_Email"');wire(r,'ReturnValue',b,'S_Email')
    return r,{str(p.get_pin_name()).split('_')[0]:src(b,str(p.get_pin_name())) for p in b.list_output_pins()}
def mail():
    g,e=fresh('PollMail')
    ready=seq(e,branch(g,both(g,not_(g,sv(g,'Finished')),calc(g,'Less_IntInt',A=sv(g,'MailCount'),B='6'))))
    index=calc(g,'Add_IntInt',A=sv(g,'MailCount'),B='1')
    row,data=box(g,index);seq(ready,row)
    elapsed=calc(g,'Subtract_DoubleDouble',A=clock(g),B=gval(g,'NightStart'))
    a=seq(row,branch(g,calc(g,'GreaterEqual_DoubleDouble',A=elapsed,B=calc(g,'Multiply_DoubleDouble',A=data['UnlockMinute'],B='60'))))
    a=seq(a,ss(g,'MailCount',index));p='then'
    for i in '123456':
        a=seq(a,branch(g,calc(g,'EqualEqual_IntInt',A=sv(g,'MailCount'),B=i)),p)
        go(g,a,[ss(g,'Subject'+i,as_text(g,data['Subject'])),sound(g,'1.65')]);p='else'
    layout(g,e)
    g,e=fresh('ReadMail');idx=src(e,'Index')
    good=seq(e,branch(g,both(g,calc(g,'Greater_IntInt',A=idx,B='0'),calc(g,'LessEqual_IntInt',A=idx,B=sv(g,'MailCount')))))
    row,data=box(g,idx);seq(good,row)
    body=concat(g,data['Sender'],'  /  ',data['Subject'],' — ',data['Body'])
    go(g,row,[ss(g,'MailOpened',idx),ss(g,'MailBody',as_text(g,body)),notify(g),sound(g,'1.2')]);layout(g,e)
    for name in ['StartRescue','AdvanceNight']:
        g=graph(gm,name)
        if any(n.get_node_title()=='PollMail' for n in g.list_all_nodes()):continue
        if name=='StartRescue':
            n=seq(tail(entry(g)),selfcall(g,'PollMail'));seq(n,ss(g,'ConsoleReply','etat   /   verrouiller B2 B3   /   deverrouiller B2 B3'))
        else:before(g,by(g,'NotifyStateChanged'),[selfcall(g,'PollMail')])
        layout(g,entry(g))
def reply(g,t):return ss(g,'ConsoleReply',t)
def run():
    g,e=fresh('Terminal')
    line=strcall(g,'ToLower',SourceString=strcall(g,'Trim',SourceString=strcall(g,'TrimTrailing',SourceString=src(e,'Line'))))
    for old,repl in [('é','e'),('–','-'),('—','-')]:line=strcall(g,'Replace',SourceString=line,From=old,To=repl)
    a=seq(e,gset(g,'CommandLine',line));line=gval(g,'CommandLine')
    b=seq(a,branch(g,eq(g,line,'etat')));seq(b,selfcall(g,'ReportState'))
    done=seq(b,branch(g,sv(g,'Finished')),'else');go(g,done,[reply(g,'Nuit terminée. Utilisez Rejouer.'),notify(g)])
    a=done
    for verb,want in [('verrouiller','true'),('deverrouiller','false')]:
        a=seq(a,branch(g,strcall(g,'StartsWith',SourceString=line,InPrefix=verb+' ')),'else')
        arg=strcall(g,'RightChop',SourceString=line,Count=str(len(verb)+1))
        arg=strcall(g,'Trim',SourceString=arg)
        arg=strcall(g,'Replace',SourceString=arg,From='-',To=' ')
        for j in range(3):arg=strcall(g,'Replace',SourceString=arg,From='  ',To=' ')
        action=selfcall(g,'RunDoorCommand');val(action,'Wanted',want)
        go(g,a,[gset(g,'DoorCode',arg),action])
    go(g,a,[reply(g,'Commande inconnue. Essayez etat ou verrouiller B2 B3.'),notify(g),sound(g,'0.7')],'else');layout(g,e)
    g,e=fresh('RunDoorCommand');arg=gval(g,'DoorCode');want=src(e,'Wanted')
    a=e;p='then'
    for x in edges:
        codes=['b'+i+' b'+j for i,j in (x,x[::-1])]
        a=seq(a,branch(g,anyof(g,[eq(g,arg,v) for v in codes])),p);p='else'
        n=selfcall(g,{'23':'SetDoorLocked','34':'SetExitDoorLocked'}.get(x,'Lock'+x));put(n,'Wanted',want)
        ok=calc(g,'EqualEqual_BoolBool',A=sv(g,doorvar(x)),B=want)
        state=choice(g,want,'verrouillée','ouverte')
        msg=choice(g,ok,concat(g,'B'+x[0]+'–B'+x[1]+' · ',state),'Refus · énergie insuffisante ou nuit terminée.')
        go(g,a,[n,reply(g,as_text(g,msg)),notify(g)])
    go(g,a,[reply(g,'Porte inconnue. Exemple : verrouiller B2 B3'),notify(g),sound(g,'0.7')],'else');layout(g,e)
    g,e=fresh('ReportState')
    msg=concat(g,'Énergie ',integer(g,calc(g,'Round',A=sv(g,'Energy'))),' · Verrous actifs :')
    for x in edges:msg=concat(g,msg,choice(g,sv(g,doorvar(x)),' B'+x[0]+'-B'+x[1],''))
    msg=choice(g,anyof(g,[sv(g,doorvar(x)) for x in edges]),msg,concat(g,msg,' aucun'))
    go(g,e,[reply(g,as_text(g,msg)),notify(g)]);layout(g,e)
if __name__=='__main__':
    mail();run();save(gm);print('LK saved commands and mail')

