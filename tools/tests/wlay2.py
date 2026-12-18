import unreal as u
A=u.EditorAssetLibrary
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
F=lambda n:u.find_object(tree,n)
top=F('Top3D');brief=F('Briefing')
def auto(slot,pad):
    s=u.SlateChildSize();s.set_editor_property('size_rule',u.SlateSizeRule.AUTOMATIC);slot.set_editor_property('size',s);slot.set_editor_property('padding',u.Margin(*pad))
def fillv(slot,v):
    s=u.SlateChildSize();s.set_editor_property('value',v);s.set_editor_property('size_rule',u.SlateSizeRule.FILL);slot.set_editor_property('size',s);slot.set_editor_property('padding',u.Margin(0,0,0,6))
# remettre le titre dans le briefing
kids=[brief.get_child_at(i) for i in range(brief.get_children_count())]
st=F('ShiftTitle');brief.add_child(st)
for k in kids:
    if k!=st:brief.add_child(k)
print('LK brief',[k.get_name() for k in kids])
# bandeau : entete d'origine a gauche
hr=F('HeaderRow')
if hr:
    tk=[top.get_child_at(i) for i in range(top.get_children_count())]
    top.add_child(hr)
    for k in tk:
        if k!=hr:top.add_child(k)
    fillv(hr.get_editor_property('slot'),1)
    for k in tk:
        if k!=hr:auto(k.get_editor_property('slot'),(20,0,20,0))
    print('LK top',[k.get_name() for k in tk])
for n in ('FreeStartCaption','GuideStartCaption'):
    w=F(n)
    if w:
        f=w.get_editor_property('font');f.set_editor_property('size',30.0 if n.startswith('Guide') else 24.0);w.set_editor_property('font',f)
mc=F('MapContents')
if mc:
    t=u.WidgetTransform();t.set_editor_property('scale',u.Vector2D(1.7,1.7));mc.set_editor_property('render_transform',t);mc.set_editor_property('render_transform_pivot',u.Vector2D(0,0))
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
