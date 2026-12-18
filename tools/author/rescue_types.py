import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from paste import *
from structure import *
from lib import *
def symbols(mod,start):
    data=(E/('UnrealEditor-'+mod+'.dll')).read_bytes()
    return [s.decode() for s in re.findall(re.escape(start.encode())+rb'[^\0]{1,450}(?=\0)',data)]
def build_types():
    print('LK types '+str(symbols('CoreUObject','?ImportText@UScriptStruct@')))
    print('LK text '+str(symbols('Core','?FromString@FText@@')))
    print('LK enum '+str(symbols('UnrealEd','?SetEnumeratorDisplayName@FEnumEditorUtils@')))
    print('LK init '+str(symbols('CoreUObject','?InitializeStruct@UScriptStruct@')))
    print('LK api '+str([x for x in dir(u.Enum) if any(k in x for k in ['display','value','name_by'])]))
if __name__=='__main__':build_types()

