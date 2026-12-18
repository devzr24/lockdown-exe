import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig')
tests="""
    if phase==0:
        door('DoorB2B3',True)
        button('TransmitMove')
        phase=1
    elif phase==1 and now>2.4:
        assert prop('Energy')==87 and 'évacuées' in label('GroupReadout')
        door('DoorB3B4',True)
        phase=2
    elif phase==2 and now>8.5:
        assert not prop('DoorLocked') and prop('ExitDoorLocked') and prop('Energy')==77
        phase=3
    elif phase==3 and now>11:
        assert not prop('ExitDoorLocked') and prop('Energy')==77
        print('LK independent locks PASS')
        end()
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

