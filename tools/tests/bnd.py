import unreal as u
for p in ('Walls/WallAstra_Straight','Walls/WallBand_Straight','Walls/WallAstra_Corner_Square_Outer','Walls/WallAstra_Corner_Square_Inner','Walls/TopSimple_Straight','Walls/BottomSimple_Straight','Platforms/Door_Frame_Square','Platforms/Door_Frame_SquareTall','Platforms/Door_Frame_A','Platforms/Door_Simple','Platforms/Door_DarkMetal','Platforms/Platform_Simple','Platforms/Platform_DarkPlates','Props/Prop_Light_Wide','Props/Prop_Computer'):
    a=u.load_asset('/Game/LOCKDOWN/Environment/Megakit/'+p);b=a.get_bounds();o=b.origin;e=b.box_extent
    print('LK',p.split('/')[1],'x',round(o.x-e.x),round(o.x+e.x),'y',round(o.y-e.y),round(o.y+e.y),'z',round(o.z-e.z),round(o.z+e.z))
u.SystemLibrary.quit_editor()
