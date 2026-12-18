import unreal as u,os
A=u.EditorAssetLibrary;B=u.BlueprintEditorLibrary;G=u.BlueprintGraphEditor
def bp(key):
    return u.load_asset('/Game/UI/WBP_Main' if key=='W' else '/Game/Blueprints/'+key+'_Lockdown')
gs=bp('GS');gm=bp('GM');pc=bp('PC');w=bp('W')
def graph(b,n='EventGraph'):return G.get_graph_editor_by_name(b,n)
def inp(n,p):return n.find_input_pin(p)
def out(n,p):return n.find_output_pin(p)
def link(a,b):
    assert a.is_valid() and b.is_valid() and a.try_create_connection(b),(a,b)
def wire(a,p,b,q):link(out(a,p),inp(b,q))
def seq(a,b,p='then'):wire(a,p,b,'execute');return b
def val(n,p,v):
    pin=inp(n,p);assert pin.is_valid() and pin.set_pin_value(str(v)),(n.get_node_title(),p,v)
def call(g,f):
    n=g.add_call_function_node(f);assert n,f;return n
def new(g,s):
    n=g.create_node_from_name(s,(0,0),[]);assert n,s;return n
def pins(n):
    return [(str(p.get_pin_name()),p.get_pin_type_display_string()) for p in n.list_all_pins()]
def save(b):
    assert B.compile_blueprint(b),b.get_name()
    assert A.save_loaded_asset(b,False)
def assetpath(b):return b.generated_class().get_path_name()
def setv(g,n,owner=None):return g.add_set_member_variable_node(n,assetpath(owner) if owner else '')
def getv(g,n,owner=None):return g.add_get_member_variable_node(n,assetpath(owner) if owner else '')
def loc(n,x,y):n.set_node_pos((x,y));return n
def func(b,name):return G.create_and_edit_function_graph(b,name)
def yfunc(b,name):return assetpath(b)+':'+name
def getter(g,b):
    n=call(g,'/Script/Engine.GameplayStatics:GetActorOfClass');val(n,'ActorClass',assetpath(b));return n

