import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
def F(n):return u.find_object(tree,n)
root=F('RootCanvas')
def box(cls,name):return u.new_object(cls,tree,name)
def fill(slot,v=1.0,pad=(8,8,8,8),ha=None,va=None):
    s=u.SlateChildSize();s.set_editor_property('value',v);s.set_editor_property('size_rule',u.SlateSizeRule.FILL)
    slot.set_editor_property('size',s);slot.set_editor_property('padding',u.Margin(*pad))
def auto(slot,pad=(8,8,8,8)):
    s=u.SlateChildSize();s.set_editor_property('size_rule',u.SlateSizeRule.AUTOMATIC);slot.set_editor_property('size',s);slot.set_editor_property('padding',u.Margin(*pad))
shell=box(u.VerticalBox,'Shell3D');sl=root.add_child(shell)
ad=u.AnchorData();ad.set_editor_property('offsets',u.Margin(0,0,0,0));an=u.Anchors();an.set_editor_property('minimum',u.Vector2D(0,0));an.set_editor_property('maximum',u.Vector2D(1,1));ad.set_editor_property('anchors',an)
sl.set_editor_property('layout_data',ad)
top=box(u.HorizontalBox,'Top3D');body=box(u.HorizontalBox,'Body3D');foot=box(u.HorizontalBox,'Foot3D')
auto(shell.add_child(top),(24,16,24,8));fill(shell.add_child(body),1,(16,8,16,8));auto(shell.add_child(foot),(16,8,16,16))
left=box(u.VerticalBox,'Left3D');right=box(u.VerticalBox,'Right3D')
fill(body.add_child(left),0.42,(8,0,8,0));fill(body.add_child(right),0.58,(8,0,8,0))
# top bar
for n,v in (('ShiftTitle',1),('ClockReadout',0),('EnergyPanel',0)):
    w=F(n)
    if w:
        s=top.add_child(w)
        (fill if v else auto)(s) if v==1 else auto(s,(20,0,20,0))
# left: doors, survivors
for n,v in (('MapPanel',1.2),('SurvivorsPanel',0.8)):
    w=F(n);s=left.add_child(w);fill(s,v,(0,0,0,12))
# right: briefing/ending, radio
for n,v in (('Briefing',1.2),('EndingPanel',0.6),('RadioPanel',1.0)):
    w=F(n);s=right.add_child(w);fill(s,v,(0,0,0,12))
w=F('TerminalPanel');s=foot.add_child(w);fill(s,1,(0,0,0,0))
for n in ('MainColumns','InboxPanel','ZoneViewPanel'):
    w=F(n)
    if w:w.set_editor_property('visibility',u.SlateVisibility.COLLAPSED)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
