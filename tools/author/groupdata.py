import sys,os
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rescue_types import *
def pintext(text):
    obj=u.find_object(None,'/Script/Engine.EdGraphPinType')
    assert obj
    sp=native(obj); buf=c.create_string_buffer(512)
    fn('CoreUObject',exp('CoreUObject','?InitializeStruct@UScriptStruct@'),None,P,P,c.c_int)(sp,buf,1)
    k=next(s for s in symbols('CoreUObject','?ImportText@UScriptStruct@') if 'AEBVFString' in s)
    assert fn('CoreUObject',k,P,P,c.c_wchar_p,P,P,c.c_int,P,c.POINTER(TextArg),c.c_bool)(sp,text,buf,None,0,None,c.byref(txt('EdGraphPinType')),True)
    return buf
def schema(name,fields):
    path='/Game/Data/'+name
    if A.does_asset_exist(path):return u.load_asset(path)
    s=u.AssetToolsHelpers.get_asset_tools().create_asset(name,'/Game/Data',u.UserDefinedStruct,u.StructureFactory());ptr=native(s)
    first=next(iter(json.loads(desc(s))['__RootObjects'][0]['__StructuredData']['Data'].values()))['__PropertyGuid']
    for field,typ in fields:
        old=set(members(s));assert add(ptr,typ);new,=set(members(s))-old
        assert rename(ptr,c.byref(txt(new)),c.byref(txt(field)))
    guid=(c.c_uint32*4)(*[int(first[i:i+8],16) for i in range(0,32,8)])
    assert fn('UnrealEd',exp('UnrealEd','?RemoveVariable@FStructureEditorUtils@'),c.c_bool,P,P)(ptr,guid)
    assert members(s)==[x for x,t in fields]
    assert A.save_loaded_asset(s,False)
    return s
def build():
    path='/Game/Data/E_GroupStatus'
    if not A.does_asset_exist(path):
        en=u.AssetToolsHelpers.get_asset_tools().create_asset('E_GroupStatus','/Game/Data',u.UserDefinedEnum,u.EnumFactory())
        ep=native(en)
        for i,name in enumerate(['Alive','Moving','Dead','Evacuated']):
            fn('UnrealEd',exp('UnrealEd','?AddNewEnumeratorForUserDefinedEnum@'),None,P)(ep)
            t=c.create_string_buffer(64)
            fn('Core','?FromString@FText@@SA?AV1@PEB_W@Z',P,P,c.c_wchar_p)(t,name)
            assert fn('UnrealEd',exp('UnrealEd','?SetEnumeratorDisplayName@FEnumEditorUtils@'),c.c_bool,P,c.c_int,P)(ep,i,t)
        assert A.save_loaded_asset(en,False)
    en=u.load_asset(path)
    epin=pintext('(PinCategory="byte",PinSubCategoryObject="/Script/Engine.UserDefinedEnum\'/Game/Data/E_GroupStatus.E_GroupStatus\'")')
    s=schema('S_Group',[(n,make_type(t)) for n,t in [('Id','name'),('Size','int'),('ZoneId','name'),('Morale','real')]]+[('Status',epin)])
    print('LK group '+str(json.loads(desc(s))['__RootObjects'][0]['__StructuredData']['Data'])[:1100])
if __name__=='__main__':build()

