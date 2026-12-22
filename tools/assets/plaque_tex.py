# Textures de la plaque en tôle peinte usée (générées, aucune source externe). Sorties : T_Plaque_BC, _N, _ORM.
import numpy as np, sys, os
from PIL import Image, ImageFilter
out = sys.argv[1]; W, H = 1024, 256; rng = np.random.default_rng(11)
def noise(cx, cy, seed):
    r = np.random.default_rng(seed).random((cy, cx)).astype('f4')
    a = np.asarray(Image.fromarray((r*255).astype('u1')).resize((W, H), Image.BICUBIC), 'f4')/255
    return a
def fbm(cx, cy, seed, o=5):
    s = sum(noise(cx*2**i, cy*2**i, seed+i)*.5**i for i in range(o)); return (s-s.min())/(s.max()-s.min())
y, x = np.mgrid[0:H, 0:W].astype('f4')
edge = np.minimum(np.minimum(x, W-1-x), np.minimum(y, H-1-y))          # distance au bord, px
n1, n2, n3 = fbm(8, 2, 1), fbm(40, 10, 20), fbm(5, 1, 40)
drip = np.asarray(Image.fromarray((np.random.default_rng(5).random((3, 170))*255).astype('u1')).resize((W, H), Image.BICUBIC), 'f4')/255
rust = np.clip((34-edge)/34, 0, 1)**1.3*(.35+1.2*n2) + np.clip(n1*.75+n2*.35-.74, 0, 1)*3.2
for sx, sy in ((38, 38), (W-38, 38), (38, H-38), (W-38, H-38)):        # coulures sous les vis
    d = np.hypot(x-sx, y-sy); rust += np.clip(1-d/46, 0, 1)*(.5+.6*n2)
    rust += np.clip(1-np.abs(x-sx-6*(n1-.5))/9, 0, 1)*np.clip((y-sy)/20, 0, 1)*np.clip(1-(y-sy)/150, 0, 1)*.8
rust = np.clip(rust, 0, 1); rust = rust*rust*(3-2*rust)
dirt = np.clip(.18+.55*n3*.6+.1*(drip-.5)+.25*y/H, 0, 1)
paint = np.array([182, 177, 160], 'f4')*(1-.42*dirt[..., None])*(.93+.14*n2[..., None])
r1, r2 = np.array([104, 52, 24], 'f4'), np.array([52, 30, 20], 'f4')
rc = r1*(n2[..., None])+r2*(1-n2[..., None])
bc = paint*(1-rust[..., None])+rc*rust[..., None]
for _ in range(26):                                                      # rayures fines
    x0, y0 = rng.integers(0, W), rng.integers(0, H); L = rng.integers(20, 130); a = rng.normal(0, .35)
    for t in range(L):
        px, py = int(x0+t*np.cos(a)), int(y0+t*np.sin(a))
        if 0 <= px < W and 0 <= py < H: bc[py, px] = bc[py, px]*.55+np.array([88, 84, 78])*.45
Image.fromarray(np.clip(bc, 0, 255).astype('u1')).save(out+'/T_Plaque_BC.png')
hgt = -rust*5*(.6+.8*n2)+n1*2.2
gx, gy = np.gradient(hgt, axis=1), np.gradient(hgt, axis=0)
n = np.dstack([-gx, -gy, np.full_like(gx, 1.0)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
Image.fromarray(((n*.5+.5)*255).astype('u1')).save(out+'/T_Plaque_N.png')
wear = np.clip(fbm(26, 7, 70)*1.1-.18*n1, 0, 1)                          # R : usure des lettres
rough = np.clip(.46+.2*dirt+.32*rust, 0, 1)
Image.fromarray((np.dstack([wear, rough, .1*(1-rust)])*255).astype('u1')).save(out+'/T_Plaque_ORM.png')
