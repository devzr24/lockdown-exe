import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from lib import *
from structure import native,fn,P,E,re
def refresh():
    dll=(E/'UnrealEditor-BlueprintGraph.dll').read_bytes()
    keys=[b'?Get@FBlueprintActionDatabase@',b'?RefreshAssetActions@FBlueprintActionDatabase@',b'?RefreshClassActions@FBlueprintActionDatabase@']
    syms=[re.search(re.escape(k)+rb'[^\0]{1,180}\x00',dll)[0][:-1].decode() for k in keys]
    db=fn('BlueprintGraph',syms[0],P)()
    for o in [gs,w,gm,pc,u.load_asset('/Game/Data/S_Balance')]:
        fn('BlueprintGraph',syms[1],None,P,P)(db,native(o))
    return db
if __name__=='__main__':
    refresh()
    g=graph(gs); h=graph(w)
    for ge in [g,h]:
        ops=ge.list_available_nodes([])
        print('LK '+str([str(s) for s in ops if any(k in str(s).lower().replace('_','') for k in ['statechanged','state changed','sbalance','s balance','gslockdown','gs lockdown'])][:50]))

