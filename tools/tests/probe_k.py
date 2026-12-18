import os,sys
sys.path.insert(0,os.environ['LOCK_AUTHOR'])
from rules import *
g=graph(pc)
for kind,props in [('InputKey','InputKey=AnyKey'),('InputKey','InputKey=(KeyName=AnyKey)'),('InputKeyEvent','InputChord=(Key=(KeyName=AnyKey))\nInputKeyEvent=IE_Pressed'),('InputKeyEvent','InputChord=(Key=AnyKey)\nbInternalEvent=True\nCustomFunctionName="x"')]:
    try:
        n=paste(g,kind,props);print('LK',kind,props.replace('\n','|')[:50],pins(n))
    except Exception as e:print('LK fail',kind,e)
u.SystemLibrary.quit_editor()
