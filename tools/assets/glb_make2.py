from glbtool import *
A = 'C:/Users/6336749/Desktop/assets/'; O = 'glb/'
g = Glb(A+'low_poly_tree_scene_free.glb'); T = lambda *ms: sum((g.tris(m, g.w[m][0][1]) for m in ms), [])
write(g, T(2668, 2669), O+'Arbre_A.glb', 'Arbre_A', 1024); write(g, T(2670, 2671), O+'Arbre_B.glb', 'Arbre_B', 1024); write(g, T(0), O+'Arbre_C.glb', 'Arbre_C', 1024)
g = Glb(A+'countryside_scene_free.glb'); ps = g.tris(0, g.w[0][0][1]); lo, hi = bounds(ps); write(g, ps, O+'Conteneur.glb', 'Conteneur', 1024, 6.06/max(hi-lo))
g = Glb(A+'sagano_bamboo_forest.glb')
def comps(I, P):
    _, w = np.unique(np.round(P, 4), axis=0, return_inverse=True); w = w.reshape(-1); J = w[I]; lab = np.arange(w.max()+1)
    while True:
        m = lab[J].min(1); new = lab.copy(); np.minimum.at(new, J.reshape(-1), np.repeat(m, 3)); new = new[new]
        if (new == lab).all(): return lab[J[:, 0]]
        lab = new
allp = []
for m in range(18, 25):
    W = g.w[m][0][1]
    for p in g.tris(m, W):
        P, N, U, I, mt = p; L = comps(I, P); c = P[I].mean(1); k, inv = np.unique(L, return_inverse=True); cc = np.stack([np.bincount(inv, c[:, i])/np.bincount(inv) for i in range(3)], 1)
        lo, hi = bounds([p]); mat = g.j['materials'][mt]; print(m, 'comp', len(k), 'h', round(lo[1], 1), round(hi[1], 1), mat['name'], mat.get('alphaMode'), 'ctr', np.round(cc.mean(0), 1)); allp.append((p, inv, cc))
np.save('bam.npy', 0)
big = [x for x in allp if len(x[2]) > 30]; ref = np.vstack([x[2] for x in big])[:, [0, 2]]
s = ref[np.random.default_rng(1).integers(0, len(ref), 400)]; best = s[np.argmax([(np.linalg.norm(ref-q, axis=1) < 1.3).sum() for q in s])]
ps = []
for p, inv, cc in big:
    keep = (np.linalg.norm(cc[:, [0, 2]]-best, axis=1) < 1.3)[inv]
    if keep.any(): ps.append([p[0], p[1], p[2], p[3][keep], p[4]])
write(g, ps, O+'Bambou.glb', 'Bambou', 1024)
