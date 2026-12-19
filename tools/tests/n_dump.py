import unreal as u,os
G=u.BlueprintGraphEditor;B=u.BlueprintEditorLibrary
F=open(os.path.join(os.environ['TEMP'],'lockdown_s4','n_dump.txt'),'w',encoding='utf-8')
for n,gname in (('BP_DoorLever','Refresh'),('BP_RadioHandset','Refresh')):
    b=u.load_asset('/Game/Blueprints/'+n);ge=G.get_graph_editor_by_name(b,gname);F.write('#### %s %s\n'%(n,gname))
    for nd in ge.list_all_nodes():
        info=[]
        for p in nd.list_input_pins():
            try:
                pv=str(p.get_pin_value())
                if pv and str(p.get_pin_name()) not in('execute','self') and pv not in('None','0','0.0','false'):info.append('%s=%s'%(p.get_pin_name(),pv.replace('\n','\\n')[:90]))
            except Exception:pass
        F.write('  %s [%s] %s\n'%(nd.get_name(),str(nd.get_node_title()).replace('\n','|'),' ; '.join(info)))
F.close();u.SystemLibrary.quit_editor()
