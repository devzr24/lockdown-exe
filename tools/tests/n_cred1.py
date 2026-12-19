import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from ui import *
w=u.load_asset('/Game/UI/WBP_End')
g=graph(w,'Refresh')
n=[x for x in g.list_all_nodes() if x.get_name()=='K2Node_CallFunction_36'][0]
cr='CRÉDITS · Modèles 3D CC BY 4.0 : CRT Monitor, James.Harness · Modular Industrial Electrical Switchboard, readmftah517 · Sci-Fi Walkie-Talkie, CraigG124 · CC0 - Lever, plaggy · Server Rack, Full Barrel Productions · Hospital Trolley, creative_beast. Bureau : 90s Stylized Office, ilyagum (Fab). Moteur : Unreal Engine.'
val(n,'InText',cr)
print('LK now',str(inp(n,'InText').get_pin_value())[:300])
assert B.compile_blueprint(w);save(w);print('LK n_cred1 done')
u.SystemLibrary.quit_editor()
