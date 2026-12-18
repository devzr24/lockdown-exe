import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig')
tests="""
    global began
    def levels():return [prop('B'+z+'Infection') for z in '123456']
    if phase==0:
        assert levels()==[0,1,0,0,0,0],levels()
        button('TransmitMove')
        door('Lock12',True);door('Watch1',True);door('Watch2',True)
        assert prop('LockedB12') and prop('CameraB1') and prop('CameraB2')
        began=now;phase=1
    elif phase==1 and now>2.25:
        assert levels()==[0,1,1,0,0,0],levels()
        assert '0/3' in label('ViewB1') and '1/3' in label('ViewB2'),label('ViewB1')
        print('LK snapshot ok',levels());phase=2
    elif phase==2 and now>4.25:
        door('Watch1',False);door('Watch2',False)
        assert abs(prop('Energy')-(87-2*(now-began)))<0.1,prop('Energy')
        print('LK cost ok',prop('Energy'),levels())
        for x in ['15','36','45','56']:door('Lock'+x,True);assert prop('LockedB'+x)
        for z in '123456':door('Watch'+z,True)
        u.GameplayStatics.set_global_time_dilation(world,4);phase=3
    elif phase==3 and now>14:
        assert prop('Energy')==0 and not any(prop('CameraB'+z) for z in '123456'),prop('Energy')
        assert not any(prop('LockedB'+x) for x in ['12','15','36','45','56'])
        door('Watch4',True);assert not w('Watch4').is_checked()
        assert all(0<=v<=3 for v in levels())
        print('LK exhaustion + locks PASS',levels());end()
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

