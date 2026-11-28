# Texture assets for the Ouii branch, traced from the user's two reference photos (signs, wall pattern, posters, bowl wrap).
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
T='/home/claude/ouii/tex/'; F='/home/claude/ouii/fonts/'
ORANGE=(240,106,34); CREAM=(246,236,220); NAVY=(27,52,84); BOWL=(232,160,48); WHITE=(250,248,244)
SS=4  # supersample

def wordmark(h, col=WHITE, pad=0.18, tilt=10.0):
    """the 'ouii' wordmark: ring o, round u, two leaning i's with dots (traced from the bowl + round sign). returns RGBA, x-height = h px"""
    S=0.30*h; gap=0.15*h; o_d=1.05*h; u_w=0.98*h; i_w=S*1.04; i_h=0.92*h; dot=S*0.98; dgap=0.14*h
    asc=dot+dgap; W=int(o_d+gap+u_w+gap+i_w+gap*0.95+i_w+2*pad*h+0.25*h); H=int(h+asc+2*pad*h)
    im=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0)); d=ImageDraw.Draw(im); k=SS
    x=pad*h; base=pad*h+asc+h          # baseline y
    def E(cx,cy,rx,ry,fill): d.ellipse(((cx-rx)*k,(cy-ry)*k,(cx+rx)*k,(cy+ry)*k),fill=fill)
    # o
    cx=x+o_d/2; cy=base-h/2; E(cx,cy,o_d/2,o_d/2,col+(255,)); E(cx,cy,o_d/2-S,o_d/2-S,(0,0,0,0)); x+=o_d+gap
    # u : two stems with round tops + half ring at the bottom
    r=u_w/2; top=base-h; cyb=base-r
    d.rounded_rectangle((x*k,top*k,(x+S)*k,(cyb)*k+1),radius=S/2*k,fill=col+(255,)); d.rectangle((x*k,(top+S/2)*k,(x+S)*k,cyb*k),fill=col+(255,))
    d.rounded_rectangle(((x+u_w-S)*k,top*k,(x+u_w)*k,(cyb)*k+1),radius=S/2*k,fill=col+(255,)); d.rectangle(((x+u_w-S)*k,(top+S/2)*k,(x+u_w)*k,cyb*k),fill=col+(255,))
    d.pieslice(((x)*k,(cyb-r)*k,(x+u_w)*k,(cyb+r)*k),0,180,fill=col+(255,))
    d.pieslice(((x+S)*k,(cyb-r+S)*k,(x+u_w-S)*k,(cyb+r-S)*k),0,180,fill=(0,0,0,0)); d.rectangle(((x+S)*k,(top)*k,(x+u_w-S)*k,cyb*k),fill=(0,0,0,0))
    x+=u_w+gap
    # i, i : drawn upright on a tile, rotated, pasted
    for n in range(2):
        tw=int((i_w+0.5*h)*k); th=int((h+asc+0.3*h)*k); t=Image.new('RGBA',(tw,th),(0,0,0,0)); td=ImageDraw.Draw(t)
        cxx=tw/2; by=th-0.15*h*k
        td.rounded_rectangle((cxx-i_w/2*k,by-i_h*k,cxx+i_w/2*k,by),radius=i_w/2*k,fill=col+(255,))
        td.ellipse((cxx-dot/2*k,by-(i_h+dgap+dot)*k,cxx+dot/2*k,by-(i_h+dgap)*k),fill=col+(255,))
        t=t.rotate(-tilt,resample=Image.BICUBIC,center=(cxx,by))
        im.alpha_composite(t,(int((x+i_w/2)*k-cxx),int(base*k-by)))
        x+=i_w+gap*0.95
    im=im.resize((W,H),Image.LANCZOS); bb=im.getbbox(); m=int(0.06*h)
    return im.crop((max(0,bb[0]-m),max(0,bb[1]-m),min(W,bb[2]+m),min(H,bb[3]+m)))

def save(im,name): im.save(T+name); print(name,im.size)

# 1) wordmark, white on transparent
wm=wordmark(420); save(wm,'ouii_w.png')
# 2) wordmark in cream for the big wall panel
wmc=wordmark(330,col=CREAM)
# 3) round sign face (orange with the wordmark) - used on the disc faces
D=1024; disc=Image.new('RGB',(D,D),ORANGE); w2=wordmark(215); disc.paste(w2,((D-w2.width)//2,(D-w2.height)//2-10),w2); save(disc,'ouii_disc.png')
# 4) bowl wrap: yellow band, wordmark front + back
BW,BH=2048,320; bw=Image.new('RGB',(BW,BH),BOWL); w3=wordmark(150)
for u in (0.25,0.75): bw.paste(w3,(int(BW*u-w3.width/2),int(BH*0.56-w3.height/2)),w3)
save(bw,'bowl.png')
# 5) wall pattern: orange with small white rings and dots (tileable)
P=512; pat=Image.new('RGB',(P*SS,P*SS),(236,104,40)); d=ImageDraw.Draw(pat); st=64*SS
for j in range(-1,9):
    for i in range(-1,9):
        cx=i*st+(st//2 if j%2 else 0)+st//2; cy=j*st+st//2; r=19*SS; s=8*SS
        if (i+j)%3==0:
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(252,236,214)); d.ellipse((cx-r+s,cy-r+s,cx+r-s,cy+r-s),fill=(236,104,40))
        elif (i+j)%3==1:
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(200,74,30)); d.ellipse((cx-r+s,cy-r+s,cx+r-s,cy+r-s),fill=(236,104,40)); d.ellipse((cx-5*SS,cy-5*SS,cx+5*SS,cy+5*SS),fill=(252,236,214))
        else:
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(250,160,80)); d.ellipse((cx-r+s,cy-r+s,cx+r-s,cy+r-s),fill=(236,104,40))
save(pat.resize((P,P),Image.LANCZOS),'pattern.png')
# 6) big wall graphic: navy top / orange bottom, giant cream letters stacked and cropped
PW,PH=900,1500; pn=Image.new('RGB',(PW,PH),(232,98,38)); d=ImageDraw.Draw(pn)
d.polygon([(0,0),(PW,0),(PW,PH*0.30),(PW*0.55,PH*0.40),(0,PH*0.36)],fill=NAVY)
d.polygon([(PW*0.62,PH*0.02),(PW,PH*0.0),(PW,PH*0.34)],fill=(214,60,44))
for r_ in range(3): pn.paste(wmc,(70,int(150+r_*430)),wmc)
save(pn,'panel.png')
# 7) Pomy's fascia sign (orange retro script, white soft-serve swirl, cone, black tag) on transparent
def pomys(scale=1.0):
    W,H=int(1500*scale),int(1150*scale); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F+'Lobster-Regular.ttf',int(430*scale)); txt="Pomy's"; bb=d.textbbox((0,0),txt,font=f); tw=bb[2]-bb[0]; x0=(W-tw)//2-bb[0]; y0=int(330*scale)
    # cone (below the y) and swirl (above the m)
    cx=int(W*0.52); ct=y0+bb[3]-int(70*scale)
    d.polygon([(cx-int(95*scale),ct),(cx+int(95*scale),ct),(cx-int(8*scale),ct+int(430*scale))],fill=(214,96,36))
    for q in range(1,5): d.line([(cx-int(95*scale)+q*int(38*scale),ct),(cx-int(40*scale)+q*int(10*scale),ct+int(200*scale))],fill=(180,72,24),width=max(2,int(6*scale)))
    sy=y0+bb[1]+int(18*scale)
    for i,(w_,h_) in enumerate([(210,95),(165,85),(115,75),(62,70)]):
        yy=sy-int(i*62*scale); d.ellipse((cx-int(w_/2*scale),yy-int(h_/2*scale),cx+int(w_/2*scale),yy+int(h_/2*scale)),fill=(250,246,236),outline=(222,214,198),width=max(1,int(5*scale)))
    d.polygon([(cx-int(22*scale),sy-int(215*scale)),(cx+int(26*scale),sy-int(225*scale)),(cx+int(34*scale),sy-int(300*scale))],fill=(250,246,236))
    # letters: dark side first (3D channel-letter look), then the face
    for off,colr in ((int(14*scale),(150,58,20)),(int(7*scale),(190,78,26)),(0,(242,112,40))):
        d.text((x0+off,y0+off),txt,font=f,fill=colr)
    # tag
    f2=ImageFont.truetype(F+'Pacifico-Regular.ttf',int(64*scale)); tg="Deeply delicious"; b2=d.textbbox((0,0),tg,font=f2); tx=cx+int(70*scale); ty=ct+int(120*scale)
    d.rounded_rectangle((tx,ty,tx+b2[2]-b2[0]+int(70*scale),ty+int(120*scale)),radius=int(30*scale),fill=(24,24,28))
    d.text((tx+int(35*scale)-b2[0],ty+int(8*scale)),tg,font=f2,fill=(250,246,236))
    bb=im.getbbox(); return im.crop(bb)
save(pomys(1.0),'pomys.png')
# 8) menu boards (no prices, no readable copy: just the look of the boards in the photo)
def food(d,cx,cy,r,rr):
    kind=rr.randint(0,2)
    if kind==0:   # bowl of loaded fries
        d.ellipse((cx-r,cy-r*0.55,cx+r,cy+r*0.75),fill=(232,160,48)); d.ellipse((cx-r*0.92,cy-r*0.8,cx+r*0.92,cy+r*0.1),fill=(240,196,96))
        for _ in range(7):
            ex=cx+rr.uniform(-.7,.45)*r; ey=cy+rr.uniform(-.7,-.25)*r; d.ellipse((ex,ey,ex+r*.28,ey+r*.22),fill=rr.choice([(190,110,40),(250,214,60),(40,30,30),(214,60,44)]))
    elif kind==1: # burger
        d.pieslice((cx-r,cy-r,cx+r,cy+r),180,360,fill=(214,150,70)); d.rectangle((cx-r,cy,cx+r,cy+r*.18),fill=(96,160,70)); d.rectangle((cx-r,cy+r*.18,cx+r,cy+r*.42),fill=(110,60,40)); d.rounded_rectangle((cx-r,cy+r*.42,cx+r,cy+r*.75),radius=r*.15,fill=(214,150,70))
    else:         # wrap / wings plate
        d.ellipse((cx-r,cy-r*.6,cx+r,cy+r*.7),fill=(244,240,232),outline=(210,204,190),width=3)
        for a in range(4): d.ellipse((cx-r*.7+a*r*.36,cy-r*.3,cx-r*.7+a*r*.36+r*.42,cy+r*.3),fill=(196,96,40))
def menu(seed,w,h,name):
    rr=random.Random(seed); im=Image.new('RGB',(w,h),(248,244,236)); d=ImageDraw.Draw(im)
    rows=3; rh=h/rows
    for r_ in range(rows):
        y=int(r_*rh); d.rectangle((0,y,w,y+int(rh*0.17)),fill=(206,58,48) if r_%2==0 else (38,78,150))
        d.polygon([(0,y+int(rh*.17)),(w*0.5,y+int(rh*.17)),(w*0.42,y+int(rh*.24)),(0,y+int(rh*.24))],fill=(38,78,150) if r_%2==0 else (206,58,48))
        d.rounded_rectangle((w*0.06,y+int(rh*.035),w*0.5,y+int(rh*.125)),radius=8,fill=(250,246,238))
        cols=4
        for c in range(cols):
            cx=int(w*(c+0.5)/cols); cy=y+int(rh*0.55); food(d,cx,cy,int(w/cols*0.33),rr)
            d.rounded_rectangle((cx-w/cols*0.33,y+int(rh*0.80),cx+w/cols*0.33,y+int(rh*0.84)),radius=4,fill=(70,66,60))
            d.rounded_rectangle((cx-w/cols*0.2,y+int(rh*0.88),cx+w/cols*0.2,y+int(rh*0.91)),radius=4,fill=(206,58,48))
    d.rectangle((0,0,w-1,h-1),outline=(206,58,48),width=10)
    lg=wordmark(int(h*0.035)); bg=Image.new('RGB',(lg.width+30,lg.height+16),ORANGE); bg.paste(lg,(15,8),lg); im.paste(bg,(w-bg.width-24,h-bg.height-20))
    save(im,name)
menu(3,720,900,'menu1.png'); menu(8,900,960,'menu2.png')
# 9) window posters
rr=random.Random(5)
p=Image.new('RGB',(700,800),(196,120,40)); d=ImageDraw.Draw(p)
for _ in range(60):
    cx,cy=rr.uniform(0,700),rr.uniform(0,800); a=rr.uniform(0,6.28); s=rr.uniform(90,150)
    pts=[(cx+math.cos(a+q*2.094)*s,cy+math.sin(a+q*2.094)*s) for q in range(3)]; d.polygon(pts,fill=rr.choice([(244,200,96),(236,178,70),(250,214,120),(226,160,60)]),outline=(170,100,36))
    d.ellipse((cx-8,cy-8,cx+8,cy+8),fill=(150,40,34))
save(p.filter(ImageFilter.GaussianBlur(1.2)),'poster_fries.png')
p=Image.new('RGB',(900,800),(226,200,214)); d=ImageDraw.Draw(p)
d.ellipse((230,430,700,690),fill=(250,248,246),outline=(214,206,210),width=6); d.rounded_rectangle((330,420,560,600),radius=40,fill=(70,36,30)); d.ellipse((330,380,560,470),fill=(96,50,40))
for (x,y,r_) in [(520,400,70),(580,360,56),(470,350,50),(560,300,40)]: d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(250,248,244))
d.line([(640,330),(830,200)],fill=(200,196,200),width=14)
f=ImageFont.truetype(F+'Pacifico-Regular.ttf',92); d.text((150,90),"So Sweet",font=f,fill=(120,90,110))
save(p,'poster_cake.png')
p=Image.new('RGB',(500,800),(110,70,150)); d=ImageDraw.Draw(p); d.rectangle((0,0,500,330),fill=(70,40,110)); d.ellipse((120,470,420,770),fill=(244,236,240)); d.ellipse((190,540,350,700),fill=(96,56,40))
for i in range(3): d.rounded_rectangle((90,70+i*70,410,110+i*70),radius=12,fill=(236,226,244))
save(p,'poster_purple.png')
p=Image.new('RGB',(420,800),(222,206,232)); d=ImageDraw.Draw(p)
for cy in (260,560):
    d.ellipse((90,cy-130,330,cy+110),fill=(84,58,44))
    for _ in range(9):
        ex=120+rr.uniform(0,170); ey=cy-90+rr.uniform(0,150); d.ellipse((ex,ey,ex+22,ey+22),fill=(50,32,24))
save(p,'poster_cookie.png')
# 10) small round pink sign + pink stand sign
p=Image.new('RGB',(512,512),(232,84,120)); d=ImageDraw.Draw(p); d.ellipse((36,36,476,476),outline=(250,240,244),width=14)
d.polygon([(206,260),(306,260),(256,420)],fill=(246,214,170))
for i,(w_,h_) in enumerate([(130,64),(100,56),(66,50)]): d.ellipse((256-w_/2,236-i*44-h_/2,256+w_/2,236-i*44+h_/2),fill=(252,248,244))
save(p,'pinksign.png')
p=Image.new('RGB',(700,420),(226,70,96)); d=ImageDraw.Draw(p); f=ImageFont.truetype(F+'Lobster-Regular.ttf',150); d.text((40,110),"Pomy's",font=f,fill=(252,246,240)); d.ellipse((470,90,650,270),fill=(252,246,240)); d.polygon([(535,180),(585,180),(560,250)],fill=(226,70,96)); d.ellipse((530,130,590,185),fill=(226,70,96))
save(p,'pomys_stand.png')
# 11) preview sheet of the logo work against the photo crop
sh=Image.new('RGB',(1500,620),(60,60,64)); ref=Image.open('/home/claude/ouii/ref/f_logo.jpg').resize((700,333)); sh.paste(ref,(20,20))
bwc=bw.crop((int(BW*0.25-350),0,int(BW*0.25+350),BH)); sh.paste(bwc,(760,20)); sh.paste(disc.resize((300,300)),(20,300+20-20+20)); pm=Image.open(T+'pomys.png'); pm2=pm.resize((int(pm.width*0.3),int(pm.height*0.3))); bgp=Image.new('RGB',pm2.size,(30,118,222)); bgp.paste(pm2,(0,0),pm2); sh.paste(bgp,(340,360-20))
sh.paste(Image.open(T+'pattern.png').resize((230,230)),(820,370)); sh.paste(Image.open(T+'panel.png').resize((150,250)),(1070,360)); sh.paste(Image.open(T+'menu2.png').resize((230,245)),(1240,365))
sh.save('/home/claude/ouii/ref/tex_sheet.jpg',quality=90)
