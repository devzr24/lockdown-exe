import unreal as u,re
A=u.EditorAssetLibrary
if not A.does_asset_exist('/Game/UI/WBP_Main3D'):A.duplicate_asset('/Game/UI/WBP_Main','/Game/UI/WBP_Main3D')
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
names="RootCanvas MainColumns LeftColumn RightColumn Briefing ShiftTitle StoryResult EndingPanel EnergyPanel EnergyTitle EnergyContents EnergyGauge EnergyReadout EnergyHint SurvivorsPanel SurvivorsTitle SurvivorsContents GroupReadout RadioPanel RadioTitle RadioContents RadioReadout CallColumn CallPrompt CallFeedback InboxPanel InboxTitle MailColumn MapPanel MapTitle MapContents WingViews ZoneViewPanel ZoneViewTitle TerminalPanel TerminalTitle ConsoleColumn ConsoleLayout ConsoleBar ConsoleInput ConsoleReply TerminalResult ReduceFxButton ReduceFxLabel GuideStart GuideStartCaption FreeStart FreeStartCaption ClockReadout RelayReadout SecondReadout DoorLegend DoorCaption DoorTestRow HeaderRow FooterRow Img_Background Img_OverlayFx Img_OverlayWear Replay ReplayLabel LockRow12 LockRow36 LockRow56 Lock12 Lock15 Lock36 Lock45 Lock56 Label12 ExitDoorCaption ExitDoorOrder DoorB2B3 DoorB3B4 TransmitLabel TransmitOrder TransmitMove Answer1 Reply1 Watch1 ViewB1 OrderWatch1 MailItem1 MailLabel1 MailTitle MailCount SendLine SendCaption Accueil Couloir NetworkEnd EvacEnd FxRunning".split()
for n in names:
    w=u.find_object(tree,n)
    if not w:print('LK -',n);continue
    c=w.get_class().get_name();s=str(w.get_editor_property('visibility')).split('.')[-1]
    extra=''
    if c=='TextBlock':
        try:extra=' txt=%r sz=%s'%(str(w.get_editor_property('text'))[:40],w.get_editor_property('font').get_editor_property('size'))
        except Exception as e:extra=' '+str(e)[:40]
    sl=w.get_editor_property('slot');sc=sl.get_class().get_name() if sl else ''
    pos=''
    if sc=='CanvasPanelSlot':pos=' pos=%s size=%s anch=%s'%(sl.get_editor_property('position'),sl.get_editor_property('size'),sl.get_editor_property('layout_data').get_editor_property('anchors') if False else '')
    print('LK',n,c,s,sc,extra,pos)
print('LK saved',A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
