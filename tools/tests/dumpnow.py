import unreal as u,os
B=u.BlueprintEditorLibrary;G=u.BlueprintGraphEditor
out=open(os.path.join(os.environ['TEMP'],'audit','bp_dump_now.txt'),'w',encoding='utf-8')
def W(s):out.write(s+'\n')
names=['GM_Lockdown','GS_Lockdown','PC_Lockdown','BP_FPPawn','BP_DoorLever','BP_WallScreen','BP_RadioHandset','BP_Breaker','BP_Survivor','BP_ZoneLight','BP_Door','BP_ZoneVolume','WBP_Intro','WBP_End','WBP_Main3D']
for n in names:
    path=('/Game/UI/' if n.startswith('WBP') else '/Game/Blueprints/')+n
    b=u.load_asset(path)
    W('######## '+n)
    try:W('VARS '+', '.join(str(x) for x in B.list_member_variable_names(b)))
    except Exception as e:W('vars err %s'%e)
    try:gn=[str(x) for x in B.list_graph_names(b)]
    except Exception as e:
        W('gn err %s'%e);gn=['EventGraph']
    W('GRAPHS '+', '.join(gn))
    for g in gn:
        try:ge=G.get_graph_editor_by_name(b,g)
        except Exception as e:W('  graph err %s %s'%(g,e));continue
        if not ge:continue
        W('==== graph '+g)
        try:nodes=ge.list_all_nodes()
        except Exception as e:W('  nodes err %s'%e);continue
        for nd in nodes:
            t=str(nd.get_node_title()).replace('\n',' | ')
            info=[]
            for p in nd.list_input_pins():
                try:
                    pn=str(p.get_pin_name());pv=str(p.get_pin_value())
                    if pv and pn not in('execute','self') and pv not in('None','0','0.0','false'):info.append('%s=%s'%(pn,pv.replace('\n','\\n')))
                except Exception:pass
            prev=[]
            try:
                ex=nd.find_execute_pin()
                if ex.is_valid():prev=[q.get_owning_node().get_name() for q in ex.list_connected_pins()]
            except Exception:pass
            W('  %s [%s] <-%s %s'%(nd.get_name(),t,prev,' ; '.join(info)))
out.close()
u.SystemLibrary.quit_editor()

