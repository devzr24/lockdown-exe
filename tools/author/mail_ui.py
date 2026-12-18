import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from console_rules import *
from wing_ui import flag
def design():
    if widget('ConsoleInput'):return
    parent=widget('TerminalPanel');title=widget('TerminalTitle');title.remove_from_parent()
    col=create(u.VerticalBox,'ConsoleColumn',parent)
    row=create(u.HorizontalBox,'ConsoleBar',col);row.add_child(title);title.set_text('[6] TERMINAL   ')
    edit=create(u.EditableTextBox,'ConsoleInput',row,True)
    edit.set_hint_text('verrouiller B2 B3')
    edit.set_editor_property('minimum_desired_width',330.0)
    button=create(u.Button,'SendLine',row,True);button.set_background_color(u.LinearColor(0.055,0.24,0.155,1));text('SendCaption',' Exécuter ',button)
    text('TerminalResult','',col,True).set_auto_wrap_text(True)
    mail=create(u.VerticalBox,'MailColumn',widget('LeftColumn'))
    title=text('MailTitle','[5] MESSAGERIE',mail,True);title.set_font(widget('RadioTitle').get_editor_property('font'));title.set_color_and_opacity(widget('RadioTitle').get_editor_property('color_and_opacity'))
    for i in '123456':
        item=create(u.Button,'MailItem'+i,mail,True);item.set_background_color(u.LinearColor(0.055,0.24,0.155,1));text('MailLabel'+i,'',item,True)
    body=text('ReadMessage','Sélectionnez un courriel.',mail,True);body.set_auto_wrap_text(True)
    assert B.compile_blueprint(w)
def update():
    g=graph(w,'RefreshMail');clean(g);e=entry(g)
    def show(key,value):return ui(g,'TextBlock','SetText',widgetmember(g,key),InText=value)
    a=go(g,e,[show('TerminalResult',sv(g,'ConsoleReply')),show('MailTitle',textint(g,sv(g,'MailCount'),'[5] MESSAGERIE · ',' / 6')),show('ReadMessage',sv(g,'MailBody'))])
    prev=[a]
    for i in '123456':
        label=show('MailLabel'+i,sv(g,'Subject'+i))
        for item in prev:seq(item,label)
        b=seq(label,branch(g,calc(g,'GreaterEqual_IntInt',A=sv(g,'MailCount'),B=i)))
        prev=[seq(b,ui(g,'Widget','SetVisibility',widgetmember(g,'MailItem'+i),InVisibility=v),p) for v,p in [('Visible','then'),('Collapsed','else')]]
    layout(g,e)
    g=graph(w,'RefreshGroups')
    if not any(n.get_node_title()=='RefreshMail' for n in g.list_all_nodes()):loc(seq(tail(entry(g)),call(g,yfunc(w,'RefreshMail'))),3050,0)
def bind():
    g=graph(w)
    for i,key in enumerate(['SendLine']+['MailItem'+k for k in '123456']+['ConsoleInput']):
        if any(n.get_node_title()=='Use'+key for n in g.list_all_nodes()):continue
        edit=key=='ConsoleInput';cls='EditableTextBox' if edit else 'Button';event='OnTextCommitted' if edit else 'OnClicked'
        sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.'+cls+'\'",MemberName="'+event+'")'
        ev=paste(g,'CustomEvent','CustomFunctionName="UseConsoleInput"\nCustomProperties UserDefinedPin (PinName="Text",PinType.PinCategory="text",PinType.bIsReference=True,PinType.bIsConst=True,DesiredPinDirection=EGPD_Output)\nCustomProperties UserDefinedPin (PinName="CommitMethod",PinType.PinCategory="byte",PinType.PinSubCategoryObject="/Script/CoreUObject.Enum\'/Script/SlateCore.ETextCommit\'",DesiredPinDirection=EGPD_Output)') if edit else g.add_custom_event_node('Use'+key)
        y=11000+i*550;loc(ev,0,y)
        for kind,when,h in [('AddDelegate','Construct',0),('RemoveDelegate','Destruct',1900)]:
            n=paste(g,kind,sig);v=widgetmember(g,key);put(n,'self',v);wire(ev,'OutputDelegate',n,'Delegate');seq(tail(g.find_event_node(when)),n);loc(n,11500+i*450,h);loc(v[0],11450+i*450,h+220)
        root=ev
        if edit:
            print('LK commit pins',pins(ev))
            if not out(ev,'CommitMethod').is_valid():continue
            root=seq(ev,branch(g,calc(g,'EqualEqual_ByteByte',A=src(ev,'CommitMethod'),B='1')));loc(root,500,y)
        mail=key.startswith('MailItem')
        action=selfcall(g,'ReadMail' if mail else 'Terminal')
        rules=gval(g,'Rules');put(action,'self',rules);loc(rules[0],830,y+170)
        if mail:val(action,'Index',key[-1])
        else:
            field=widgetmember(g,'ConsoleInput');loc(field[0],0,y+250)
            read=ui(g,'EditableTextBox','GetText',field);loc(read,300,y+230)
            conv=call(g,'/Script/Engine.KismetTextLibrary:Conv_TextToString');wire(read,'ReturnValue',conv,'InText');loc(conv,650,y+270)
            wire(conv,'ReturnValue',action,'Line')
        seq(root,action);loc(action,1100,y)
if __name__=='__main__':
    design();update();bind();save(w);print('LK ui saved')





