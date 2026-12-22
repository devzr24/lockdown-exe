import unreal as u,os,json
r=u.AssetRegistryHelpers.get_asset_registry();r.search_all_assets(True)
o=u.AssetRegistryDependencyOptions(include_soft_package_references=True,include_hard_package_references=True,include_searchable_names=False,include_soft_management_references=False,include_hard_management_references=False)
seen=set();q=['/Game/Maps/L_Night1_3D','/Game/Maps/L_MainMenu']
while q:
    p=q.pop()
    if p in seen or not p.startswith('/Game/'):continue
    seen.add(p);q+= [str(x) for x in (r.get_dependencies(p,o) or [])]
R=os.environ['REAL']
def f(b,p):
    for e in('.uasset','.umap'):
        if os.path.exists(b+p[5:]+e):return b+p[5:]+e
    return None
C=os.environ['COPY'];new=[]
for p in sorted(seen):
    a=f(C,p);b=f(R,p)
    if not a:print('LK ABSENT copie',p);continue
    if not b or open(a,'rb').read()!=open(b,'rb').read():new.append(a[len(C):]);print('LK','modifie' if b else 'nouveau',a[len(C):],os.path.getsize(a)//1024,'Ko')
json.dump(new,open(os.environ['OUTF'],'w'),indent=0);print('LK PASS',len(new),sum(os.path.getsize(C+n) for n in new)//1048576,'Mo');u.SystemLibrary.quit_editor()
