import unreal as u
ar=u.AssetRegistryHelpers.get_asset_registry()
opts=u.AssetRegistryDependencyOptions();opts.set_editor_property('include_hard_package_references',True);opts.set_editor_property('include_soft_package_references',True)
seen=set();stack=['/Game/Blueprints/BP_Survivor','/Game/LOCKDOWN/Materials/MI_Surv_G1','/Game/LOCKDOWN/Materials/MI_Surv_G2','/Game/LOCKDOWN/Materials/MI_Surv_Dead']
while stack:
    p=stack.pop()
    if p in seen:continue
    seen.add(p)
    for d in ar.get_dependencies(u.Name(p),opts) or []:
        d=str(d)
        if d.startswith('/Game/'):stack.append(d)
allc=[str(a.package_name) for a in ar.get_assets_by_path('/Game/Characters',recursive=True)]
for a in sorted(allc):print('LK',('USED  ' if a in seen else 'UNUSED'),a)
u.SystemLibrary.quit_editor()
