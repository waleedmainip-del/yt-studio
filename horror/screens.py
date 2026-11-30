"""Generate screen / dial textures (PIL) used inside the 3D scene."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex')
os.makedirs(OUT, exist_ok=True)
F = '/usr/share/fonts/opentype/inter/'


def font(w, size):
    names = {'reg': 'Inter-Regular.otf', 'med': 'Inter-Medium.otf', 'semi': 'Inter-SemiBold.otf', 'bold': 'Inter-Bold.otf', 'disp': 'InterDisplay-Medium.otf'}
    p = F + names[w]
    if not os.path.exists(p): p = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    return ImageFont.truetype(p, size)


def rr(d, box, r, fill): d.rounded_rectangle(box, r, fill=fill)


def phone_lock(path):
    """lock screen at 3:07 with a message notification from his own number"""
    W, H = 1080, 2340
    im = Image.new('RGB', (W, H), (8, 10, 16)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(10 + 18 * t), int(12 + 10 * t), int(22 + 26 * (1 - t))))
    d.text((W / 2, 300), 'Sunday, 3 November', font=font('med', 52), fill=(220, 224, 232), anchor='mm')
    d.text((W / 2, 520), '3:07', font=font('disp', 300), fill=(240, 242, 248), anchor='mm')
    # notification card
    y0 = 980
    rr(d, (60, y0, W - 60, y0 + 330), 48, (46, 50, 60))
    rr(d, (100, y0 + 40, 180, y0 + 120), 20, (52, 199, 89))
    d.ellipse((118, y0 + 58, 162, y0 + 96), fill=(255, 255, 255))
    d.text((210, y0 + 80), 'MESSAGES', font=font('semi', 38), fill=(190, 194, 204), anchor='lm')
    d.text((W - 110, y0 + 80), 'now', font=font('reg', 38), fill=(170, 174, 184), anchor='rm')
    d.text((110, y0 + 170), 'Daniel (Me)', font=font('bold', 52), fill=(255, 255, 255), anchor='lm')
    d.text((110, y0 + 250), "Don't open the door. He's not me.", font=font('reg', 46), fill=(230, 232, 238), anchor='lm')
    rr(d, (W / 2 - 180, H - 60, W / 2 + 180, H - 46), 7, (220, 222, 230))
    im.save(os.path.join(OUT, 'phone_lock.png'))


def phone_chat(path_prefix):
    """open conversation; two states: typing indicator, message shown"""
    W, H = 1080, 2340
    for state in ('typing', 'msg'):
        im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 330), fill=(22, 22, 24))
        d.text((W / 2, 120), '3:07', font=font('semi', 46), fill=(255, 255, 255), anchor='mm')
        d.ellipse((W / 2 - 60, 160, W / 2 + 60, 280), fill=(120, 126, 140))
        d.text((W / 2, 220), 'D', font=font('semi', 70), fill=(255, 255, 255), anchor='mm')
        d.text((W / 2, 305), 'Daniel (Me)  >', font=font('med', 34), fill=(210, 212, 220), anchor='mm')
        d.text((70, 140), '<', font=font('reg', 70), fill=(10, 132, 255), anchor='lm')
        d.text((W / 2, 430), 'Today 3:07 AM', font=font('med', 32), fill=(140, 140, 148), anchor='mm')
        if state == 'typing':
            rr(d, (60, 500, 300, 620), 60, (38, 38, 42))
            for k in range(3):
                c = (150 - k * 25,) * 3; d.ellipse((105 + k * 60, 540, 145 + k * 60, 580), fill=c)
        else:
            rr(d, (60, 500, 900, 760), 54, (38, 38, 42))
            d.text((110, 570), "Don't open the door.", font=font('reg', 60), fill=(255, 255, 255), anchor='lm')
            d.text((110, 680), "He's not me.", font=font('reg', 60), fill=(255, 255, 255), anchor='lm')
        rr(d, (40, H - 210, W - 40, H - 110), 50, (28, 28, 30))
        d.text((90, H - 160), 'iMessage', font=font('reg', 40), fill=(110, 110, 116), anchor='lm')
        im.save(os.path.join(OUT, 'phone_%s.png' % state))


def clock_face():
    S = 1024; im = Image.new('RGB', (S, S), (236, 228, 210)); d = ImageDraw.Draw(im)
    c = S / 2
    for r_, col in ((500, (60, 48, 38)), (470, (238, 230, 212))):
        d.ellipse((c - r_, c - r_, c + r_, c + r_), fill=col)
    for k in range(60):
        a = math.radians(k * 6 - 90); L = 34 if k % 5 == 0 else 14; w = 10 if k % 5 == 0 else 4
        x0, y0 = c + math.cos(a) * 440, c + math.sin(a) * 440; x1, y1 = c + math.cos(a) * (440 - L), c + math.sin(a) * (440 - L)
        d.line([(x0, y0), (x1, y1)], fill=(30, 26, 22), width=w)
    fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 92)
    for h in range(1, 13):
        a = math.radians(h * 30 - 90)
        d.text((c + math.cos(a) * 345, c + math.sin(a) * 345), str(h), font=fnt, fill=(32, 28, 24), anchor='mm')
    im = im.filter(ImageFilter.GaussianBlur(.6))
    # age / grime
    im.save(os.path.join(OUT, 'clock_face.png'))


def laptop_screen():
    W, H = 1600, 1000
    im = Image.new('RGB', (W, H), (24, 26, 30)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 56), fill=(40, 42, 48))
    for k, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))): d.ellipse((24 + k * 34, 18, 44 + k * 34, 38), fill=c)
    d.rectangle((220, 100, W - 220, H), fill=(236, 236, 232))
    fnt = font('reg', 26)
    import random; r = random.Random(3)
    y = 160
    while y < H - 40:
        x = 290; ln = r.randint(8, 16)
        for _ in range(ln):
            w = r.randint(30, 110)
            if x + w > W - 290: break
            d.rectangle((x, y, x + w, y + 14), fill=(90, 92, 98)); x += w + 12
        y += 40 + (40 if r.random() < .15 else 0)
    im.save(os.path.join(OUT, 'laptop_screen.png'))


if __name__ == '__main__':
    phone_lock(None); phone_chat(None); clock_face(); laptop_screen(); print('ok')
