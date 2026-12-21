import unreal as u,os
o=open(os.path.join(os.environ['TEMP'],'menu25.txt'),'w',encoding='utf-8')
w=u.load_asset('/Game/UI/WBP_MainMenu');tree=u.find_object(w,'WidgetTree')
for n in ('PlayButton','StartButton','Play','Start','FallbackButton','ModeA','CommandsButton','CreditsButton','QuitButton','ReducedButton'):
    x=u.find_object(tree,n);o.write('%s %s\n'%(n,bool(x)))
import re
for a in u.EditorAssetLibrary.list_assets('/Game/UI',recursive=True):o.write(str(a)+'\n')
o.close();u.SystemLibrary.quit_editor()
