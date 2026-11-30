"""Pose library + the community cast."""
import math, numpy as np
from mathutils import Matrix, Vector
import mh
from mh import Human, dress, relaxed, A
import retex

SK = dict(
    ycf=('young_caucasian_female', 'young_lightskinned_female_diffuse.png'), ycf2=('young_caucasian_female2', 'young_lightskinned_female_diffuse2.png'),
    ycm=('young_caucasian_male', 'young_lightskinned_male_diffuse.png'), ycm2=('young_caucasian_male2', 'young_lightskinned_male_diffuse2.png'),
    yaf=('young_african_female', 'young_darkskinned_female_diffuse.png'), yam=('young_african_male', 'young_darkskinned_male_diffuse.png'),
    ysf=('young_asian_female', 'young_lightskinned_female_diffuse3.png'), ysm=('young_asian_male', 'young_lightskinned_male_diffuse3.png'),
    mcf=('middleage_caucasian_female', 'middleage_lightskinned_female_diffuse.png'), mcm=('middleage_caucasian_male', 'middleage_lightskinned_male_diffuse.png'),
    maf=('middleage_african_female', 'middleage_darkskinned_female_diffuse.png'), mam=('middleage_african_male', 'middleage_darkskinned_male_diffuse.png'),
    msf=('middleage_asian_female', 'middleage_lightskinned_female_diffuse2.png'), msm=('middleage_asian_male', 'middleage_lightskinned_male_diffuse2.png'),
    ocf=('old_caucasian_female', 'old_lightskinned_female_diffuse.png'), ocm=('old_caucasian_male', 'old_lightskinned_male_diffuse.png'),
    oaf=('old_african_female', 'old_darkskinned_female_diffuse.png'), oam=('old_african_male', 'old_darkskinned_male_diffuse.png'),
    osf=('old_asian_female', 'old_lightskinned_female_diffuse2.png'), osm=('old_asian_male', 'old_lightskinned_male_diffuse2.png'))
RACE = dict(c=(0, 0, 1), a=(1, 0, 0), s=(0, 1, 0))
HAIRT = dict(gray=dict(mix=(.74, .73, .71), mixf=.78), white=dict(mix=(.9, .89, .87), mixf=.85), blond=dict(mix=(.78, .6, .32), mixf=.7),
             auburn=dict(mix=(.42, .16, .07), mixf=.6), black=dict(mul=(.3, .28, .27)), brown=None, dark=dict(mul=(.55, .5, .46)),
             salt=dict(mix=(.5, .5, .5), mixf=.55))


def skin_path(k): return A('skins', SK[k][0], SK[k][1])


# ------------------------------------------------------------------ pose helpers
def arm_ik(h, spec, side, target, pole):
    h.pose(spec); b = h.b
    S = h.bone_pos('upperarm_' + side)
    iu, il, ih = b.bidx['upperarm_' + side], b.bidx['lowerarm_' + side], b.bidx['hand_' + side]
    l1 = np.linalg.norm(h.head[il] - h.head[iu]); l2 = np.linalg.norm(h.head[ih] - h.head[il])
    d = np.asarray(target, float) - S; dist = np.linalg.norm(d); dn = d / dist; dist = min(dist, (l1 + l2) * .985)
    ca = (l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist); a = math.acos(max(-1, min(1, ca)))
    pv = np.asarray(pole, float); pv = pv - dn * pv.dot(dn); pv /= max(np.linalg.norm(pv), 1e-6)
    E = S + dn * l1 * math.cos(a) + pv * l1 * math.sin(a)
    spec['upperarm_' + side] = [('aim', tuple(E - S))]; spec['lowerarm_' + side] = [('aim', tuple(S + dn * dist - E))]
    return S + dn * dist


def hpt(h, bone, off):
    """posed point: bone head + offset (rest axes, scaled by character size)"""
    i = h.b.bidx[bone]; sc = h.scale
    p = h.head[i] + np.asarray(off, float) * sc
    return h.G[i][:3, :3] @ p + h.G[i][:3, 3]


def fingers(spec, side, curl=22, index=None):
    for f in ('index', 'middle', 'ring', 'pinky'):
        c0 = index if (f == 'index' and index is not None) else curl
        for k, c in ((1, c0), (2, c0 * 1.1), (3, c0 * .6)):
            spec['%s_%02d_%s' % (f, k, side)] = [('curl', c)]
    spec['thumb_02_' + side] = [('curl', 8)]


def look(h, spec, M, target, strength=1.0):
    h.pose(spec); t = h.to_char(M, target); eye = hpt(h, 'head', (0, -.08, .04))
    d = t - eye
    yaw = math.degrees(math.atan2(d[0], -d[1])); pitch = -math.degrees(math.atan2(d[2], math.hypot(d[0], d[1])))
    yaw = max(-75, min(75, yaw)) * strength; pitch = max(-42, min(30, pitch)) * strength
    acc = 0
    for bone, fy, fp in (('spine_03', .18, .1), ('neck_01', .34, .35), ('head', .48, .55)):
        ax = (math.cos(math.radians(acc)), math.sin(math.radians(acc)), 0)
        spec[bone] = spec.get(bone, []) + [('axis', ax, pitch * fp), ('rz', yaw * fy)]
        acc += yaw * fy
    return yaw, pitch


def base_pose(kind, h, M, sgn=1):
    """returns spec. sgn=+1 uses left arm as the 'active' arm, -1 the right"""
    sp = relaxed(side_var=np.random.uniform(-.03, .05), curl=np.random.uniform(16, 28))
    a = 'l' if sgn > 0 else 'r'; o = 'r' if sgn > 0 else 'l'
    sp['spine_01'] = [('rx', np.random.uniform(-2, 3))]
    if kind == 'stand': pass
    elif kind == 'hips2':
        for sd, sg in (('l', 1), ('r', -1)):
            arm_ik(h, sp, sd, hpt(h, 'pelvis', (sg * .2, .03, .11)), (sg * 1.0, .9, .2))
            sp['hand_' + sd] = [('aim', (-sg * .25, -.55, -.75))]; fingers(sp, sd, 12)
    elif kind == 'hip1':
        arm_ik(h, sp, a, hpt(h, 'pelvis', (sgn * .2, .03, .11)), (sgn * 1.0, .9, .2))
        sp['hand_' + a] = [('aim', (-sgn * .25, -.55, -.75))]; fingers(sp, a, 12)
    elif kind == 'shade':
        arm_ik(h, sp, a, hpt(h, 'head', (sgn * .115, -.1, .135)), (sgn * 1.0, -.2, -.5))
        sp['hand_' + a] = [('aim', (-sgn * 1.0, -.25, .12))]; fingers(sp, a, 6)
    elif kind == 'scratch':
        arm_ik(h, sp, a, hpt(h, 'head', (sgn * .1, .1, .13)), (sgn * 1.0, .1, .3))
        sp['hand_' + a] = [('aim', (-sgn * .6, .2, .5))]; fingers(sp, a, 30)
    elif kind == 'cheeks':
        for sd, sg in (('l', 1), ('r', -1)):
            arm_ik(h, sp, sd, hpt(h, 'head', (sg * .125, -.07, -.2)), (sg * .8, -.2, -1.0))
            sp['hand_' + sd] = [('aim', (-sg * .15, .1, 1.0))]; fingers(sp, sd, 10)
    elif kind == 'wave':
        sp['upperarm_' + a] = [('aim', (sgn * .75, -.1, .45))]; sp['lowerarm_' + a] = [('aim', (sgn * .25, -.15, 1.0))]; sp['hand_' + a] = [('aim', (sgn * .1, -.1, 1.0))]; fingers(sp, a, 4)
    elif kind == 'pointup':
        sp['upperarm_' + a] = [('aim', (sgn * .35, .25, .85))]; sp['lowerarm_' + a] = [('aim', (sgn * .2, .45, .9))]; sp['hand_' + a] = [('aim', (sgn * .15, .5, .85))]; fingers(sp, a, 70, index=2)
    elif kind == 'pointfwd':
        sp['upperarm_' + a] = [('aim', (sgn * .25, -.8, -.25))]; sp['lowerarm_' + a] = [('aim', (sgn * .05, -1.0, .05))]; fingers(sp, a, 70, index=2)
    elif kind == 'mouth':
        arm_ik(h, sp, a, hpt(h, 'head', (sgn * .03, -.14, -.01)), (sgn * .8, -.1, -1.0))
        sp['hand_' + a] = [('aim', (-sgn * .5, .05, .8))]; fingers(sp, a, 14)
    elif kind == 'chin':
        arm_ik(h, sp, a, hpt(h, 'head', (sgn * .04, -.13, -.21)), (sgn * .7, -.1, -1.0))
        sp['hand_' + a] = [('aim', (-sgn * .3, .1, .9))]; fingers(sp, a, 45)
        arm_ik(h, sp, o, hpt(h, 'spine_02', (sgn * .1, -.16, .02)), (-sgn * 1.0, .1, -.6)); fingers(sp, o, 25)
    elif kind == 'walk':
        sp['thigh_l'] = [('rx', -22)]; sp['calf_l'] = [('rx', 9)]; sp['foot_l'] = [('rx', -6)]
        sp['thigh_r'] = [('rx', 14)]; sp['calf_r'] = [('rx', 26)]; sp['foot_r'] = [('rx', 14)]
        sp['upperarm_l'] = [('aim', (.12, .28, -1))]; sp['lowerarm_l'] = [('aim', (.08, .05, -1))]
        sp['upperarm_r'] = [('aim', (-.12, -.3, -1))]; sp['lowerarm_r'] = [('aim', (-.05, -.6, -.8))]
    elif kind == 'run':
        sp['spine_01'] = [('rx', 9)]
        sp['thigh_l'] = [('rx', -52)]; sp['calf_l'] = [('rx', 62)]
        sp['thigh_r'] = [('rx', 22)]; sp['calf_r'] = [('rx', 48)]; sp['foot_r'] = [('rx', 25)]
        sp['upperarm_r'] = [('aim', (-.15, -.55, -.75))]; sp['lowerarm_r'] = [('aim', (-.05, -.75, .55))]
        sp['upperarm_l'] = [('aim', (.15, .55, -.8))]; sp['lowerarm_l'] = [('aim', (.1, -.25, -.95))]
    return sp


def make(d, M):
    """d: dict(g,age,sk,race,hair,ht,outfit,ot,shoes,eye,pose,sgn,look,expr,w,h,m) -> Human (posed, not built)"""
    np.random.seed(abs(hash(d['id'])) % 10000)
    hu = Human(gender=d['g'], age=d['age'], weight=d.get('w', .5), height=d.get('h', .5), muscle=d.get('m', .5), prop=d.get('prop', .65),
               race=RACE[d.get('race', 'c')], expr=d.get('expr', ()))
    hu.scale = float(hu.V[:13380, 2].max() - hu.V[:13380, 2].min()) / 1.66
    ot = d.get('ot')
    tex = retex.variant(d['outfit'], *ot) if ot else None
    dress(hu, d['outfit'], d.get('shoes', 'shoes01'), d.get('hair'), d.get('eye', 'brown'), d.get('brow', 'eyebrow001'), hat=d.get('hat'), outfit_tex=tex)
    sp = base_pose(d.get('pose', 'stand'), hu, M, d.get('sgn', 1))
    for k, v in d.get('extra', {}).items(): sp[k] = sp.get(k, []) + v
    if d.get('look') is not None: look(hu, sp, M, d['look'], d.get('lookk', 1.0))
    hu.pose(sp); hu.spec = sp
    tints = dict(hair=HAIRT.get(d.get('ht', 'brown')), brows=HAIRT.get(d.get('ht', 'brown')) if d.get('ht') in ('gray', 'white', 'blond', 'salt') else None,
                 outfit=d.get('otint'), shoes=d.get('stint'), hat=d.get('hattint'))
    hu.tints = tints; hu.skin_tex = skin_path(d['sk'])
    return hu
