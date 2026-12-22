# Matériaux des plaques : tôle peinte usée, lettres (Unreal TextRender), encre des flèches. Rejouable.
import unreal as u, os
MEL, EAL = u.MaterialEditingLibrary, u.EditorAssetLibrary
SG = '/Game/LOCKDOWN/Environment/Exterior/Signs'
TEX = os.environ['SIGN_TEX']
AT = u.AssetToolsHelpers.get_asset_tools()
def imp(n, srgb, comp):
    t = u.AssetImportTask()
    for k, v in (('filename', TEX + '/' + n + '.png'), ('destination_path', SG), ('automated', True), ('save', False), ('replace_existing', True)): t.set_editor_property(k, v)
    AT.import_asset_tasks([t]); a = u.load_asset(SG + '/' + n)
    a.set_editor_property('srgb', srgb); a.set_editor_property('compression_settings', comp); EAL.save_loaded_asset(a); return a
C = u.TextureCompressionSettings
bc, nm, orm = imp('T_Plaque_BC', True, C.TC_DEFAULT), imp('T_Plaque_N', False, C.TC_NORMALMAP), imp('T_Plaque_ORM', False, C.TC_MASKS)
S = u.MaterialSamplerType; MP = u.MaterialProperty
def fresh(n):
    if EAL.does_asset_exist(SG + '/' + n):
        m = u.load_asset(SG + '/' + n); MEL.delete_all_material_expressions(m); return m
    return AT.create_asset(n, SG, u.Material, u.MaterialFactoryNew())
def tex(m, t, st, x, y):
    e = MEL.create_material_expression(m, u.MaterialExpressionTextureSample, x, y); e.set_editor_property('texture', t); e.set_editor_property('sampler_type', st); return e
def const(m, v, x, y):
    e = MEL.create_material_expression(m, u.MaterialExpressionConstant, x, y); e.set_editor_property('r', v); return e
def c3(m, c, x, y):
    e = MEL.create_material_expression(m, u.MaterialExpressionConstant3Vector, x, y); e.set_editor_property('constant', u.LinearColor(*c, 1)); return e
def link(a, ap, b, bp): assert MEL.connect_material_expressions(a, ap, b, bp), (a, ap, b, bp)
# tôle
m = fresh('M_ExtPlaque')
a, n, o = tex(m, bc, S.SAMPLERTYPE_COLOR, -500, -200), tex(m, nm, S.SAMPLERTYPE_NORMAL, -500, 100), tex(m, orm, S.SAMPLERTYPE_MASKS, -500, 400)
MEL.connect_material_property(a, 'RGB', MP.MP_BASE_COLOR); MEL.connect_material_property(n, 'RGB', MP.MP_NORMAL)
MEL.connect_material_property(o, 'G', MP.MP_ROUGHNESS); MEL.connect_material_property(o, 'B', MP.MP_METALLIC)
MEL.recompile_material(m); EAL.save_loaded_asset(m)
# usure des lettres : bruit projeté en coordonnées du monde (x+y, z), sans rapport avec les UV de la police
def wearmask(m, lo):
    wp = MEL.create_material_expression(m, u.MaterialExpressionWorldPosition, -1100, 500)
    def mask(ch, y):
        e = MEL.create_material_expression(m, u.MaterialExpressionComponentMask, -950, y)
        for c in 'rgba': e.set_editor_property(c, c == ch)
        link(wp, '', e, ''); return e
    ad = MEL.create_material_expression(m, u.MaterialExpressionAdd, -820, 450); link(mask('r', 450), '', ad, 'A'); link(mask('g', 520), '', ad, 'B')
    ap = MEL.create_material_expression(m, u.MaterialExpressionAppendVector, -700, 500); link(ad, '', ap, 'A'); link(mask('b', 600), '', ap, 'B')
    dv = MEL.create_material_expression(m, u.MaterialExpressionMultiply, -600, 500); link(ap, '', dv, 'A'); dv.set_editor_property('const_b', 1 / 150.0)
    t = tex(m, orm, S.SAMPLERTYPE_MASKS, -480, 500); link(dv, '', t, 'UVs')
    ss = MEL.create_material_expression(m, u.MaterialExpressionSmoothStep, -300, 500)
    ss.set_editor_property('const_min', lo); ss.set_editor_property('const_max', lo + .1); link(t, 'R', ss, 'Value'); return ss
INK = (0.012, 0.012, 0.011)
def body(m):
    MEL.connect_material_property(c3(m, INK, -300, -200), '', MP.MP_BASE_COLOR); MEL.connect_material_property(const(m, .62, -300, 0), '', MP.MP_ROUGHNESS)
    m.set_editor_property('blend_mode', u.BlendMode.BLEND_MASKED)
n = 'M_ExtPlaqueTexte'   # copie du matériau de texte d'Unreal : seul le masque est multiplié par l'usure
if EAL.does_asset_exist(SG + '/' + n): EAL.delete_asset(SG + '/' + n)
m = EAL.duplicate_asset('/Engine/EngineMaterials/DefaultTextMaterialOpaque', SG + '/' + n)
old = MEL.get_material_property_input_node(m, MP.MP_OPACITY_MASK); on = MEL.get_material_property_input_node_output_name(m, MP.MP_OPACITY_MASK)
mu = MEL.create_material_expression(m, u.MaterialExpressionMultiply, -100, 300); link(old, on, mu, 'A'); link(wearmask(m, .2), '', mu, 'B')
MEL.connect_material_property(mu, '', MP.MP_OPACITY_MASK)
MEL.connect_material_property(c3(m, INK, -300, -200), '', MP.MP_BASE_COLOR); MEL.connect_material_property(const(m, .62, -300, 0), '', MP.MP_ROUGHNESS)
print('LK clip', m.get_editor_property('opacity_mask_clip_value')); MEL.recompile_material(m); EAL.save_loaded_asset(m)
m = fresh('M_ExtPlaqueEncre'); body(m); MEL.connect_material_property(wearmask(m, .2), '', MP.MP_OPACITY_MASK); MEL.recompile_material(m); EAL.save_loaded_asset(m)
print('LK PASS materiaux')
if __name__ == '__main__' and not globals().get('LIVE'): u.SystemLibrary.quit_editor()
