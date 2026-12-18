import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
F=lambda n:u.find_object(tree,n)
def font(n,size):
    w=F(n);f=w.get_editor_property('font');f.set_editor_property('size',float(size));w.set_editor_property('font',f)
def vis(n,v):F(n).set_editor_property('visibility',v)
C=u.SlateVisibility.COLLAPSED
def auto(slot):
    s=u.SlateChildSize();s.set_editor_property('size_rule',u.SlateSizeRule.AUTOMATIC);slot.set_editor_property('size',s)
def fillv(slot):
    s=u.SlateChildSize();s.set_editor_property('value',1.0);s.set_editor_property('size_rule',u.SlateSizeRule.FILL);slot.set_editor_property('size',s)
# 1. masquer : panneau PORTES (aucune logique ne le re-affiche), aide d'energie
vis('MapPanel',C);vis('EnergyHint',C)
# 2. Briefing : la logique (RefreshStory) le re-affiche avant la nuit ; on le range dans RightColumn (dans MainColumns, collapse)
rc=F('RightColumn');r3=F('Right3D')
F('Briefing').remove_from_parent();rc.add_child(F('Briefing'))
# 3. InboxPanel (appels radio) : sort de MainColumns, juste au-dessus de RadioPanel dans Right3D
F('InboxPanel').remove_from_parent();F('RadioPanel').remove_from_parent()
sl=r3.add_child(F('InboxPanel'));auto(sl);sl.set_padding(u.Margin(0,0,0,12))
sl=r3.add_child(F('RadioPanel'));fillv(sl)
# 4. aide courte
F('RadioHelp').set_text('Terminal : Tab pour écrire, ex. ferme B2 B3');font('RadioHelp',20)
# 5. polices lisibles de loin
for n,s in [('EnergyReadout',36),('ClockReadout',36),('EnergyTitle',22),('GroupReadout',30),('SecondReadout',30),('NightOutcome',28),('SurvivorsTitle',30),
            ('RadioReadout',28),('TransmitLabel',34),('SecondLabel',34),('InboxTitle',30),('CallPrompt',28),('CallFeedback',26),('RelayReadout',24),
            ('Reply1',24),('Reply2',24),('Reply3',24),('StoryResult',28),('EvacEndCaption',26),('NetworkEndCaption',26),('ReplayLabel',28),('ExitDoorCaption',20),('TerminalResult',22)]:
    font(n,s)
for n in ('TransmitMove','TransmitSecond'):
    sl=F(n).get_editor_property('slot')
    try:sl.set_padding(u.Margin(0,8,0,8))
    except Exception as e:print('LK pad',n,e)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
