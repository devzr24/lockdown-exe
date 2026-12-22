# Jeu reel : panneau Credits. W=WBP_MainMenu (carte du menu) | WBP_End. SHOTS/cred_*.png
import unreal as u,time,os,traceback
N=os.environ.get('W','WBP_MainMenu');start=time.monotonic();st={'n':0}
WL=u.get_default_object(u.load_class(None,'/Script/UMG.WidgetBlueprintLibrary'))
def tick(dt):
    try:
        if time.monotonic()-start<12:return
        c=[a for a in u.ObjectIterator(u.GameModeBase) if not a.get_name().startswith('Default__') and a.get_world()];w=c[-1].get_world()
        if st['n']==0:
            i=WL.call_method('GetAllWidgetsOfClass',(w,u.load_class(None,'/Game/UI/%s.%s_C'%(N,N)),False))[0]
            i.set_visibility(u.SlateVisibility.VISIBLE);i.get_editor_property('CreditsLayer').set_visibility(u.SlateVisibility.VISIBLE)
        st['n']+=1
        if st['n']==40:u.SystemLibrary.execute_console_command(w,'shot showui filename=%s/cred_%s.png'%(os.environ['SHOTS'],N))
        if st['n']<60:return
        print('LK PASS cred',N);u.SystemLibrary.quit_game(w,None,u.QuitPreference.QUIT,False)
    except Exception:print('LK FAIL',traceback.format_exc().replace('\n',' | '));u.SystemLibrary.execute_console_command(None,'quit')
    u.unregister_slate_post_tick_callback(h)
h=u.register_slate_post_tick_callback(tick)
