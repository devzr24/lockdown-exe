import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig').replace('>85','>120')
tests="""
    global calls,when
    if phase==0:
        if prop('Finished'):return
        assert not prop('ShiftStarted') and prop('Energy')==100 and prop('RequiredSignals')==3 and prop('RelayCount')==0,(prop('ShiftStarted'),prop('RequiredSignals'))
        if scenario==0 and now<9:return
        assert prop('B3Infection')==0 and prop('Remaining')==180 and prop('MailCount')==1
        button('GuideStart' if scenario in [0,2] else 'FreeStart')
        button('FreeStart')
        assert prop('ShiftStarted') and prop('Energy')==(90 if scenario in [0,2] else 100),prop('Energy')
        print('LK start',scenario,now,prop('Energy'))
        if scenario!=3:button('TransmitMove')
        calls=0;when=now;phase=1;u.GameplayStatics.set_global_time_dilation(world,18)
    elif phase==1:
        if prop('CallPending') and scenario in [1,2] and calls<3:
            button('Answer2' if calls<2 else 'Answer1');calls+=1
        if not prop('Finished'):return
        print('LK end',scenario,prop('RelayCount'),label('StoryResult'),label('NightOutcome'))
        if scenario==3:
            assert 'SILENCE' in label('StoryResult') and not prop('FinalDecision')
            print('LK PASS');end();return
        assert '2 survivants' in label('NightOutcome') and prop('Remaining')==0
        if scenario==0:assert 'ÉVACUATION' in label('StoryResult') and not prop('FinalDecision')
        else:
            assert prop('RelayCount')==3 and prop('FinalDecision') and not w('ReplayNight').get_is_enabled()
            button('NetworkEnd' if scenario==1 else 'EvacEnd')
            button('EvacEnd' if scenario==1 else 'NetworkEnd')
            assert not prop('FinalDecision') and ('RÉSEAU REPRIS' if scenario==1 else 'ÉVACUATION') in label('StoryResult'),label('StoryResult')
            print('LK chosen',label('StoryResult'))
        phase=0;scenario+=1;button('ReplayNight')
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

