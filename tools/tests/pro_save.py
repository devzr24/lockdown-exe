# pro_step2.py avec sauvegarde de la carte.
import os
os.environ["PRO_SAVE"] = "1"
L4 = next(d for d in (os.path.join(os.environ['LOCK_AUTHOR'], '..', x) for x in ('lockdown_s4', 'tests')) if os.path.exists(d + '/pro_step2.py'))
exec(open(L4 + "/pro_step2.py", encoding="utf-8").read())
