# extra textures for the full Ouii film: outlined fascia wordmark, the red/pink letter-pattern paper (as on the client's tray liner + wrap)
import random, math
from PIL import Image, ImageFilter, ImageDraw
T='/home/claude/ouii/tex/'
wm=Image.open(T+'ouii_w.png').convert('RGBA'); A=wm.split()[3]
# 1) fascia wordmark: white letters, dark-brown outline + a soft offset edge (reads as thick channel letters)
pad=60; big=Image.new('L',(A.width+2*pad,A.height+2*pad),0); big.paste(A,(pad,pad))
out=big.filter(ImageFilter.MaxFilter(27)); sh=Image.new('L',big.size,0); sh.paste(out,(9,12))
im=Image.new('RGBA',big.size,(60,36,22,0))
edge=Image.new('RGBA',big.size,(60,36,22,255)); im.paste(edge,(0,0),Image.fromarray(__import__('numpy').maximum(__import__('numpy').array(out),__import__('numpy').array(sh))))
white=Image.new('RGBA',big.size,(252,250,246,255)); im.paste(white,(0,0),big)
im.save(T+'ouii_wo.png'); print('ouii_wo',im.size)
# 2) letter-pattern paper: small white wordmarks scattered at angles on red / pink (tileable enough for small props)
def paper(bg,name,S=1024,n=7):
    p=Image.new('RGB',(S,S),bg); r=random.Random(5); small=wm.resize((250,int(250*wm.height/wm.width)),Image.LANCZOS)
    st=S//n
    for j in range(-1,n+1):
        for i in range(-1,n+1):
            g=small.rotate(r.choice((0,90,-90,180,35,-35)),expand=True,resample=Image.BICUBIC)
            x=i*st+(st//2 if j%2 else 0)+r.randint(-12,12); y=j*st+r.randint(-12,12)
            for dx in (0,S,-S):
                for dy in (0,S,-S): p.paste(g,(x+dx,y+dy),g)
    p.save(T+name); print(name)
paper((208,44,40),'liner_red.png'); paper((226,58,104),'liner_pink.png'); paper((240,106,34),'liner_org.png')
