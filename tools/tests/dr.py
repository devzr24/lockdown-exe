import unreal as u
print('LK',[x for x in dir(u.GameplayStatics) if 'spawn' in x.lower() and 'actor' in x.lower()])
print('LK',[x for x in dir(u.SceneCaptureComponent2D) if 'regist' in x.lower() or 'attach' in x.lower()][:12])
print('LK',[x for x in dir(u.Actor) if 'component' in x.lower()][:30])
u.SystemLibrary.quit_editor()
