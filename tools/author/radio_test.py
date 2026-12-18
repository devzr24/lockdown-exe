import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig')
tests="""
    global calls
    idx=gm.get_editor_property('CallIndex')
    if phase==0:
        if prop('Finished'):return
        assert prop('CallPending') and idx==1 and 'B5' in label('CallPrompt'),(idx,label('CallPrompt'))
        print('LK first',label('Reply1'),label('Reply2'))
        button('Answer1');button('Answer1')
        assert prop('Energy')==97 and '90 %' in label('SecondReadout') and not prop('CallPending'),(prop('Energy'),label('SecondReadout'),label('CallFeedback'))
        button('TransmitMove');u.GameplayStatics.set_global_time_dilation(world,12)
        calls=1;phase=1
    elif phase==1 and prop('CallPending'):
        assert idx==calls+1 and not prop('Finished')
        before=prop('Energy');signals=prop('RelayCount')
        if idx==2:
            button('Answer1');assert prop('Energy')==100,prop('Energy')
        elif idx==3:
            button('Answer1');button('Answer2');assert prop('Energy')==88 and prop('RelayCount')==1
        else:
            button('Answer3');assert prop('Energy')==before and prop('RelayCount')==signals
        assert not prop('CallPending')
        calls+=1
    elif phase==1 and prop('Finished'):
        assert calls==12 and prop('RelayCount')==1 and prop('Energy')==88,(calls,prop('Energy'))
        print('LK 12 calls + dawn pass');phase=2;button('ReplayNight')
    elif phase==2 and not prop('Finished'):
        assert idx==1 and prop('CallPending') and prop('RelayCount')==0
        for i in range(9):door('DoorB2B3',True);door('DoorB2B3',False)
        button('Answer2')
        assert prop('CallPending') and prop('Energy')==10 and 'insuffisante' in label('CallFeedback'),label('CallFeedback')
        button('Answer3');assert not prop('CallPending') and prop('Energy')==10
        print('LK replay + refusal PASS');end()
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

