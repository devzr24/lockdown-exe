import unreal as u, ctypes as c, os,re,csv,json
from pathlib import Path
E=Path(u.Paths.convert_relative_path_to_full(u.Paths.engine_dir()))/'Binaries/Win64'
P=c.c_void_p
def fn(mod,name,ret,*args):
    lib=c.WinDLL(str(E/('UnrealEditor-'+mod+'.dll')))
    f=getattr(lib,name); f.restype=ret; f.argtypes=args; return f
class TextArg(c.Structure):
    _fields_=[('data',c.c_wchar_p),('count',c.c_int32),('capacity',c.c_int32)]
def txt(s): return TextArg(s,len(s)+1,len(s)+1)
lookup=fn('CoreUObject','?StaticFindObject@@YAPEAVUObject@@PEAVUClass@@PEAV1@V?$TStringView@_W@@W4EFindObjectFlags@@@Z',P,P,P,TextArg,c.c_int)
def native(o):
    s=o.get_path_name(); p=lookup(None,None,TextArg(s,len(s),0),0); assert p,s; return p
def make_type(name):
    nm=c.create_string_buffer(32); pin=c.create_string_buffer(256)
    fn('Core','??0FName@@QEAA@PEB_W@Z',P,P,c.c_wchar_p)(nm,name)
    fn('BlueprintEditorLibrary','?GetBasicTypeByName@UBlueprintEditorLibrary@@SA?AUFEdGraphPinType@@VFName@@@Z',P,P,P)(pin,nm)
    return pin
add=fn('UnrealEd','?AddVariable@FStructureEditorUtils@@SA_NPEAVUUserDefinedStruct@@AEBUFEdGraphPinType@@@Z',c.c_bool,P,P)
rename=fn('UnrealEd','?RenameVariable@FStructureEditorUtils@@SA_NPEAVUUserDefinedStruct@@AEBVFString@@1@Z',c.c_bool,P,c.POINTER(TextArg),c.POINTER(TextArg))
def desc(obj):
    return u.JsonObjectGraphFunctionLibrary.stringify([obj],())
def members(obj):
    j=desc(obj)
    return re.findall(r'"FriendlyName"\s*:\s*"([^"]+)"',j)
def make():
    tools=u.AssetToolsHelpers.get_asset_tools()
    asset=tools.create_asset('S_Balance','/Game/Data',u.UserDefinedStruct,u.StructureFactory())
    assert asset
    ptr=native(asset); initial=members(asset); print('LK initial '+str(initial))
    if not initial: print('LK '+desc(asset)[:1800]);raise RuntimeError('fields')
    rt=make_type('real')
    path=Path(os.environ['LOCK_PROJECT']).parents[1]/'data/DT_Balance.csv'
    fields=next(csv.reader(path.open()))[1:]
    for field in fields:
        old=set(members(asset)); assert add(ptr,rt)
        new,=set(members(asset))-old
        assert rename(ptr,c.byref(txt(new)),c.byref(txt(field)))
    j=desc(asset)
    Path(os.environ['LOCK_AUTHOR'],'struct.json').write_text(j)
    print('LK '+j[:750])
if __name__=='__main__':make()

