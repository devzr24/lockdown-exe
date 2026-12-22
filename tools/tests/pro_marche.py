# Marche a pied du sentier au briefing, partagee par seq_pro_test (C=walk) et seq_epi_test (PARCOURS=1).
import unreal as u
import pathgeo as pg
G=u.GameplayStatics
import os
COURSE=os.environ.get('COURSE')   # 1 : tout le sentier en courant
def walk(world,gm,gs,pc,pawn,P,W,T,one,vis,ck):
    # vraie marche : AddMovementInput, collisions et zones reelles, temps du jeu (dilatation 4 pour finir en une minute)
    T=T or (lambda n:str(W('WBP_Sequence')[0].get_editor_property(n+'Text').get_text()) if W('WBP_Sequence')[0].get_editor_property(n+'Layer').is_visible() else '')
    one=one or (lambda n:G.get_all_actors_of_class(world,u.load_class(None,'/Game/Blueprints/%s.%s_C'%(n,n)))[0])
    now=lambda:G.get_time_seconds(world);t0=now();G.set_global_time_dilation(world,4.0);log={}
    def vers(x,y,r=70,lim=12):
        t=now()
        while True:
            q=pawn.get_actor_location();d=u.Vector(x-q.x,y-q.y,0)
            if d.length()<r:return True
            if now()-t>lim:return False
            d.normalize();pawn.add_movement_input(d,1.0,True)
            pc.set_control_rotation(u.Rotator(pitch=0,yaw=u.MathLibrary.conv_vector_to_rotator(d).yaw,roll=0))
            if P('SeqSubtitle') and 'radio' not in log:log['radio']=(round(now()-t0,1),round(q.x),round(q.y),T('Subtitle'))
            yield 0
    ok=True
    if COURSE:gm.call_method('SetRunWanted',(True,False))
    q=pawn.get_actor_location()   # part du depart reel du joueur
    for i in range(pg.pres(q.x,q.y)+4,len(pg.S),6):
        r=yield from vers(*pg.S[i],90)
        if not r:q=pawn.get_actor_location();ok=False;ck(False,'bloque sur le sentier vers %s en %s'%(pg.S[i],(q.x,q.y)));break
    yield from vers(420,-2122);print('LK sentier parcouru en',round(now()-t0,1),'s de jeu ; radio',log.get('radio'))
    tm=now()-t0;ck(ok and (24<=tm<=29 if COURSE else 36<=tm<=42),'sentier (jusqu a la cour) %s : %.1f s'%('en courant, 27 s environ' if COURSE else 'en marchant, 39 s environ',tm));ck(P('Stamina')==1 and P('Running')==bool(COURSE),'endurance pleine sur le sentier')
    if COURSE:gm.call_method('SetRunWanted',(False,False))
    ck(log.get('radio') and log['radio'][3].startswith('Vous m’entendez'),'radio pendant la marche')
    yield from vers(300,-1450);r=yield from vers(280,-1150,60,4);q=pawn.get_actor_location();ck(not r and q.y<-1250,'porte fermee : arrete a y %d'%q.y)
    yield from vers(370,-1440,40);G.set_global_time_dilation(world,1.0);yield 5
    i=one('BP_Intercom').get_actor_location();cam=pawn.get_component_by_class(u.CameraComponent).get_world_location();pc.set_control_rotation(u.MathLibrary.find_look_at_rotation(cam,i));yield 25
    ck(T('Prompt')=='E · Appeler','invite : '+T('Prompt'));pawn.call_method('PointerPress',());yield 3;pawn.call_method('PointerRelease',());yield 12
    ck(P('SeqState')==2,'interphone valide : '+T('Subtitle'));t1=now();G.set_global_time_dilation(world,2.0)
    for x,y in((280,-1400),(280,-1230),(250,-900),(200,-600),(200,-300),(200,-60)):
        r=yield from vers(x,y,45,6);ck(r,'couloir vers %d,%d'%(x,y))
        if not r:break
    ck(P('SeqState')==2,'pas de briefing avant l interieur');yield from vers(205,420,30,6);G.set_global_time_dilation(world,1.0);yield 10
    ck(P('SeqState')==3 and len(W('WBP_Intro'))==1,'briefing une fois dans B1');print('LK couloir en',round(now()-t1,1),'s ; total',round(now()-t0,1),'s de jeu')
    W('WBP_Intro')[0].call_method('OnGuided',());yield 10;ck((P('SeqState'),P('ShiftStarted'))==(0,True) and vis(W('WBP_Hud')[0]),'nuit lancee')
