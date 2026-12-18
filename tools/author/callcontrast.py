import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from wing_ui import *
for name in ['TransmitMove','TransmitSecond','ReplayNight','Answer1','Answer2','Answer3']:
    widget(name).set_background_color(u.LinearColor(0.055,0.24,0.155,1))
for name in ['Reply1','Reply2','Reply3']:
    widget(name).set_auto_wrap_text(False)
save(w)
print('LK contrast saved')
