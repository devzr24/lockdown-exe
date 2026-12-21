import unreal as u,os
w=u.load_asset('/Game/UI/WBP_Hud');o=open(os.path.join(os.environ['TEMP'],'hud27.txt'),'w',encoding='utf-8')
for n in ['ObjectiveText','TimeText','SavedText','EnergyText','G1Line','G2Line','SubtitleText']:
    t=u.find_object(w,'WidgetTree.'+n)
    if not t:o.write(n+' absent\n');continue
    s=t.slot;a=s.get_anchors();o.write('%s anchors(%.2f,%.2f)-(%.2f,%.2f) pos(%.0f,%.0f) size(%.0f,%.0f) align(%.1f,%.1f)\n'%(n,a.minimum.x,a.minimum.y,a.maximum.x,a.maximum.y,s.get_position().x,s.get_position().y,s.get_size().x,s.get_size().y,s.get_alignment().x,s.get_alignment().y))
o.close();u.SystemLibrary.quit_editor()
