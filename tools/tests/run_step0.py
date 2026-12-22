# Course, etape 0 : import de SW_Pas et SW_Souffle (GLB_DIR = dossier des .wav, voir tools/assets/course_son.py). A lancer sur une copie. Rejouable.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
D='/Game/LOCKDOWN/Audio/Player';E=u.EditorAssetLibrary;cl=u.load_asset('/Game/LOCKDOWN/Audio/Alarms/SW_Alarm').get_editor_property('sound_class_object')
for n in('SW_Pas','SW_Souffle'):
    t=u.AssetImportTask()
    for a,v in(('filename',os.environ['SONS']+'/'+n+'.wav'),('destination_path',D),('automated',True),('save',True),('replace_existing',True)):t.set_editor_property(a,v)
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]);w=u.load_asset(D+'/'+n);assert isinstance(w,u.SoundWave) and not w.get_editor_property('looping');w.set_editor_property('sound_class_object',cl);assert E.save_loaded_asset(w,False);print('LK',n,round(w.get_editor_property('duration'),2),cl and cl.get_name())
print('LK PASS run_step0');u.SystemLibrary.quit_editor()
