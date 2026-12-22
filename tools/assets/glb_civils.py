# Cinq civils retenus : bras abaissés le long du corps (déformation géométrique), tailles variées.
from glbtool import *
g = Glb('C:/Users/6336749/Desktop/assets/citizen_npc_pack_1_character_lowpoly_mobile.glb'); ch = {}
for m, me in enumerate(g.j['meshes']): ch.setdefault(me['name'].split('_')[1], []).extend(sum((g.tris(m, W) for _, W in g.w[m]), []))
def relax(ps, out, bend):
    lo, hi = bounds(ps); H = hi[1]-lo[1]; cx = (lo[0]+hi[0])/2; V = np.vstack([p[0] for p in ps])
    for s in (-1, 1):
        X = (V[:, 0]-cx)*s; k = np.argmax(X); hand = np.array([X[k], V[k, 1]]); sh = np.array([.098*H, lo[1]+.815*H]); ax = hand-sh; L = np.linalg.norm(ax); ax /= L
        ang = np.arctan2(ax[0], -ax[1])-np.radians(out[(s+1)//2])          # angle à retirer par rapport à la verticale
        for p in ps:
            P, N = p[0], p[1]; q = np.stack([(P[:, 0]-cx)*s, P[:, 1]], 1)-sh; t = q@ax; d = np.abs(q[:, 0]*ax[1]-q[:, 1]*ax[0])
            w = np.clip((t+.02*H)/(.085*H), 0, 1); w = w*w*(3-2*w)*(d < .075*H)*(P[:, 1] < lo[1]+.88*H)
            a = -ang*w; c, sn = np.cos(a), np.sin(a); r = np.stack([q[:, 0]*c-q[:, 1]*sn, q[:, 0]*sn+q[:, 1]*c], 1)+sh
            P[:, 0] = cx+s*r[:, 0]; P[:, 1] = r[:, 1]
            nx = N[:, 0]*s; N[:, 0], N[:, 1] = s*(nx*c-N[:, 1]*sn), nx*sn+N[:, 1]*c
            f = np.clip((t-.42*L)/(.2*L), 0, 1)*w*np.radians(bend[(s+1)//2]); y0 = lo[1]+.815*H-.42*L                 # léger pli du coude vers l'avant
            dy = P[:, 1]-y0; dz = np.where(dy < 0, -dy*np.sin(f), 0); P[:, 1] = np.where(dy < 0, y0+dy*np.cos(f), P[:, 1]); P[:, 2] += dz*FR
FR = 1
for k, h, out, bend in (('005', 1.66, (9, 7), (10, 22)), ('006', 1.78, (8, 10), (18, 8)), ('010', 1.75, (7, 9), (12, 14)), ('013', 1.64, (9, 8), (26, 24)), ('012', 1.80, (10, 7), (8, 18))):
    ps = ch[k]; relax(ps, out, bend); lo, hi = bounds(ps); write(g, ps, f'glb/Civil_{k}.glb', f'Civil_{k}', 1024, h/(hi[1]-lo[1]))
