import unreal as u
for p in ('Alarms/SW_Alarm','Alarms/SW_Siren','Ambience/SW_Amb_BasementHum','Ambience/SW_Amb_Factory','Ambience/SW_Amb_Joth_Depths','UI/SW_Radio_Static','UI/SW_UI_Click','UI/SW_UI_Denied','UI/SW_Sys_PowerUp','Doors/SW_Door_Open','Doors/SW_Door_Close','Doors/SW_Lever_Pull','Doors/SW_Lever_Denied'):
    a=u.load_asset('/Game/LOCKDOWN/Audio/'+p)
    print('LK',p,'dur',round(a.get_editor_property('duration'),1),'loop',a.get_editor_property('looping'),'vol',round(a.get_editor_property('volume'),2))
a=u.load_asset('/Game/Audio/SFX_DoorRelay');print('LK relay',a.get_class().get_name(),round(a.get_editor_property('duration'),1) if hasattr(a,'duration') else '')
u.SystemLibrary.quit_editor()
