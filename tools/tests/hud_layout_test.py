import unreal as u
# Verifie la disposition du HUD : aucune boite ne se recoupe a 920 x 720 et 1280 x 720
w=u.load_asset('/Game/UI/WBP_Hud')
def box(n,W,H):
    t=u.find_object(w,'WidgetTree.'+n);s=t.slot
    a=s.get_anchors().minimum;p=s.get_position();sz=s.get_size();al=s.get_alignment()
    x=a.x*W+p.x-al.x*sz.x;y=a.y*H+p.y-al.y*sz.y
    return (x,y,x+sz.x,y+sz.y)
def hit(a,b):return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
names=['ObjectiveText','TimeText','G1Line','G2Line','SubtitleText']
ok=True
for W in (920,1280):
    bx={n:box(n,W,720) for n in names}
    for n,b in bx.items():
        print('LK',W,n,tuple(round(v) for v in b))
        if b[0]<0 or b[2]>W or b[1]<0 or b[3]>720:
            print('LK FAIL hors ecran',W,n);ok=False
    for i,a in enumerate(names):
        for b in names[i+1:]:
            if hit(bx[a],bx[b]):
                print('LK FAIL chevauchement',W,a,b);ok=False
print('LK PASS hud_layout' if ok else 'LK FAIL hud_layout')
u.SystemLibrary.quit_editor()
