import unreal as u
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
for n in 'StatusBanner ConsoleTitle EnergyReadout ClockReadout EnergyTitle EnergyHint SurvivorsTitle GroupReadout SecondReadout ExitDoorCaption NightOutcome ReplayLabel InboxTitle CallPrompt Reply1 Reply2 Reply3 CallFeedback RelayReadout StoryResult EvacEndCaption NetworkEndCaption RadioTitle RadioReadout TransmitLabel SecondLabel RadioHelp TerminalTitle SendCaption TerminalResult ConsoleInput'.split():
    w=u.find_object(tree,n)
    if not w:print('LK -',n);continue
    try:
        f=w.get_editor_property('font') if hasattr(w,'get_editor_property') and n!='ConsoleInput' else None
    except Exception as e:f=None
    sz=f.get_editor_property('size') if f else '?'
    sl=w.get_editor_property('slot');pad=''
    try:pad=sl.get_editor_property('padding');pad=(pad.left,pad.top,pad.right,pad.bottom)
    except Exception:pass
    sz2=''
    try:
        s=sl.get_editor_property('size');sz2=(str(s.size_rule).split('.')[-1],s.value)
    except Exception:pass
    print('LK',n,sz,pad,sz2,str(w.get_editor_property('visibility')).split('.')[-1])
for l in (u.GameplayStatics.get_all_actors_of_class,):pass
u.SystemLibrary.quit_editor()
