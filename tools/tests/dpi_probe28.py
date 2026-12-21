import unreal as u,os
o=open(os.path.join(os.environ['TEMP'],'dpi28.txt'),'w',encoding='utf-8')
s=u.UserInterfaceSettings.get_default_object()
o.write('rule %s\n'%s.get_editor_property('ui_scale_rule'))
c=s.get_editor_property('ui_scale_curve')
for k in c.editor_curve_data.keys if hasattr(c,'editor_curve_data') else []:o.write('key %s %s\n'%(k.time,k.value))
for t in (518,720,1080):o.write('scale %d %.3f\n'%(t,c.get_float_value(t)))
o.close();u.SystemLibrary.quit_editor()
