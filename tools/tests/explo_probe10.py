import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
import unreal as u
out=open(os.path.join(os.environ['TEMP'],'lockdown_s4','explo_probe10.txt'),'w',encoding='utf-8')
def W(s):out.write(str(s)+'\n')
gmb=bp('GM')
for gn in [str(x) for x in u.BlueprintEditorLibrary.list_graph_names(gmb)]:
    g=graph(gmb,gn)
    if not g:continue
    for nd in g.list_all_nodes():
        for p in nd.list_input_pins():
            try:
                pv=str(p.get_pin_value())
                if 'attente' in pv or 'confirm' in pv.lower():W('GM %s %s %s=%s'%(gn,nd.get_name(),p.get_pin_name(),pv))
            except Exception:pass
def walk(wd,d,n):
    try:
        sl=wd.slot;info=''
        try:info='anch=%s pos=%s size=%s align=%s'%(sl.get_anchors(),sl.get_position(),sl.get_size(),sl.get_alignment())
        except Exception:pass
        tx=''
        try:tx=str(wd.get_text())[:50]
        except Exception:pass
        W('%s%s%s [%s] %s | %s'%(n,' '*d,wd.get_name(),wd.get_class().get_name(),info,tx))
    except Exception as e:W('ERR '+str(e))
    try:
        for i in range(wd.get_children_count()):walk(wd.get_child_at(i),d+1,n)
    except Exception:pass
for n in ('WBP_Hud','WBP_Main3D'):
    wb=u.load_asset('/Game/UI/'+n);tree=u.find_object(wb,'WidgetTree');walk(u.find_object(tree,'Root'),0,n+' ')
ls=u.get_editor_subsystem(u.LevelEditorSubsystem);ea=u.get_editor_subsystem(u.EditorActorSubsystem)
ls.load_level('/Game/Maps/L_Night1_3D')
for a in ea.get_all_level_actors():
    if a.get_actor_label().startswith(('Ordre_','Compteur','Panneau')):
        for t in a.get_components_by_class(u.TextRenderComponent):
            W('ACT %s %s loc=%s rot=%s size=%s text=%s'%(a.get_actor_label(),t.get_name(),t.get_editor_property('relative_location'),t.get_editor_property('relative_rotation'),t.get_editor_property('world_size'),t.get_editor_property('text')))
        W('   at %s rot %s'%(a.get_actor_location(),a.get_actor_rotation()))
out.close();u.SystemLibrary.quit_editor()
