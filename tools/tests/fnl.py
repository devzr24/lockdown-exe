import unreal as u
b=u.load_asset('/Game/Blueprints/BP_FPPawn');d=u.get_default_object(b.generated_class())
print('LK fns',[x for x in dir(d) if 'inp' in x.lower() and 'evt' in x.lower()])
u.SystemLibrary.quit_editor()
