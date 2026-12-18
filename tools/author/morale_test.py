import os
from pathlib import Path
script=Path(os.environ['LOCK_AUTHOR'],'rescue_test.py').read_text(encoding='utf-8-sig')
tests="""
    def level(i):return label('GroupReadout' if i==1 else 'SecondReadout')
    def radio(i):button('TransmitMove' if i==1 else 'TransmitSecond')
    def restart(moral):
        global scenario,phase
        table=u.load_asset('/Game/Data/DT_Balance')
        fields=table.export_to_csv_string().splitlines()
        data=fields[1].split(',');data[fields[0].split(',').index('G2StartMorale')]=str(moral)
        assert table.fill_from_csv_string(fields[0]+chr(10)+','.join(data)+chr(10),u.load_asset('/Game/Data/S_Balance'))
        scenario+=1;phase=0;button('ReplayNight')
    if phase==0:
        if prop('Finished'):return
        print('LK reset',scenario,level(1),level(2))
        assert prop('Energy')==100 and '100 %' in level(1)
        if scenario==0:
            assert '65 %' in level(2)
        if scenario==1:
            assert 'moral 0 %' in level(2)
            radio(1);radio(2);radio(2)
            assert prop('G2Waiting') and prop('Energy')==94 and 'refusé' in level(2) and 'route' in level(1),(level(1),level(2),prop('Energy'))
        if scenario==2:
            door('Lock45',True);radio(2);assert prop('Energy')==90
            door('Lock45',False);radio(2);door('Lock45',True);radio(1)
            assert prop('Energy')==74
        if scenario==3:
            radio(1);radio(2);radio(2);assert prop('Energy')==94
        phase=1
    elif scenario==0:
        if phase==1 and now>2.25:
            assert '90 %' in level(1) and '65 %' in level(2),(level(1),level(2))
            phase=2
        elif phase==2 and now>6.2:
            assert 'perdu' in level(1) and not prop('Finished') and 'perdu' not in level(2)
            print('LK one loss continues',level(2));phase=3
        elif phase==3 and now>8.3:
            assert prop('Finished') and 'Défaite' in label('NightOutcome')
            print('LK total loss');restart(0)
    elif scenario==1:
        if phase==1 and now>2.3:
            assert '20 %' in level(2) and not prop('G2Waiting') and 'évacué' in level(1),(level(1),level(2))
            print('LK refusal recovery',level(2));u.GameplayStatics.set_global_time_dilation(world,20);phase=2
        elif phase==2 and prop('Finished'):
            assert '2 survivants' in label('NightOutcome'),label('NightOutcome')
            print('LK partial victory');restart(100)
    elif scenario==2 and now>2.2:
        assert '85 %' in level(2) and 'évacué' in level(1),(level(1),level(2))
        print('LK blocked move penalty')
        u.GameplayStatics.set_global_time_dilation(world,20);phase=2;scenario=20
    elif scenario==20 and prop('Finished'):
        scenario=2;restart(100)
    elif scenario==3 and now>2.3:
        if phase==1:
            assert 'évacué' in level(1) and 'évacué' in level(2)
            u.GameplayStatics.set_global_time_dilation(world,20);phase=2
        elif prop('Finished'):
            assert '5 survivants' in label('NightOutcome'),label('NightOutcome')
            print('LK five saved PASS');end()
"""
exec(script[:script.index('    if phase==0:')]+tests+script[script.index('def tick(dt):'):])

