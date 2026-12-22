import os
os.environ["EXIT_SAVE"]="1"
exec(open(os.environ["LOCK_AUTHOR"]+"/../tests/plq_carte.py",encoding="utf-8").read())
