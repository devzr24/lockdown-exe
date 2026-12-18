import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from story import *
buttons=[('GuideStart','Verrouiller B2–B3 et commencer','BeginShift','Guided','true'),('FreeStart','Commencer sans aide','BeginShift','Guided','false'),('EvacEnd','Évacuer et préserver le serveur','ChooseEnding','Sacrifice','false'),('NetworkEnd','Sacrifier B6 et reprendre le réseau','ChooseEnding','Sacrifice','true')]
def design():
    if widget('Briefing'):return
    for k in ['MapPanel','ZoneViewPanel','RadioPanel','SurvivorsPanel','InboxPanel','TerminalPanel']:flag(widget(k))
    parent=widget('RightColumn')
    col=create(u.VerticalBox,'Briefing',parent,True)
    text('ShiftTitle','AVANT LA PRISE DE POSTE',col).set_color_and_opacity(widget('RadioTitle').get_editor_property('color_and_opacity'))
    for i,line in enumerate(['Le temps est arrêté. Deux groupes doivent rejoindre B4.','1. Fermez B2–B3 pour ralentir l’infection. À 3/3, une zone devient mortelle.','2. Laissez B3–B4 et B5–B4 ouvertes. Envoyez les deux ordres radio dès le départ.','3. Le moral indique les chances d’obéir. Rassurer les groupes améliore ces chances.','Après l’évacuation, gérez l’énergie jusqu’à l’aube.']):
        text('GuideLine'+str(i),line,col).set_auto_wrap_text(True)
    text('GuideCost','',col,True).set_auto_wrap_text(True)
    end=create(u.VerticalBox,'EndingPanel',parent,True);text('StoryResult','',end,True).set_auto_wrap_text(True)
    for k,caption,method,param,v in buttons:
        button=create(u.Button,k,col if method=='BeginShift' else end,True);button.set_background_color(u.LinearColor(0.055,0.24,0.155,1))
        text(k+'Caption',caption,button)
    assert B.compile_blueprint(w)
def show():
    g=graph(w,'RefreshStory');clean(g);e=entry(g)
    def enabled(k,v):return ui(g,'Widget','SetIsEnabled',widgetmember(g,k),bInIsEnabled=v)
    def label(k,t):return ui(g,'TextBlock','SetText',widgetmember(g,k),InText=t)
    def amt(k):
        n=getv(g,k,gm);put(n,'self',gval(g,'Rules'));return integer(g,calc(g,'Round',A=src(n,k)))
    guide=concat(g,'Départ guidé · ',amt('DoorEnergyCost'),' unités pour ',amt('DoorHoldSeconds'),' s. Relayer ',integer(g,sv(g,'RequiredSignals')),' signaux débloque un choix à l’aube.')
    progress=concat(g,'Signaux relayés · ',integer(g,sv(g,'RelayCount')),' / ',integer(g,sv(g,'RequiredSignals')))
    a=go(g,e,[label('GuideCost',as_text(g,guide)),label('StoryResult',sv(g,'Epilogue')),label('RelayReadout',as_text(g,progress))]+[enabled(k,sv(g,'ShiftStarted')) for k in ['MapPanel','ZoneViewPanel','RadioPanel','SurvivorsPanel','TerminalPanel']]+[enabled('ReplayNight',both(g,sv(g,'Finished'),not_(g,sv(g,'FinalDecision'))))])
    prev=[a]
    for k,v in [('Briefing',not_(g,sv(g,'ShiftStarted'))),('InboxPanel',both(g,sv(g,'ShiftStarted'),not_(g,sv(g,'Finished')))),('EndingPanel',sv(g,'Finished')),('EvacEnd',sv(g,'FinalDecision')),('NetworkEnd',sv(g,'FinalDecision'))]:
        b=branch(g,v)
        for n in prev:seq(n,b)
        prev=[seq(b,ui(g,'Widget','SetVisibility',widgetmember(g,k),InVisibility=vis),p) for vis,p in [('Visible','then'),('Collapsed','else')]]
    layout(g,e)
    g=graph(w,'RefreshGroups')
    if not any(n.get_node_title()=='RefreshStory' for n in g.list_all_nodes()):loc(seq(tail(entry(g)),call(g,yfunc(w,'RefreshStory'))),3500,0)
def bindstory():
    g=graph(w)
    for i,(key,caption,method,param,value) in enumerate(buttons):
        if any(n.get_node_title()=='Select'+key for n in g.list_all_nodes()):continue
        ev=g.add_custom_event_node('Select'+key);sig='DelegateReference=(MemberParent="/Script/CoreUObject.Class\'/Script/UMG.Button\'",MemberName="OnClicked")'
        for kind,when,h in [('AddDelegate','Construct',0),('RemoveDelegate','Destruct',1900)]:
            n=paste(g,kind,sig);v=widgetmember(g,key);put(n,'self',v);wire(ev,'OutputDelegate',n,'Delegate');seq(tail(g.find_event_node(when)),n);loc(n,15500+i*450,h);loc(v[0],15450+i*450,h+220)
        req=selfcall(g,method);ref=gval(g,'Rules');put(req,'self',ref);val(req,param,value);seq(ev,req);y=16000+i*440;loc(ev,0,y);loc(req,550,y);loc(ref[0],300,y+160)
if __name__=='__main__':
    design();show();bindstory();save(w);print('LK briefing and ending UI saved')

