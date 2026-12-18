import unreal as u
K='C:/Users/6336749/AppData/Local/Temp/claude/s/388919639838/scratchpad/k'
items=[('sci-fi-sounds/Audio/doorOpen_000.ogg','SW_Door_Open'),('sci-fi-sounds/Audio/doorClose_000.ogg','SW_Door_Close'),('interface-sounds/Audio/error_004.ogg','SW_Lever_Denied'),('impact-sounds/Audio/impactMetal_heavy_001.ogg','SW_Lever_Pull')]
tasks=[]
for f,n in items:
    t=u.AssetImportTask();t.set_editor_property('filename',K+'/'+f);t.set_editor_property('destination_path','/Game/LOCKDOWN/Audio/Doors');t.set_editor_property('destination_name',n);t.set_editor_property('automated',True);t.set_editor_property('save',True);t.set_editor_property('replace_existing',True);tasks.append(t)
u.AssetToolsHelpers.get_asset_tools().import_asset_tasks(tasks)
for f,n in items:print('LK',n,u.load_asset('/Game/LOCKDOWN/Audio/Doors/'+n))
u.SystemLibrary.quit_editor()
