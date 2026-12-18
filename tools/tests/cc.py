import unreal as u
for p in ('/Game/Blueprints/PC_Lockdown','/Game/UI/WBP_MainMenu','/Game/UI/WBP_Pause','/Game/UI/WBP_Hud'):
    b=u.load_asset(p);print('LK compile',p,u.BlueprintEditorLibrary.compile_blueprint(b))
u.SystemLibrary.quit_editor()
