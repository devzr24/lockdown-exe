import unreal as u,os
reg=u.AssetRegistryHelpers.get_asset_registry();reg.scan_paths_synchronous(['/Game/NiagaraExamples'],True)
o=open(os.path.join(os.environ['TEMP'],'nia29.txt'),'w',encoding='utf-8')
seen=set();todo=['/Game/NiagaraExamples/FX_Smoke/NS_Chimney_Smoke']
opt=u.AssetRegistryDependencyOptions();opt.include_hard_package_references=True;opt.include_soft_package_references=True;opt.include_searchable_names=False;opt.include_soft_management_references=False;opt.include_hard_management_references=False
while todo:
    p=todo.pop()
    if p in seen:continue
    seen.add(p);o.write(p+'\n')
    for d in reg.get_dependencies(u.Name(p),opt) or []:
        s=str(d)
        if s.startswith('/Game/NiagaraExamples') and s not in seen:todo.append(s)
        elif not s.startswith('/Game/NiagaraExamples') and not s.startswith('/Script') and not s.startswith('/Niagara') and not s.startswith('/Engine') :o.write('EXT '+s+'\n')
o.close();u.SystemLibrary.quit_editor()
