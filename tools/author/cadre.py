# Cadre commun des textes d'ecran : fond sombre ajuste au texte et filet de couleur a gauche. Meme style la nuit et dans les sequences.
from menu25 import *
def cadre(T,parent,t,n,anchor,pos,align,wrap,accent,z=0,pad=(18,9,20,10)):
    t.remove_from_parent();t.set_editor_property('auto_wrap_text',False);t.set_editor_property('wrap_text_at',float(wrap))
    H=T.make(u.HorizontalBox,n,True);parent.add_child(H);s=H.slot
    a=u.Vector2D(*anchor);s.set_anchors(u.Anchors(minimum=a,maximum=a));s.set_alignment(u.Vector2D(*align));s.set_auto_size(True);s.set_position(u.Vector2D(*pos));s.set_z_order(z)
    bar=T.make(u.Border,n+'Filet');bar.set_brush(brush(accent,radius=0));bar.set_brush_color(u.LinearColor(1,1,1,1));bar.set_padding(u.Margin(4,0,0,0));H.add_child(bar)
    bg=T.make(u.Border,n+'Fond');bg.set_brush(brush(BG,radius=0,alpha=.8));bg.set_brush_color(u.LinearColor(1,1,1,1));bg.set_padding(u.Margin(*pad));H.add_child(bg);bg.add_child(t)
    H.set_visibility(u.SlateVisibility.HIT_TEST_INVISIBLE);return H
