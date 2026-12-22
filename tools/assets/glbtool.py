# Extrait quelques maillages d'un GLB, transformations cuites, un maillage par sortie. Usage par import.
import json, struct, io, numpy as np
from PIL import Image
CT = {5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
class Glb:
    def __init__(s, f):
        d = open(f, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; s.j = json.loads(d[20:20+n]); s.b = d[28+n:]; s.w = {}
        def walk(i, M):
            nd = s.j['nodes'][i]
            if 'matrix' in nd: L = np.array(nd['matrix'], 'f8').reshape(4, 4).T
            else:
                L = np.eye(4); x, y, z, w = nd.get('rotation', [0, 0, 0, 1])
                R = np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
                L[:3,:3] = R*np.array(nd.get('scale', [1,1,1])); L[:3,3] = nd.get('translation', [0,0,0])
            W = M@L
            if 'mesh' in nd: s.w.setdefault(nd['mesh'], []).append((i, W))
            for c in nd.get('children', []): walk(c, W)
        for r in s.j['scenes'][s.j.get('scene', 0)]['nodes']: walk(r, np.eye(4))
    def acc(s, i):
        a = s.j['accessors'][i]; v = s.j['bufferViews'][a['bufferView']]; t = np.dtype(CT[a['componentType']]); n = NC[a['type']]
        o = v.get('byteOffset', 0)+a.get('byteOffset', 0); st = v.get('byteStride') or t.itemsize*n
        raw = np.frombuffer(s.b, 'u1', st*(a['count']-1)+t.itemsize*n, o)
        r = np.lib.stride_tricks.as_strided(raw, (a['count'], t.itemsize*n), (st, 1)).copy().view(t).reshape(a['count'], n)
        if a.get('normalized'): r = r.astype('f4')/np.iinfo(t).max
        return r
    def tris(s, mesh, W):
        out = []
        for p in s.j['meshes'][mesh]['primitives']:
            A = p['attributes']; P = s.acc(A['POSITION']).astype('f8'); P = P@W[:3,:3].T+W[:3,3]
            N = s.acc(A['NORMAL']).astype('f8')@np.linalg.inv(W[:3,:3]) if 'NORMAL' in A else np.zeros_like(P)
            N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
            U = s.acc(A['TEXCOORD_0']).astype('f4') if 'TEXCOORD_0' in A else np.zeros((len(P), 2), 'f4')
            I = s.acc(p['indices']).astype('u4').reshape(-1, 3)
            if np.linalg.det(W[:3,:3]) < 0: I = I[:, ::-1]
            out.append([P, N, U, I, p.get('material')])
        return out
    def image(s, ti):
        im = s.j['images'][s.j['textures'][ti]['source']]; v = s.j['bufferViews'][im['bufferView']]; o = v.get('byteOffset', 0); return Image.open(io.BytesIO(s.b[o:o+v['byteLength']]))
def bounds(ps):
    P = np.vstack([p[0][np.unique(p[3])] for p in ps]); return P.min(0), P.max(0)
def write(g, ps, f, name, maxtex=1024, scale=1.0, rot=None, shift=None):
    """ps : primitives [P,N,U,I,mat] en Y vers le haut. Base au sol, centrée, à l'échelle."""
    lo, hi = bounds(ps); c = np.array([(lo[0]+hi[0])/2, lo[1], (lo[2]+hi[2])/2]) if shift is None else shift
    bins, views, accs, prims, mats, imgs, tex, mm = [], [], [], [], [], [], [], {}
    def add(b, tgt=None):
        o = sum(map(len, bins)); b += b'\0'*(-len(b) % 4); bins.append(b); views.append({'buffer':0,'byteOffset':o,'byteLength':len(b), **({'target':tgt} if tgt else {})}); return len(views)-1
    def ac(a, ty, tgt):
        d = {'bufferView':add(a.tobytes(), tgt),'componentType':5125 if a.dtype == np.uint32 else 5126,'count':len(a) if ty != 'SCALAR' else a.size,'type':ty}
        if ty == 'VEC3': d['min'], d['max'] = a.min(0).tolist(), a.max(0).tolist()
        accs.append(d); return len(accs)-1
    def addtex(ti, a=False):
        im = g.image(ti); im = im.convert('RGBA' if a and im.mode in('RGBA','LA','P') else 'RGB'); im.thumbnail((maxtex, maxtex), Image.LANCZOS); q = io.BytesIO(); im.save(q, 'PNG')
        imgs.append({'bufferView':add(q.getvalue()),'mimeType':'image/png','name':f'{name}_{len(imgs)}'}); tex.append({'source':len(imgs)-1}); return len(tex)-1
    for P, N, U, I, m in ps:
        u_, inv = np.unique(I, return_inverse=True); P2 = (P[u_]-c)*scale; N2 = N[u_]
        if rot is not None: P2, N2 = P2@rot.T, N2@rot.T
        if m not in mm:
            s = dict(g.j['materials'][m]) if m is not None else {}; q = json.loads(json.dumps(s)); q['name'] = f'M_{name}_{len(mats)}'; pbr = q.get('pbrMetallicRoughness', {})
            ext = q.pop('extensions', {}).get('KHR_materials_pbrSpecularGlossiness')
            if ext and 'baseColorTexture' not in pbr and 'diffuseTexture' in ext: pbr = q['pbrMetallicRoughness'] = {'baseColorTexture':ext['diffuseTexture'],'metallicFactor':0,'roughnessFactor':.85}
            for h, k in ((pbr,'baseColorTexture'),(pbr,'metallicRoughnessTexture'),(q,'normalTexture')):
                if k in h: h[k] = {'index':addtex(h[k]['index'], k == 'baseColorTexture')}
            for k in ('occlusionTexture','emissiveTexture','emissiveFactor'): q.pop(k, None)
            mm[m] = len(mats); mats.append(q)
        prims.append({'attributes':{'POSITION':ac(P2.astype('<f4'),'VEC3',34962),'NORMAL':ac(N2.astype('<f4'),'VEC3',34962),'TEXCOORD_0':ac(U[u_].astype('<f4'),'VEC2',34962)},'indices':ac(inv.reshape(-1).astype('<u4'),'SCALAR',34963),'material':mm[m]})
    j = {'asset':{'version':'2.0','extras':g.j['asset'].get('extras',{})},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name}],'meshes':[{'name':name,'primitives':prims}],'accessors':accs,'bufferViews':views,'materials':mats}
    if imgs: j.update(images=imgs, textures=tex)
    b = b''.join(bins); j['buffers'] = [{'byteLength':len(b)}]; t = json.dumps(j).encode(); t += b' '*(-len(t) % 4)
    open(f, 'wb').write(struct.pack('<4sII', b'glTF', 2, 28+len(t)+len(b))+struct.pack('<I4s', len(t), b'JSON')+t+struct.pack('<I4s', len(b), b'BIN\0')+b)
    lo, hi = bounds(ps); print(name, 'm', np.round((hi-lo)*scale, 2), 'tris', sum(len(p[3]) for p in ps), 'mats', len(mats), 'tex', len(imgs))
