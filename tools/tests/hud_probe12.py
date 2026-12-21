import os,unreal as u
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','hud_probe12.txt'),'w',encoding='utf-8')
w=u.load_asset('/Game/UI/WBP_Hud')
names=['ObjectiveText','SubtitleText','TimeText','G1Line','G2Line','EnergyText','EnergyHint','EnergyGauge','ClockReadout','GroupReadout','HintText','StatusBanner','Banner','SavedText','CountText','BannerText','ProgressBar','ManualBar']
for n in names:
    x=u.find_object(w,'WidgetTree.'+n)
    if not x:
        continue
    info=''
    try:
        s=x.slot
        try:
            a=s.get_anchors();info='anch=(%.2f,%.2f,%.2f,%.2f) pos=%s size=%s al=%s'%(a.minimum.x,a.minimum.y,a.maximum.x,a.maximum.y,s.get_position(),s.get_size(),s.get_alignment())
        except Exception:
            info='slot=%s'%s.get_class().get_name()
    except Exception:
        pass
    tx=''
    try:
        tx=repr(str(x.get_text()))[:70]
    except Exception:
        pass
    ex=''
    try:
        ex=' autowrap=%s wrapat=%s font=%s just=%s'%(x.get_editor_property('auto_wrap_text'),x.get_editor_property('wrap_text_at'),x.get_editor_property('font').size,x.get_editor_property('justification'))
    except Exception:
        pass
    try:
        vis=x.get_visibility()
    except Exception:
        vis=''
    out.write('%s [%s] vis=%s %s%s | %s\n'%(n,x.get_class().get_name(),vis,info,ex,tx))
# tous les objets enfants nommes du WidgetTree
try:
    for o in u.EditorAssetLibrary.find_package_referencers_for_asset('/Game/UI/WBP_Hud',False):
        pass
except Exception:
    pass
out.close();u.SystemLibrary.quit_editor()
