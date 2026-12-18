import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from structure import *
A=u.EditorAssetLibrary
S='/Game/Data/S_Balance'
if not A.does_asset_exist(S):
    make()
    st=u.load_asset(S)
    value=next(iter(json.loads(desc(st))['__RootObjects'][0]['__StructuredData']['Data'].values()))['__PropertyGuid']
    guid=(c.c_uint32*4)(*[int(value[i:i+8],16) for i in range(0,32,8)])
    rm=fn('UnrealEd','?RemoveVariable@FStructureEditorUtils@@SA_NPEAVUUserDefinedStruct@@UFGuid@@@Z',c.c_bool,P,P)
    assert rm(native(st),guid) and len(members(st))==8
    assert A.save_loaded_asset(st,False)
else:st=u.load_asset(S)
if not A.does_asset_exist('/Game/Data/DT_Balance'):
    factory=u.DataTableFactory();factory.set_editor_property('struct',st)
    dt=u.AssetToolsHelpers.get_asset_tools().create_asset('DT_Balance','/Game/Data',u.DataTable,factory)
    csvpath=Path(os.environ['LOCK_PROJECT']).parents[1]/'data/DT_Balance.csv'
    assert dt.fill_from_csv_file(str(csvpath),st)
    assert A.save_loaded_asset(dt,False)
print('LK table '+str(u.load_asset('/Game/Data/DT_Balance').export_to_csv_string()))
B=u.BlueprintEditorLibrary; G=u.BlueprintGraphEditor
for name,parent in [('GS_Lockdown',u.GameStateBase),('PC_Lockdown',u.PlayerController),('GM_Lockdown',u.GameModeBase)]:
    path='/Game/Blueprints/'+name
    bp=u.load_asset(path) if A.does_asset_exist(path) else B.create_blueprint_asset_with_parent(path,parent)
    assert bp
    g=G.get_graph_editor_by_name(bp,'EventGraph')
    if name.startswith('GS'):
        for v,t in [('Energy','real'),('InitialEnergy','real'),('B3Infection','int'),('DoorLocked','bool'),('Ready','bool')]:
            if v not in map(str,B.list_member_variable_names(bp,False)):assert g.add_member_variable(v,B.get_basic_type_by_name(t),'')
        if 'OnStateChanged' not in map(str,B.list_event_dispatchers(bp)):assert B.add_event_dispatcher(bp,'OnStateChanged')
    assert B.compile_blueprint(bp) and A.save_loaded_asset(bp,False)
    if name.startswith('GM'):
        opts=g.list_available_nodes([])
        print('LK tools '+str([str(o) for o in opts if any(s in str(o).lower().replace(' ','') for s in ['getdatatablerow','breaks_balance','casttogs_lockdown','onstatechanged'])][:50]))
print('LK graph docs '+str([x for x in dir(G) if 'pin' in x or 'dispatcher' in x or 'cast' in x]))

