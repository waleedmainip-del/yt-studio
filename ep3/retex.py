"""Make recoloured, logo-free variants of the MakeHuman clothes textures."""
from PIL import Image
import numpy as np, os
from scipy import ndimage as ndi
C = '/home/claude/vid/mh/assets/clothes/'; OUT = '/home/claude/vid/real/tex/'

def hsv(a):
    a = a[..., :3].astype(np.float32) / 255; mx = a.max(-1); mn = a.min(-1); d = mx - mn
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    h = np.zeros_like(mx); m = d > 1e-6
    h = np.where(m & (mx == r), ((g - b) / np.maximum(d, 1e-6)) % 6, h); h = np.where(m & (mx == g), (b - r) / np.maximum(d, 1e-6) + 2, h); h = np.where(m & (mx == b), (r - g) / np.maximum(d, 1e-6) + 4, h)
    return h * 60, s, mx

def hx(c):
    c = c.lstrip('#'); return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)

REG = {
    'female_casualsuit01': lambda X, Y: (Y < .445) | ((X > .725) & (Y > .58)),
    'female_casualsuit02': lambda X, Y: (Y < .41) | ((X > .725) & (Y > .58)),
    'female_sportsuit01': lambda X, Y: (Y < .445) | ((X > .725) & (Y > .58)),
    'male_casualsuit02': lambda X, Y: (Y < .43) | ((X > .72) & (Y > .6)),
    'male_casualsuit04': lambda X, Y: (Y < .41),
    'male_casualsuit06': lambda X, Y: (Y < .44),
}
DENIM = dict(blue=None, dark=(None, .9, .5), black=(None, .12, .3), khaki=(36, .5, 1.25), gray=(None, .1, .8), olive=(70, .55, .75), brown=(25, .7, .55), cream=(40, .22, 1.6), indigo=(None, 1.1, .38))

def variant(outfit, shirt, trim=None, denim='blue', name=None):
    name = name or '%s__%s_%s' % (outfit, shirt.lstrip('#'), denim)
    dst = OUT + name + '.png'
    if os.path.exists(dst): return dst
    im = np.array(Image.open(C + outfit + '/' + outfit + '_diffuse.png').convert('RGBA')).astype(np.float32)
    H, W = im.shape[:2]; Y, X = np.mgrid[0:H, 0:W]; X = X / W; Y = Y / H
    reg = REG[outfit](X, Y); h, s, v = hsv(im)
    tc = hx(shirt); trc = hx(trim) if trim else tc * .8
    if outfit == 'male_casualsuit06':
        base = 207.0
        dev = (np.abs(im[..., :3] - base).max(-1) > 10) & reg
        dev = ndi.binary_dilation(dev, iterations=3)
        im[dev, :3] = base
        im[reg, :3] = tc[None, :] * (im[reg, :3] / base)
    else:
        blue = reg & (h > 190) & (h < 240) & (s > .42)
        orange = reg & (h > 8) & (h < 55) & (s > .45)
        strict = blue & (s > .58)
        filled = ndi.binary_fill_holes(ndi.binary_closing(strict, iterations=2))
        holes = ndi.binary_dilation(filled & ~strict, iterations=2) & reg
        vref = np.median(v[strict]) if strict.any() else .55
        sh = np.clip(v / vref, .35, 1.6)
        im[blue, :3] = tc[None, :] * sh[blue][:, None]
        im[holes, :3] = tc[None, :]
        im[orange & ~holes, :3] = trc[None, :] * np.clip(v[orange & ~holes] / .9, .5, 1.2)[:, None]
        # soften the filled patch edge
        soft = ndi.binary_dilation(holes, iterations=3)
        blur = np.stack([ndi.gaussian_filter(im[..., k], 2.0) for k in range(3)], -1)
        im[soft, :3] = blur[soft]
    dn = DENIM[denim]
    if dn is not None:
        den = ~reg & (h > 185) & (h < 235) & (s > .15) if outfit != 'female_sportsuit01' else ~reg & (v < .35)
        hh = np.where(den, dn[0] if dn[0] is not None else h, h); ss = np.clip(np.where(den, s * dn[1] if dn[0] is None else dn[1] * np.clip(s / .5, .5, 1.3), s), 0, 1); vv = np.clip(np.where(den, v * dn[2], v), 0, 1)
        if outfit == 'female_sportsuit01':
            vv = np.where(den, np.clip(v * dn[2] * 2.2, 0, 1), v); ss = np.where(den, dn[1] if dn[0] is not None else .0, s)
        c = vv * ss; hp = hh / 60; x = c * (1 - np.abs(hp % 2 - 1)); z = np.zeros_like(c)
        hp3 = hp[..., None]
        rgb = np.select([hp3 < 1, hp3 < 2, hp3 < 3, hp3 < 4, hp3 < 5, hp3 >= 5], [np.stack([c, x, z], -1), np.stack([x, c, z], -1), np.stack([z, c, x], -1), np.stack([z, x, c], -1), np.stack([x, z, c], -1), np.stack([c, z, x], -1)])
        rgb = (rgb + (vv - c)[..., None]) * 255
        im[den, :3] = rgb[den]
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(dst)
    return dst

if __name__ == '__main__':
    print(variant('female_casualsuit01', '#C9483B', '#F2E6D0', 'dark'))
    print(variant('male_casualsuit02', '#3E6B4A', '#D9C7A0', 'khaki'))
    print(variant('male_casualsuit04', '#D8A531', '#5A3A1E', 'black'))
    print(variant('male_casualsuit06', '#7FA8C9', None, 'indigo'))
    print(variant('female_sportsuit01', '#8E5AA8', '#F2E6D0', 'gray'))
    print(variant('female_casualsuit02', '#F0E8DA', '#B5523B', 'blue'))
