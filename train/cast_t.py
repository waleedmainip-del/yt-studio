"""Cast of 'The Last Train': Lina (the only one dressed for an ordinary night), the passengers in their best clothes, and the ones waiting."""
import os, numpy as np
from mathutils import Matrix, Vector
from rig import Char
from mh import A
import hair

SKIN = dict(
    ycf=('young_caucasian_female', 'young_lightskinned_female_diffuse.png'), ycf2=('young_caucasian_female2', 'young_lightskinned_female_diffuse2.png'),
    ycm=('young_caucasian_male', 'young_lightskinned_male_diffuse.png'), ycm2=('young_caucasian_male2', 'young_lightskinned_male_diffuse2.png'),
    mcf=('middleage_caucasian_female', 'middleage_lightskinned_female_diffuse.png'), mcm=('middleage_caucasian_male', 'middleage_lightskinned_male_diffuse.png'),
    ocf=('old_caucasian_female', 'old_lightskinned_female_diffuse.png'), ocm=('old_caucasian_male', 'old_lightskinned_male_diffuse.png'),
    yaf=('young_asian_female', 'young_lightskinned_female_diffuse3.png'), yam=('young_asian_male', 'young_lightskinned_male_diffuse3.png'),
    maf=('middleage_asian_female', 'middleage_lightskinned_female_diffuse2.png'), mam=('middleage_asian_male', 'middleage_lightskinned_male_diffuse2.png'),
    oaf=('old_asian_female', 'old_lightskinned_female_diffuse2.png'), oam=('old_asian_male', 'old_lightskinned_male_diffuse2.png'),
    ybf=('young_african_female', 'young_darkskinned_female_diffuse.png'), ybm=('young_african_male', 'young_darkskinned_male_diffuse.png'),
    mbf=('middleage_african_female', 'middleage_darkskinned_female_diffuse.png'), mbm=('middleage_african_male', 'middleage_darkskinned_male_diffuse.png'),
    obf=('old_african_female', 'old_darkskinned_female_diffuse.png'), obm=('old_african_male', 'old_darkskinned_male_diffuse.png'),
)
HAIRCOL = dict(black=dict(mul=(.12, .11, .1)), dark=dict(mul=(.26, .2, .16)), brown=dict(mul=(.42, .3, .2)), auburn=dict(mul=(.5, .26, .16)),
               blond=dict(mul=(.95, .78, .5)), grey=dict(s=.05, v=1.2, mix=(.33, .33, .34), mixf=.62), white=dict(s=.02, v=1.4, mix=(.7, .7, .7), mixf=.78))
STR = dict(black=dict(melanin=1.0, redness=.1), dark=dict(melanin=.93, redness=.25), brown=dict(melanin=.8, redness=.4), auburn=dict(melanin=.7, redness=.75),
           blond=dict(melanin=.3, redness=.3), grey=dict(melanin=.2, redness=.1, gray=.75), white=dict(melanin=.05, redness=.05, gray=.95))


def P(sex, age, skin, hairstyle, haircol, outfit=None, shoes=None, extra=(), tints=None, hat=None, body=None, strands=None):
    return dict(sex=sex, age=age, skin=skin, hair=hairstyle, haircol=haircol, outfit=outfit, shoes=shoes, extra=list(extra), tints=tints or {}, hat=hat, body=body or {}, strands=strands)


def lin(hx):
    hx = hx.lstrip('#'); c = [int(hx[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


BLK = dict(s=0, v=1.6, mul=lin('#202024'))


def PALE(col='#E9E2D0', f=.82): return dict(s=.3, mix=lin(col), mixf=f)


CREAM = dict(s=.12, v=2.3, mul=(1.0, .95, .84)); IVORY = dict(s=.08, v=2.0, mul=(1.0, .97, .9))
CAST = dict(
    # --- the living one: a rust-red knitted sweater and wool trousers - the only warm colour on the train
    lina=P('f', .5, 'ycf2', 'long01', 'dark', None, 'toigo_ankle_boots_female', [('toigo_fisherman_sweater', 'top'), ('toigo_wool_pants', 'bottom')],
           dict(top=dict(s=1.05, v=1.0), bottom=dict(v=.75), shoes=dict(mul=lin('#6A4630'))), body=dict(height=.47, weight=.42)),
    # --- passengers, all in their best: dark suits, deep greens, navy, plum
    oldman=P('m', .92, 'ocm', 'short01', 'white', 'toigo_male_suit_tie_and_jacket', 'toigo_ankle_boots_male', [('toigo_round_glasses_leopard', 'glasses')],
             dict(outfit=dict(s=.6, v=.9), glasses=dict(s=0, v=.3), hat=dict(v=.3)), hat='fedora01', body=dict(height=.45, weight=.5, muscle=.3), strands=False),
    suit3=P('m', .62, 'mcm', 'short04', 'dark', 'toigo_male_suit_3', 'shoes01', tints=dict(shoes=dict(v=.5)), body=dict(height=.58, weight=.55)),
    dbl_m=P('m', .68, 'mbm', 'short02', 'black', 'toigo_male_double-breasted_suit', 'shoes03', tints=dict(outfit=dict(s=.7, v=.8)), body=dict(height=.6, weight=.68)),
    bowtie=P('m', .5, 'yam', 'short03', 'black', 'toigo_suit_with_jacket_and_bowtie', 'shoes01', tints=dict(outfit=dict(v=.75), shoes=dict(v=.45)), body=dict(height=.5, weight=.42)),
    dinner=P('m', .56, 'ycm', 'short02', 'blond', 'toigo_suit_with_dinner_jacket', 'shoes05', tints=dict(outfit=dict(mul=lin('#39425E')), shoes=BLK), body=dict(height=.55, weight=.48)),
    f_dbl=P('f', .6, 'mcf', 'bob01', 'auburn', 'toigo_female_double-breasted_suit', 'toigo_stiletto_booties', tints=dict(outfit=dict(s=.9, v=.62), shoes=BLK), body=dict(height=.52, weight=.5)),
    f_suit=P('f', .62, 'maf', 'bob02', 'black', 'toigo_female_suit', 'toigo_ballet_flats', tints=dict(outfit=dict(v=.8)), body=dict(height=.42, weight=.52)),
    f_suit2=P('f', .52, 'ybf', 'afro01', 'black', 'toigo_female_suit_2', 'toigo_flats', tints=dict(outfit=dict(h=-.41, s=.8, v=.13), shoes=BLK), body=dict(height=.56, weight=.46)),
    shift=P('f', .54, 'ycf', 'ponytail01', 'blond', 'toigo_shift_dress', 'toigo_stiletto_booties', [('toigo_gloves_short', 'gloves')],
            dict(outfit=dict(v=1.5, mul=lin('#26262B')), gloves=BLK, shoes=BLK), body=dict(height=.55, weight=.42)),
    midi=P('f', .5, 'yaf', 'toigo_blunt_bob', 'black', 'toigo_halter_dress_midi', 'toigo_ballet_flats', tints=dict(outfit=dict(h=.47, s=.85, v=.8)), body=dict(height=.48, weight=.4)),
    flapper=P('f', .8, 'ocf', 'short04', 'grey', 'aethelraed_flapper_dress', 'toigo_mj_cloth_shoes', hat='aethelraed_unraed_cloche_hat', tints=dict(outfit=dict(s=.8, v=.8), hat=dict(s=.5, v=.5)), body=dict(height=.4, weight=.55)),
    skirt=P('f', .85, 'oaf', 'braid01', 'white', None, 'toigo_ankle_boots_female', [('toigo_fisherman_sweater', 'top'), ('toigo_long_full_skirt', 'bottom')],
            dict(top=dict(s=0, v=2.2, mul=lin('#4A5370')), bottom=dict(s=.5, v=.8), shoes=BLK), body=dict(height=.4, weight=.6)),
    elegant=P('f', .58, 'mbf', 'short04', 'black', 'female_elegantsuit01', 'shoes04', tints=dict(outfit=dict(s=.6, v=.8)), body=dict(height=.5, weight=.55)),
    m_eleg=P('m', .82, 'oam', 'short01', 'grey', 'male_elegantsuit01', 'shoes01', tints=dict(outfit=dict(v=.8), shoes=dict(v=.45)), body=dict(height=.48, weight=.5)),
    girl=P('f', .2, 'ycf', 'toigo_inverted_bob_with_bangs', 'brown', 'toigo_dress_with_tiered_skirt', 'toigo_ballet_flats', tints=dict(outfit=dict(mul=lin('#5E7CB8'))), body=dict(height=.5, weight=.4)),
    m_char=P('m', .58, 'ycm2', 'short03', 'brown', 'toigo_male_suit_tie_and_jacket', 'shoes03', tints=dict(outfit=dict(s=.5, v=.5, mul=(1, .92, .8)), shoes=BLK), body=dict(height=.56, weight=.5)),
    m_green=P('m', .76, 'mcm', 'short02', 'grey', 'toigo_male_suit_3', 'shoes01', tints=dict(outfit=dict(h=-.2, s=.7, v=.8), shoes=dict(v=.4)), body=dict(height=.52, weight=.6)),
    m_tall=P('m', .5, 'ybm', 'short04', 'black', 'toigo_suit_with_jacket_and_bowtie', 'shoes05', tints=dict(outfit=dict(v=.42), shoes=BLK), body=dict(height=.62, weight=.5)),
    m_dbl2=P('m', .88, 'ocm', 'short04', 'white', 'toigo_male_double-breasted_suit', 'shoes01', tints=dict(outfit=dict(h=.47, s=.55, v=.7), shoes=dict(v=.4)), hat='fedora_cocked', body=dict(height=.5, weight=.62)),
    m_din2=P('m', .66, 'mam', 'short03', 'black', 'toigo_suit_with_dinner_jacket', 'shoes03', tints=dict(outfit=dict(mul=lin('#4A4A50')), shoes=BLK), body=dict(height=.5, weight=.55)),
    f_key=P('f', .56, 'mcf', 'culturalibre_hair_05', 'black', 'toigo_keyhole_neck_dress', 'toigo_stiletto_booties', tints=dict(outfit=dict(v=1.3, mul=lin('#8A5A96')), shoes=BLK), body=dict(height=.5, weight=.45)),
    f_cami=P('f', .5, 'ybf', 'culturalibre_hair_06', 'black', 'toigo_camisole_dress_with_full_skirt', 'toigo_ballet_flats', tints=dict(outfit=dict(h=-.1, s=.9, v=.5), hair=dict(s=0, v=.5, mul=lin('#3A3230'))), body=dict(height=.5, weight=.44)),
    f_knee=P('f', .64, 'maf', 'toigo_curled_under_bob', 'dark', 'toigo_halter_dress_knee_length', 'toigo_mj_cloth_shoes', tints=dict(outfit=dict(h=.5, s=.9, v=.7)), body=dict(height=.46, weight=.52)),
    f_lace=P('f', .74, 'obf', 'bob01', 'grey', None, 'toigo_flats', [('toigo_basic_tucked_t-shirt', 'top'), ('toigo_skirt_with_lace_ruffle', 'bottom')],
             dict(top=dict(mul=lin('#5A7A6E')), bottom=dict(s=.4, v=.45), shoes=BLK), body=dict(height=.44, weight=.6)),
    f_camel=P('f', .7, 'ocf', 'toigo_curled_under_bob', 'white', 'toigo_female_suit', 'toigo_ballet_flats', tints=dict(outfit=dict(v=1.5, mul=lin('#C8A476'))), body=dict(height=.44, weight=.55)),
    f_dbl2=P('f', .54, 'yaf', 'ponytail01', 'black', 'toigo_female_double-breasted_suit', 'toigo_stiletto_booties', tints=dict(outfit=dict(h=-.42, s=.8, v=.5), shoes=BLK), body=dict(height=.5, weight=.42)),
    # --- the ones who were waiting: every one of them in pale, soft colours
    mother=P('f', .74, 'mcf', 'toigo_curled_under_bob', 'dark', None, 'toigo_ballet_flats', [('toigo_fisherman_sweater', 'top'), ('toigo_long_full_skirt', 'bottom')],
             dict(top=dict(s=.1, v=2.5, mul=(1.0, .94, .82)), bottom=PALE('#D9D4C8', .72), shoes=PALE('#CFC6B4', .7), hair=dict(s=.5, v=1.25, mul=lin('#8A7868'))), body=dict(height=.46, weight=.52)),
    wife=P('f', .93, 'ocf', 'braid01', 'white', 'toigo_female_suit', 'toigo_ankle_boots_female', tints=dict(outfit=PALE('#EFE7D2', .8), shoes=dict(v=1.15)), body=dict(height=.38, weight=.55)),
    father=P('m', .9, 'oam', 'short01', 'white', 'male_elegantsuit01', 'shoes01', tints=dict(outfit=PALE('#E6DFCC', .78), shoes=PALE('#CFC6B4', .6)), body=dict(height=.46, weight=.5)),
    husband=P('m', .66, 'mcm', 'short03', 'grey', 'toigo_male_suit_tie_and_jacket', 'shoes01', tints=dict(outfit=PALE('#DDDAD2', .78), shoes=PALE('#CFC6B4', .6)), body=dict(height=.56, weight=.55)),
    grandma=P('f', .9, 'ocf', 'braid01', 'white', None, 'toigo_flats', [('toigo_fisherman_sweater', 'top'), ('toigo_tiered_skirt', 'bottom')],
              dict(top=dict(s=.08, v=2.4, mul=(.96, .95, 1.0)), bottom=dict(s=.12, v=1.2)), body=dict(height=.38, weight=.6)),
    w_din=P('m', .52, 'ybm', 'short02', 'black', 'toigo_suit_with_dinner_jacket', 'shoes05', tints=dict(outfit=dict(v=1.7, s=.3)), body=dict(height=.58, weight=.5)),
    w_tier=P('f', .5, 'yaf', 'toigo_inverted_bob_with_bangs', 'black', 'toigo_dress_with_tiered_skirt', 'toigo_ballet_flats', tints=dict(shoes=dict(v=2.2)), body=dict(height=.47, weight=.42)),
    w_cami=P('f', .6, 'mbf', 'bob01', 'black', 'toigo_camisole_dress_with_full_skirt', 'toigo_flats', tints=dict(outfit=dict(s=.15, v=1.35, mul=(1.0, .97, .9)), shoes=dict(v=1.5)), body=dict(height=.5, weight=.5)),
    w_suit=P('m', .78, 'ocm', 'short02', 'grey', 'toigo_male_suit_3', 'shoes01', tints=dict(outfit=PALE('#D8DCE4', .8), shoes=PALE('#CFC6B4', .6)), body=dict(height=.52, weight=.55)),
    w_fsuit=P('f', .68, 'oaf', 'bob01', 'grey', 'female_elegantsuit01', 'toigo_ballet_flats', tints=dict(outfit=PALE('#EAE2D0', .75), shoes=PALE('#D8CFBC', .7)), body=dict(height=.42, weight=.52)),
    w_boy=P('m', .5, 'ycm2', 'short04', 'brown', 'toigo_suit_with_jacket_and_bowtie', 'shoes01', tints=dict(outfit=PALE('#E8E1CF', .78), shoes=PALE('#CFC6B4', .6)), body=dict(height=.54, weight=.45)),
    w_knee=P('f', .5, 'ycf', 'toigo_curled_under_bob', 'blond', 'toigo_halter_dress_knee_length', 'toigo_ballet_flats', tints=dict(outfit=PALE('#F0E9E0', .8), shoes=PALE('#D8CFBC', .7)), body=dict(height=.5, weight=.42)),
    w_dbl=P('m', .7, 'mbm', 'short01', 'grey', 'toigo_male_double-breasted_suit', 'shoes03', tints=dict(outfit=PALE('#E4DDCB', .78), shoes=PALE('#CFC6B4', .6)), body=dict(height=.58, weight=.62)),
    # --- the living world
    rescuer=P('m', .6, 'mcm', 'short02', 'dark', 'male_casualsuit05', 'culturalibre_male_boots', tints=dict(outfit=dict(s=.6, mix=lin('#E0531A'), mixf=.7)), body=dict(height=.6, weight=.6)),
)
PASSENGERS = ['oldman', 'suit3', 'dbl_m', 'bowtie', 'dinner', 'f_dbl', 'f_suit', 'f_suit2', 'shift', 'midi', 'flapper', 'skirt', 'elegant', 'm_eleg', 'girl', 'm_char', 'm_green', 'm_tall',
              'm_dbl2', 'm_din2', 'f_key', 'f_cami', 'f_knee', 'f_lace', 'f_camel', 'f_dbl2']
WAITING = ['wife', 'father', 'husband', 'grandma', 'w_din', 'w_tier', 'w_cami', 'w_suit', 'w_fsuit', 'w_boy', 'w_knee', 'w_dbl']


def make(name, M, subsurf=1, strands=True):
    d = CAST[name]; f = d['sex'] == 'f'
    b = dict(gender=0.0 if f else 1.0, age=d['age'], muscle=.45 if f else .55, weight=.48, height=.5 if f else .62, prop=.6 if f else .7); b.update(d['body'])
    tints = dict(hair=HAIRCOL[d['haircol']], brows=dict(mul=tuple(min(1, x * 1.3) for x in HAIRCOL[d['haircol']].get('mul', (.6, .6, .6)))), eyes=dict(s=.6, v=.55))
    tints.update(d['tints'])
    c = Char(name, M, **b, outfit=d['outfit'], shoes=d['shoes'], hairstyle=d['hair'], eye='brown', tints=tints, subsurf=subsurf,
             skin_tex=A('skins', *SKIN[d['skin']]), extra=d['extra'], hat=d['hat'])
    if strands and d['hair'] and d['strands'] is not False:
        kw = dict(n=22000, length=(.02, .045), droop=.55, lift=.003, frizz=.0014); kw.update(STR[d['haircol']]); kw.update(d['strands'] or {})
        hair.attach(c, seed=sum(map(ord, name)), **kw)
    c.who = name
    return c
