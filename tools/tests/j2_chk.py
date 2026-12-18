import unreal as u
for p in ('Meshes/SKM_Manny_Simple','Meshes/SK_Mannequin','Materials/MI_Manny_01_New' ,'Anims/Unarmed/MM_Idle','Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd','Anims/Death/MM_Death_Back_01','Rigs/PA_Mannequin'):
    pp='/Game/Characters/Mannequins/'+p.replace('MI_Manny','Manny/MI_Manny') if 'MI_' in p else '/Game/Characters/Mannequins/'+p
    a=u.load_asset(pp);print('LK',pp,a)
m=u.load_asset('/Game/Characters/Mannequins/Meshes/SKM_Manny_Simple')
print('LK skel',m.get_editor_property('skeleton'),'mats',[str(x.material_interface.get_name()) for x in m.get_editor_property('materials')])
b=m.get_bounds();print('LK bounds',b.box_extent,b.origin)
for p in ('Anims/Unarmed/MM_Idle','Anims/Unarmed/Walk/MF_Unarmed_Walk_Fwd','Anims/Death/MM_Death_Back_01'):
    a=u.load_asset('/Game/Characters/Mannequins/'+p);print('LK anim',p,a.get_class().get_name(),a.get_editor_property('skeleton'),a.get_play_length())
u.SystemLibrary.quit_editor()
