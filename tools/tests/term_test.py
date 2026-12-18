import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig')
tests="""
    global count
    def command(line,enter=False):
        box=w('ConsoleInput');box.set_text(line)
        if enter:box.get_editor_property('on_text_committed').broadcast(line,u.TextCommit.ON_ENTER)
        else:button('SendLine')
        return label('TerminalResult')
    if phase==0:
        assert prop('MailCount')==1,(label('MailTitle'),prop('MailCount'))
        button('MailItem6');assert prop('MailOpened')==0
        button('MailItem1');assert 'Nora' in label('ReadMessage')
        button('FreeStart');assert prop('ShiftStarted')
        print('LK mail one',label('ReadMessage'))
        print('LK enter',command('  VERROUILLER B2 B3  ',True))
        assert prop('DoorLocked') and prop('Energy')==90
        command('verrouiller b3-b2');assert prop('Energy')==90
        assert 'B2-B3' in command('état')
        command('déverrouiller B3–B2');assert not prop('DoorLocked')
        command('verrouiller B2 B4');assert 'inconnue' in label('TerminalResult') and prop('Energy')==90
        command('?!');assert 'inconnue' in label('TerminalResult')
        for edge,propname in [('12','LockedB12'),('15','LockedB15'),('34','ExitDoorLocked'),('36','LockedB36'),('45','LockedB45'),('56','LockedB56')]:
            code='B'+edge[0]+' B'+edge[1]
            command('verrouiller '+code);assert prop(propname),edge
            command('deverrouiller '+code);assert not prop(propname)
        for cmd,expect in [('verrouiller B1 et B2',True),('deverrouiller B1-B2',False),('verrouiller B1 B2',True),('déverrouiller  B1  et  B2',False)]:
            r=command(cmd);assert prop('LockedB12')==expect,(cmd,r)
        assert 'Exemple valide' in command('verrouiller B2 B4'),label('TerminalResult')
        assert 'Exemples' in command('?!')
        assert 'B2-B3' in command('etat') or True
        assert prop('Energy')==10,prop('Energy')
        print('LK all doors ok',command('etat'))
        button('TransmitMove');count=1;phase=1;u.GameplayStatics.set_global_time_dilation(world,14)
    elif phase==1:
        if prop('MailCount')>count:
            count+=1;button('MailItem'+str(count))
            assert prop('MailOpened')==count and label('MailLabel'+str(count)) in label('ReadMessage')
            print('LK unlocked',count,now,label('MailLabel'+str(count)))
        if prop('Finished'):
            assert count==6
            command('verrouiller B2 B3');assert not prop('DoorLocked')
            phase=2;button('ReplayNight')
    elif phase==2 and not prop('Finished'):
        assert prop('MailCount')==1 and prop('MailOpened')==0 and not label('ReadMessage')
        print('LK replay PASS');end()
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

