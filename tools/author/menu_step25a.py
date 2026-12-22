import unreal as u
import os
S=os.environ["MENU_ART"]  # dossier des PNG produits par menu_backdrop.ps1
for n in ('T_UI_MenuBackdrop','T_UI_ScreenBackdrop'):
    t=u.AssetImportTask();t.filename=S+'\\'+n+'.png';t.destination_path='/Game/UI/Textures';t.destination_name=n;t.automated=True;t.save=False;t.replace_existing=True
    u.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t])
    a=u.load_asset('/Game/UI/Textures/'+n);assert a,n
    a.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_EDITOR_ICON)
    a.set_editor_property('mip_gen_settings',u.TextureMipGenSettings.TMGS_NO_MIPMAPS)
    a.set_editor_property('lod_group',u.TextureGroup.TEXTUREGROUP_UI)
    a.set_editor_property('never_stream',True)
    assert u.EditorAssetLibrary.save_asset('/Game/UI/Textures/'+n,False);print('LK tex',n,a.blueprint_get_size_x(),a.blueprint_get_size_y())
u.SystemLibrary.quit_editor()
