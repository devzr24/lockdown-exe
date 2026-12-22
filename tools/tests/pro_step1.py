# Assets du prologue : textures, matériaux et maillages de forêt (Exterior/Forest), couloir d'hôpital ouvert aux deux bouts (SM_Couloir_B1). Rejouable.
# Lancer avec GEO=1 (plugin GeometryScripting, à la création seulement), GLB_DIR et SIGN_TEX/pin.
import unreal as u, os, sys
sys.path[:0] = [os.environ["LOCK_AUTHOR"] + "/../t", os.environ["LOCK_AUTHOR"] + "/../tests"]
import pathgeo as pg
F = '/Game/LOCKDOWN/Environment/Exterior/Forest'
A, T, M = u.EditorAssetLibrary, u.AssetToolsHelpers.get_asset_tools(), u.MaterialEditingLibrary
def imp(files, dest):
    ts = []
    for f in files:
        t = u.AssetImportTask()
        for k, v in (('filename', f), ('destination_path', dest), ('automated', True), ('save', True), ('replace_existing', True)):
            t.set_editor_property(k, v)
        ts.append(t)
    T.import_asset_tasks(ts)
D = os.environ['SIGN_TEX'] + '/pin/'
imp([D + n for n in sorted(os.listdir(D)) if n.endswith('.png')], F + '/Textures')
for n in os.listdir(D):
    if n.endswith('_N.png') or 'Masque' in n:
        t = u.load_asset(F + '/Textures/' + n[:-4])
        t.set_editor_property('srgb', False)
        t.set_editor_property('compression_settings', u.TextureCompressionSettings.TC_NORMALMAP if n.endswith('_N.png') else u.TextureCompressionSettings.TC_MASKS)
        if n.endswith('_N.png'): t.set_editor_property('flip_green_channel', True)
        if 'Masque' in n:
            t.set_editor_property('address_x', u.TextureAddress.TA_CLAMP); t.set_editor_property('address_y', u.TextureAddress.TA_CLAMP)
        A.save_loaded_asset(t)
MP = u.MaterialProperty
def new(n):
    p = F + '/Materials/' + n
    m = u.load_asset(p) if A.does_asset_exist(p) else T.create_asset(n, F + '/Materials', u.Material, u.MaterialFactoryNew())
    M.delete_all_material_expressions(m)
    m.set_editor_property('used_with_instanced_static_meshes', True)
    return m
def ex(m, c, **k):
    e = M.create_material_expression(m, getattr(u, 'MaterialExpression' + c), -600, 0)
    for a, v in k.items(): e.set_editor_property(a, v)
    return e
def tex(m, n, kind='BC'):
    e = ex(m, 'TextureSample', texture=u.load_asset(F + '/Textures/T_' + n))
    e.set_editor_property('sampler_type', {'BC': u.MaterialSamplerType.SAMPLERTYPE_COLOR, 'N': u.MaterialSamplerType.SAMPLERTYPE_NORMAL, 'M': u.MaterialSamplerType.SAMPLERTYPE_MASKS}[kind])
    return e
def mul(m, a, v, ap=''):
    e = ex(m, 'Multiply', const_b=v); M.connect_material_expressions(a, ap, e, 'A'); return e
def gris(m, a, f):
    e = ex(m, 'Desaturation'); M.connect_material_expressions(a, '', e, ''); M.connect_material_expressions(ex(m, 'Constant', r=f), '', e, 'Fraction'); return e
def entree(k):
    i = u.CustomInput(); i.set_editor_property('input_name', k); return i
def teinte(m, a, c):
    e = ex(m, 'Multiply'); M.connect_material_expressions(a, '', e, 'A'); M.connect_material_expressions(ex(m, 'Constant3Vector', constant=u.LinearColor(*c, 1)), '', e, 'B'); return e
def out(m, e, p, pin=''): assert M.connect_material_property(e, pin, p)
def fin(m): M.layout_material_expressions(m); M.recompile_material(m); A.save_loaded_asset(m); return m
def opaque(n, t, k, rough=.95):
    m = new(n); out(m, mul(m, tex(m, t + '_BC'), k), MP.MP_BASE_COLOR)
    if A.does_asset_exist(F + '/Textures/T_' + t + '_N'): out(m, tex(m, t + '_N', 'N'), MP.MP_NORMAL)
    out(m, ex(m, 'Constant', r=rough), MP.MP_ROUGHNESS); out(m, ex(m, 'Constant', r=.15), MP.MP_SPECULAR); return fin(m)
def feuille(n, t, k, wind):
    m = new(n)
    for a, v in (('blend_mode', u.BlendMode.BLEND_MASKED), ('two_sided', True), ('shading_model', u.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE), ('opacity_mask_clip_value', .3)): m.set_editor_property(a, v)
    s = tex(m, t + '_BC'); c = mul(m, gris(m, s, .4), k); out(m, c, MP.MP_BASE_COLOR); out(m, s, MP.MP_OPACITY_MASK, 'A'); out(m, mul(m, c, .7), MP.MP_SUBSURFACE_COLOR)
    out(m, ex(m, 'Constant', r=.9), MP.MP_ROUGHNESS); out(m, ex(m, 'Constant', r=.1), MP.MP_SPECULAR)
    if wind:   # herbe : le haut des touffes bouge
        cu = ex(m, 'Custom', code='return float3(sin(T*1.3+P.x*.011+P.y*.007)+.4*sin(T*3.1+P.x*.05),cos(T*1.1+P.y*.013),0)*4*(1-UV.y);', output_type=u.CustomMaterialOutputType.CMOT_FLOAT3, inputs=[entree(k) for k in ('T', 'P', 'UV')])
        for e, k in ((ex(m, 'Time'), 'T'), (ex(m, 'WorldPosition'), 'P'), (ex(m, 'TextureCoordinate'), 'UV')): assert M.connect_material_expressions(e, '', cu, k), k
        out(m, cu, MP.MP_WORLD_POSITION_OFFSET)
    return fin(m)
eco, aig = opaque('M_Foret_Ecorce', 'Pin_Ecorce', .9), feuille('M_Foret_Aiguilles', 'Pin_Aiguilles', 1.7, False)
roc, fine, haute = opaque('M_Foret_Rocher', 'Rocher', .9), feuille('M_Foret_HerbeFine', 'Herbe_Fine', 1.5, True), feuille('M_Foret_HerbeHaute', 'Herbe_Haute', 1.5, True)
# sol : aiguilles et mousse, gravier du sentier selon le masque
m = new('M_Foret_Sol'); wp = ex(m, 'WorldPosition'); xy = ex(m, 'ComponentMask', r=True, g=True, b=False, a=False); M.connect_material_expressions(wp, '', xy, '')
def uvd(s, k, div):
    d = ex(m, 'Divide', const_b=div); M.connect_material_expressions(xy, '', d, 'A'); M.connect_material_expressions(d, '', s, 'UVs' if k else 'Coordinates'); return s
def tile(n, kind, div):
    s = tex(m, n, kind); d = ex(m, 'Divide', const_b=div); M.connect_material_expressions(xy, '', d, 'A'); assert M.connect_material_expressions(d, '', s, 'UVs') or M.connect_material_expressions(d, '', s, 'Coordinates'); return s
mk = tex(m, 'Foret_Masque', 'M'); sub = ex(m, 'Subtract'); M.connect_material_expressions(xy, '', sub, 'A'); M.connect_material_expressions(ex(m, 'Constant2Vector', r=pg.X0, g=pg.Y0_), '', sub, 'B')
dv = ex(m, 'Divide'); M.connect_material_expressions(sub, '', dv, 'A'); M.connect_material_expressions(ex(m, 'Constant2Vector', r=pg.X1 - pg.X0, g=pg.Y1_ - pg.Y0_), '', dv, 'B')
assert M.connect_material_expressions(dv, '', mk, 'UVs') or M.connect_material_expressions(dv, '', mk, 'Coordinates')
def lerp(a, b):
    l = ex(m, 'LinearInterpolate'); M.connect_material_expressions(a, '', l, 'A'); M.connect_material_expressions(b, '', l, 'B'); M.connect_material_expressions(mk, 'R', l, 'Alpha'); return l
out(m, lerp(mul(m, gris(m, tile('Foret_Sol_BC', 'BC', 260), .55), 1.6), teinte(m, tile('Foret_Sentier_BC', 'BC', 420), (1.05, 1.25, 1.4))), MP.MP_BASE_COLOR)
if A.does_asset_exist(F + '/Textures/T_Foret_Sol_N'): out(m, lerp(tile('Foret_Sol_N', 'N', 260), tile('Foret_Sentier_N', 'N', 420)), MP.MP_NORMAL)
out(m, ex(m, 'Constant', r=.95), MP.MP_ROUGHNESS); out(m, ex(m, 'Constant', r=.15), MP.MP_SPECULAR); fin(m)
# maillages
N = {'Pin_A': (eco, aig), 'Pin_B': (eco, aig), 'Pin_C': (eco, aig), 'Pin_D': (eco, aig), 'Rocher_A': (roc,), 'Rocher_B': (roc,), 'Herbe_Fine': (fine,), 'Herbe_Haute': (haute,)}
imp([os.environ['GLB_DIR'] + '/%s.glb' % n for n in N], F)
SE = u.get_editor_subsystem(u.StaticMeshEditorSubsystem)
for n, ms in N.items():
    p = [x.split('.')[0] for x in A.list_assets(F, True) if x.endswith('/' + n + '.' + n)][0]; s = u.load_asset(p)
    for i in range(len(s.static_materials)): s.set_material(i, ms[min(int(str(s.static_materials[i].material_slot_name)[-1]) if str(s.static_materials[i].material_slot_name)[-1].isdigit() else i, len(ms) - 1)])
    if n.startswith('Pin'):
        o = u.StaticMeshReductionOptions(auto_compute_lod_screen_size=False, reduction_settings=[u.StaticMeshReductionSettings(1., 1.), u.StaticMeshReductionSettings(.35, .35), u.StaticMeshReductionSettings(.1, .12)])
        SE.set_lods(s, o)
    A.save_loaded_asset(s); print('LK mesh', p, [str(x.material_slot_name) + '=' + x.material_interface.get_name() for x in s.static_materials], [s.get_num_triangles(i) for i in range(s.get_num_lods())])
# couloir : panneaux pleins retirés devant l'entrée (niche x -80..40, y -220) et vers B1 (niche x -200..0, y 980)
src = u.load_asset('/Game/HospitalCorridor/Meshes/Environment/SM_HospitalCorridor_01'); dst = '/Game/LOCKDOWN/Environment/Hospital/SM_Couloir_B1'
if not A.does_asset_exist(dst): assert A.duplicate_asset(src.get_path_name(), dst)
s = u.load_asset(dst); G = u.GeometryScript_AssetUtils; dm = u.DynamicMesh(); G.copy_mesh_from_static_mesh(src, dm, u.GeometryScriptCopyMeshFromAssetOptions(), u.GeometryScriptMeshReadLOD())
n0 = dm.get_triangle_count(); ids = []
for i in range(n0):
    r = u.GeometryScript_MeshQueries.get_triangle_positions(dm, i); v = [q for q in r if isinstance(q, u.Vector)]
    if len(v) == 3 and ((all(q.y < -219 for q in v) and all(-81 < q.x < 41 for q in v)) or (all(q.y > 979 for q in v) and all(-201 < q.x < 1 for q in v))): ids.append(i)
for i in ids: u.GeometryScript_MeshEdits.delete_triangle_from_mesh(dm, i)
G.copy_mesh_to_static_mesh(dm, s, u.GeometryScriptCopyMeshToAssetOptions(enable_recompute_normals=False, enable_recompute_tangents=False), u.GeometryScriptMeshWriteLOD())
s.get_editor_property('body_setup').set_editor_property('collision_trace_flag', u.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
A.save_loaded_asset(s); print('LK couloir', n0, 'retires', len(ids), s.get_num_triangles(0), [x.material_interface.get_name() for x in s.static_materials])
print('LK PASS pro_step1' if ids else 'LK FAIL'); u.SystemLibrary.quit_editor()
