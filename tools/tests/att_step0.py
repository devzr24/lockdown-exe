# Attaque, etape 0 : import des sons SW_Infecte_Cri et SW_Coeur (GLB_DIR = dossier des .wav). A lancer sur une copie. Rejouable.
import unreal as u,os
assert not os.path.exists(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())+'../.git'),'copie du projet seulement'
D='/Game/LOCKDOWN/Characters/Infectes/Audio';E=u.EditorAssetLibrary
for n in('SW_Infecte_Cri','SW_Coeur'):
    t=u.AssetImportTask()
    for a,v in(('filename',os.environ['GLB_DIR']+'/'+n+'.wav'),('destination_path',D),('automated',True),('save',True),('replace_existing',True)):t.set_editor_property(a,v)
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]);w=u.load_asset(D+'/'+n);assert isinstance(w,u.SoundWave) and not w.get_editor_property('looping');assert E.save_loaded_asset(w,False);print('LK',n,round(w.get_editor_property('duration'),2))
print('LK PASS att_step0');u.SystemLibrary.quit_editor()
