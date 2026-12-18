import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from structure import *
from lib import *
import uuid
def exp(mod,prefix):
    data=(E/('UnrealEditor-'+mod+'.dll')).read_bytes();return re.search(re.escape(prefix.encode())+rb'[^\x00]{1,800}\x00',data)[0][:-1].decode()
imp=fn('UnrealEd',exp('UnrealEd','?ImportNodesFromText@FEdGraphUtilities@'),None,P,c.POINTER(TextArg),P)
def paste(g,kind,props):
    ident='K2Node_'+kind+'_'+uuid.uuid4().hex[:10]
    s=f'Begin Object Class=/Script/BlueprintGraph.K2Node_{kind} Name="{ident}"\n'+props+'\nNodeGuid='+uuid.uuid4().hex.upper()+'\nEnd Object'
    imp(native(g.get_graph()),c.byref(txt(s)),c.create_string_buffer(1024))
    n=next(n for n in g.list_all_nodes() if n.get_name()==ident)
    return n
if __name__=='__main__':
    g=graph(gs)
    for kind,props in [('CallDelegate','DelegateReference=(MemberName="OnStateChanged",bSelfContext=True)'),('BreakStruct','StructType="/Game/Data/S_Balance.S_Balance"'),('AddDelegate','DelegateReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass\'/Game/Blueprints/GS_Lockdown.GS_Lockdown_C\'",MemberName="OnStateChanged")')]:
        n=paste(g,kind,props)
        print('LK '+str(pins(n)))

