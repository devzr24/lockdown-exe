import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from radio import *
from morale_ui import widget,create,text,tail
def design():
    if widget('CallPrompt'):return
    panel=widget('InboxPanel');print('LK',panel,panel.get_all_children())
    title=widget('InboxTitle');title.remove_from_parent()
    col=create(u.VerticalBox,'CallColumn',panel);col.add_child(title);title.set_text('RADIO · APPELS')
    text('CallPrompt','',col,True).set_auto_wrap_text(True)
    for i in '123':
        b=create(u.Button,'Answer'+i,col,True)
        t=text('Reply'+i,'',b,True);t.set_auto_wrap_text(True)
    text('CallFeedback','',col,True).set_auto_wrap_text(True)
    text('RelayReadout','',col,True)
    assert B.compile_blueprint(w)
def as_text(g,value):
    t=call(g,'/Script/Engine.KismetTextLibrary:Conv_StringToText');put(t,'InString',value);return src(t,'ReturnValue')
def display():
    g=graph(w,'DisplayCall');clean(g);e=entry(g)
    def label(n,t):return ui(g,'TextBlock','SetText',widgetmember(g,n),InText=t)
    def select(condition,y,n):return calc(g,'SelectString',A=y,B=n,bPickA=condition)
    data=unpack(g,sv(g,'CurrentCall'))
    def amount(key,pre,post):
        ref=getv(g,key,gm);put(ref,'self',gval(g,'Rules'))
        return strcall(g,'BuildString_Int',Prefix=pre,InInt=calc(g,'Round',A=src(ref,key)),Suffix=post)
    def concat(x,y):return strcall(g,'Concat_StrStr',A=x,B=y)
    pending=both(g,sv(g,'CallPending'),not_(g,sv(g,'Finished')))
    prompt=select(pending,data['Text'],select(sv(g,'Finished'),'Fin de transmission','En veille'))
    steps=[label('CallPrompt',as_text(g,prompt)),label('CallFeedback',sv(g,'CallResult')),label('RelayReadout',textint(g,sv(g,'RelayCount'),'Signaux relayés · '))]
    for i in '123':
        code=data['Consequence'+i]
        support=concat(amount('RadioMoraleGain',' · +',' moral'),amount('RadioEnergyCost',' / −',' énergie'))
        suffix=select(eq(g,code,'Relay'),amount('RelayCost',' · −',' énergie'),select(eq(g,code,'Reserve'),amount('BackupEnergy',' · +',' énergie'),select(eq(g,code,'Support'),support,'')))
        steps.append(label('Reply'+i,as_text(g,concat(data['Choice'+i],suffix))))
        show=ui(g,'Widget','SetVisibility',widgetmember(g,'Answer'+i))
        vis=branch(g,pending)
        val(show,'InVisibility','Visible')
        hide=ui(g,'Widget','SetVisibility',widgetmember(g,'Answer'+i),InVisibility='Collapsed')
        steps.append((vis,show,hide))
    a=e
    for item in steps:
        if isinstance(item,tuple):
            vis,show,hide=item
            if isinstance(a,tuple):
                for prev in a:seq(prev,vis)
            else:seq(a,vis)
            seq(vis,show);seq(vis,hide,'else');a=(show,hide)
        else:
            if isinstance(a,tuple):
                for prev in a:seq(prev,item)
            else:seq(a,item)
            a=item
    layout(g,e)
    g=graph(w,'RefreshGroups')
    if not any(n.get_node_title()=='DisplayCall' for n in g.list_all_nodes()):
        n=seq(tail(entry(g)),call(g,yfunc(w,'DisplayCall')));loc(n,2600,0)
def binds():
    g=graph(w)
    for i in '123':
        if any(n.get_node_title()=='AnswerCall'+i for n in g.list_all_nodes()):continue
        ev=g.add_custom_event_node('AnswerCall'+i)
        sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
        for kind,event,y in [('AddDelegate','Construct',0),('RemoveDelegate','Destruct',1900)]:
            n=paste(g,kind,sig);v=widgetmember(g,'Answer'+i);put(n,'self',v);wire(ev,'OutputDelegate',n,'Delegate');seq(tail(g.find_event_node(event)),n);loc(n,9600+int(i)*450,y);loc(v[0],9480+int(i)*450,y+230)
        req=selfcall(g,'ApplyChoice');ref=gval(g,'Rules');put(req,'self',ref);val(req,'Choice',i);seq(ev,req);y=9500+int(i)*400;loc(ev,0,y);loc(req,550,y);loc(ref[0],300,y+160)
if __name__=='__main__':
    design();display();binds();save(w);print('LK UI ready')

