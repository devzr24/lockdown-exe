# Enchaine des scripts d'ecriture dans une seule instance (les ecritures simultanees se verrouillent). S=a.py,b.py ; s'arrete au premier echec.
import unreal as u,os,sys,traceback
A_=os.environ['LOCK_AUTHOR'];sys.path.insert(0,A_)
for f in os.environ['S'].split(','):
    p=os.path.join(A_,f)
    if not os.path.exists(p):p=os.path.join(os.path.dirname(A_),'t',f)
    try:exec(compile(open(p,encoding='utf-8').read().replace('u.SystemLibrary.quit_editor()','pass'),p,'exec'),{'__name__':'__main__','__file__':p})
    except Exception:
        for l in traceback.format_exc().split('\n'):print('LK FAIL',f,l)
        break
u.SystemLibrary.quit_editor()
