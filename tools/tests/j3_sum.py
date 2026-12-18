import unreal as u
A=u.EditorAssetLibrary
for d in A.list_assets('/Game/J3Tmp',recursive=False,include_folder=True):
    pass
import os
roots=sorted({p.split('/')[3] for p in A.list_assets('/Game/J3Tmp',True,False)})
for r in roots:
    ms=[]
    for p in A.list_assets('/Game/J3Tmp/'+r,True,False):
        a=u.load_asset(p)
        if isinstance(a,u.StaticMesh):ms.append(a)
    if not ms:print('LK',r,'nomesh');continue
    lo=[1e18]*3;hi=[-1e18]*3;tr=0
    for m in ms:
        b=m.get_bounds();o=(b.origin.x,b.origin.y,b.origin.z);e=(b.box_extent.x,b.box_extent.y,b.box_extent.z);tr+=m.get_num_triangles(0)
        for i in range(3):lo[i]=min(lo[i],o[i]-e[i]);hi[i]=max(hi[i],o[i]+e[i])
    print('LK',r,'meshes',len(ms),'tris',tr,'lo',[round(x) for x in lo],'hi',[round(x) for x in hi],'size',[round(h-l) for h,l in zip(hi,lo)])
u.SystemLibrary.quit_editor()
