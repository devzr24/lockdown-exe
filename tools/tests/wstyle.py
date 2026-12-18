import unreal as u
A=u.EditorAssetLibrary
if A.does_asset_exist('/Game/UI/WBP_Main3D'):A.delete_asset('/Game/UI/WBP_Main3D')
A.duplicate_asset('/Game/UI/WBP_Main','/Game/UI/WBP_Main3D')
wb=u.load_asset('/Game/UI/WBP_Main3D');tree=u.find_object(wb,'WidgetTree')
cand=open(r'%s/lockdown_s4/cand.txt'%__import__('os').environ['TEMP']).read().split()
TB=[];found={}
for n in cand:
    w=u.find_object(tree,n)
    if w:found[n]=w.get_class().get_name()
    if w and w.get_class().get_name()=='TextBlock':TB.append((n,w))
print('LK found',len(found),'TB',len(TB))
print('LK classes',sorted(set(found.values())))
def vis(n,v):
    w=u.find_object(tree,n)
    if w:w.set_editor_property('visibility',v)
for n in ('ZoneViewPanel','InboxPanel','ReduceFxButton'):vis(n,u.SlateVisibility.COLLAPSED)
titles={'EnergyTitle':'ÉNERGIE','SurvivorsTitle':'SURVIVANTS','RadioTitle':'RADIO','MapTitle':'PORTES · cochez pour verrouiller','TerminalTitle':'TERMINAL   '}
for n,t in titles.items():
    w=u.find_object(tree,n)
    if w:w.set_editor_property('text',u.Text(t) if hasattr(u,'Text') else t)
for n,w in TB:
    f=w.get_editor_property('font');s=f.get_editor_property('size')
    ns={16.0:24.0,18.0:28.0,22.0:38.0}.get(s,s*1.45)
    f.set_editor_property('size',ns);w.set_editor_property('font',f)
print('LK compile',u.BlueprintEditorLibrary.compile_blueprint(wb),A.save_loaded_asset(wb,False))
u.SystemLibrary.quit_editor()
