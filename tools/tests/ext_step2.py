# Matériaux du décor extérieur. N'écrit que sous /Game/LOCKDOWN/Environment/Exterior/Materials.
import unreal as u
DEST = '/Game/LOCKDOWN/Environment/Exterior'
MEL = u.MaterialEditingLibrary
P = u.MaterialProperty


def new(name):
    path = DEST + '/Materials/' + name
    if u.EditorAssetLibrary.does_asset_exist(path):
        m = u.load_asset(path)
        MEL.delete_all_material_expressions(m)
        return m
    return u.AssetToolsHelpers.get_asset_tools().create_asset(name, DEST + '/Materials', u.Material, u.MaterialFactoryNew())


def done(m):
    MEL.recompile_material(m)
    u.EditorAssetLibrary.save_loaded_asset(m)
    print('LK material', m.get_name())


def sample(m, tex, kind, y, coord=None):
    e = MEL.create_material_expression(m, u.MaterialExpressionTextureSample, -500, y)
    t = u.load_asset(DEST + '/Textures/' + tex)
    assert t, tex
    e.set_editor_property('texture', t)
    e.set_editor_property('sampler_type', {'color': u.MaterialSamplerType.SAMPLERTYPE_COLOR,
                                           'normal': u.MaterialSamplerType.SAMPLERTYPE_NORMAL,
                                           'mask': u.MaterialSamplerType.SAMPLERTYPE_MASKS}[kind])
    if coord:
        MEL.connect_material_expressions(coord, '', e, 'UVs')
    return e


def scale(m, src, out, k, y):
    e = MEL.create_material_expression(m, u.MaterialExpressionMultiply, -200, y)
    e.set_editor_property('const_b', k)
    MEL.connect_material_expressions(src, out, e, 'A')
    return e


def surface(name, base, tu, tv, tint, rough_k):
    m = new(name)
    uv = MEL.create_material_expression(m, u.MaterialExpressionTextureCoordinate, -800, 0)
    uv.set_editor_property('u_tiling', tu)
    uv.set_editor_property('v_tiling', tv)
    d = sample(m, base + '_diff_2k', 'color', -300, uv)
    n = sample(m, base + '_nor_dx_2k', 'normal', 0, uv)
    r = sample(m, base + '_rough_2k', 'mask', 300, uv)
    MEL.connect_material_property(scale(m, d, 'RGB', tint, -300), '', P.MP_BASE_COLOR)
    MEL.connect_material_property(n, 'RGB', P.MP_NORMAL)
    MEL.connect_material_property(scale(m, r, 'R', rough_k, 300), '', P.MP_ROUGHNESS)
    done(m)


surface('M_ExtAsphalt', 'asphalt_01', 10.0, 10.0, 0.32, 0.28)
surface('M_ExtConcrete', 'concrete_wall_001', 2.4, 1.6, 0.55, 1.0)

for part in ('posts', 'wire'):
    m = new('M_ExtFence_' + part)
    base = 'modular_chainlink_fence_' + part
    d = sample(m, base + '_diff_2k', 'color', -300)
    n = sample(m, base + '_nor_gl_2k', 'normal', 0)
    r = sample(m, base + '_rough_2k', 'mask', 300)
    mt = sample(m, base + '_metal_2k', 'mask', 500)
    MEL.connect_material_property(d, 'RGB', P.MP_BASE_COLOR)
    MEL.connect_material_property(n, 'RGB', P.MP_NORMAL)
    MEL.connect_material_property(r, 'R', P.MP_ROUGHNESS)
    MEL.connect_material_property(mt, 'R', P.MP_METALLIC)
    if part == 'wire':
        m.set_editor_property('blend_mode', u.BlendMode.BLEND_MASKED)
        m.set_editor_property('two_sided', True)
        a = sample(m, base + '_alpha_2k', 'mask', 700)
        MEL.connect_material_property(a, 'R', P.MP_OPACITY_MASK)
    done(m)


def flat(name, color):
    m = new(name)
    m.set_editor_property('shading_model', u.MaterialShadingModel.MSM_UNLIT)
    c = MEL.create_material_expression(m, u.MaterialExpressionConstant3Vector, -300, 0)
    c.set_editor_property('constant', u.LinearColor(*color))
    MEL.connect_material_property(c, '', P.MP_EMISSIVE_COLOR)
    done(m)


flat('M_ExtPine', (0.0015, 0.0035, 0.004, 1))
flat('M_ExtSky', (0.022, 0.045, 0.085, 1))
flat('M_ExtLedGreen', (0.05, 3.0, 0.4, 1))
flat('M_ExtLamp', (3.0, 2.4, 1.7, 1))
# Pluie : plan additif devant la caméra, défilement par Panner (aucun Tick).
m = new('M_ExtRain')
m.set_editor_property('shading_model', u.MaterialShadingModel.MSM_UNLIT)
m.set_editor_property('blend_mode', u.BlendMode.BLEND_ADDITIVE)


def node(cls, x, y, **props):
    e = MEL.create_material_expression(m, cls, x, y)
    for k, v in props.items():
        e.set_editor_property(k, v)
    return e


uv = node(u.MaterialExpressionTextureCoordinate, -1300, 0, u_tiling=1.4, v_tiling=1.4)
pan = node(u.MaterialExpressionPanner, -1100, 0, speed_x=-0.3, speed_y=-1.3)
MEL.connect_material_expressions(uv, '', pan, 'Coordinate')
fr = node(u.MaterialExpressionFrac, -950, 0)
MEL.connect_material_expressions(pan, '', fr, '')
# On saute la ligne blanche du bord haut de l'image.
mul = node(u.MaterialExpressionMultiply, -850, 0, const_b=0.98)
MEL.connect_material_expressions(fr, '', mul, 'A')
add = node(u.MaterialExpressionAdd, -700, 0, const_b=0.012)
MEL.connect_material_expressions(mul, '', add, 'A')
rain = sample(m, 'rain_overlay', 'color', 0, add)
MEL.connect_material_property(scale(m, rain, 'R', 0.02, 0), '', P.MP_EMISSIVE_COLOR)
done(m)
print('LK PASS')
if not globals().get('LIVE'):
    u.SystemLibrary.quit_editor()
