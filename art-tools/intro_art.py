# Intro scene backgrounds (320x180): night street, hoarder house, pound spotlight.
import sys, os, random, math
from PIL import Image, ImageDraw, ImageFilter
OUT=sys.argv[1]
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'cats2_lib.py')).read())
random.seed(3)
def cat(pal, stripe=None, patches=None, flip=False, dark=1.0, eyes_closed_=False):
    g=copyg(G)
    if stripe: stripes(g)
    if eyes_closed_: g=eyes_closed(g)
    p=dict(pal); p.setdefault('S',stripe or p['D']); p.setdefault('R',(240,30,30)); p.setdefault('C',p['M'])
    im=render(g,p)
    if patches:
        px=im.load()
        for (x,y,c) in patches:
            for dx in range(3):
                for dy in range(3):
                    X,Y=x+dx,y+dy
                    if 0<=X<32 and 0<=Y<32 and px[X,Y][3] and px[X,Y][:3]!=OUTL[:3]: px[X,Y]=c+(255,)
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    if dark!=1.0:
        r,gg,b,a=im.split(); f=lambda v:int(v*dark)
        im=Image.merge('RGBA',(r.point(f),gg.point(f),b.point(f),a))
    return im
def P(**k):
    base=dict(A=None,I=(200,140,140),K=(25,22,30),N=(190,120,110))
    base.update(k); base['A']=base['A'] or base['H']; base.setdefault('T',base['H']); base.setdefault('W',base['M']); return base
BLACK=P(H=(44,42,50),B=(44,42,50),D=(30,28,34),M=(56,54,62),E=(200,220,60))
WHITE=P(H=(236,236,232),B=(236,236,232),D=(206,206,204),M=(250,250,248),E=(80,150,230))
CALICO=P(H=(240,236,226),B=(240,236,226),D=(214,208,196),M=(250,248,240),E=(220,170,60))
ORANGE=P(H=(226,146,64),B=(226,146,64),D=(186,108,40),M=(244,210,160),E=(120,170,60))
ORANGE2=P(H=(214,128,52),B=(214,128,52),D=(170,96,34),M=(236,196,150),E=(200,160,60))
GRAY1=P(H=(128,130,138),B=(128,130,138),D=(100,102,110),M=(176,178,184),E=(220,200,60))
GRAY2=P(H=(152,154,162),B=(152,154,162),D=(120,122,130),M=(200,202,208),E=(140,190,90))
TUX=P(H=(40,38,46),B=(40,38,46),D=(28,26,32),M=(236,236,232),E=(120,190,90))
def paste(bg,im,x,y,scale=1):
    if scale!=1: im=im.resize((int(32*scale),int(32*scale)),Image.NEAREST)
    bg.paste(im,(x,y),im)
def glow(size, color, radius, alpha):
    g=Image.new('RGBA',size,(0,0,0,0)); return g
# ---------------- 1. Night street
im=Image.new('RGBA',(320,180)); d=ImageDraw.Draw(im)
for y in range(0,120):
    t=y/120; d.line([(0,y),(319,y)],fill=(int(14+20*t),int(16+16*t),int(38+26*t)))
for _ in range(60):
    x,y=random.randint(0,319),random.randint(0,70); c=random.choice([(200,200,230),(150,150,190),(255,255,255)]); d.point((x,y),fill=c)
d.ellipse([262,14,282,34],fill=(240,236,210)); d.ellipse([268,14,286,32],fill=(int(14+20*0.15),int(16+16*0.15),int(38+26*0.15)))
# far buildings
x=0
while x<320:
    w=random.randint(26,48); h=random.randint(40,80); col=(26,26,46)
    d.rectangle([x,110-h,x+w,110],fill=col)
    for wx in range(x+4,x+w-4,8):
        for wy in range(110-h+6,106,10):
            if random.random()<0.25: d.rectangle([wx,wy,wx+3,wy+4],fill=(230,190,90) if random.random()<0.7 else (120,150,200))
    x+=w+random.randint(0,6)
# brick wall
d.rectangle([0,74,319,128],fill=(74,44,48))
for r,y in enumerate(range(74,128,6)):
    d.line([(0,y),(319,y)],fill=(52,30,34))
    for bx in range((r%2)*8,320,16): d.line([(bx,y),(bx,y+5)],fill=(52,30,34))
for _ in range(40):
    bx,by=random.randint(0,315),random.randint(76,124); d.rectangle([bx,by,bx+6,by+3],fill=(86,52,56))
d.rectangle([0,72,319,74],fill=(60,40,44))
# graffiti-ish poster
d.rectangle([20,84,44,104],fill=(170,160,140)); d.rectangle([22,86,42,90],fill=(150,70,60))
# sidewalk + street
d.rectangle([0,128,319,179],fill=(58,56,66)); d.line([(0,128),(319,128)],fill=(84,82,94))
for x0 in range(0,320,40): d.line([(x0,129),(x0-14,160)],fill=(46,44,54))
d.rectangle([0,160,319,163],fill=(96,94,104)); d.rectangle([0,164,319,179],fill=(34,34,42))
for x0 in range(10,320,50): d.rectangle([x0,171,x0+20,172],fill=(170,160,100))
# trash can + box + puddle
d.rectangle([248,100,276,130],fill=(34,28,40)); d.rectangle([249,101,275,129],fill=(90,96,104))
for x0 in range(252,276,6): d.line([(x0,102),(x0,128)],fill=(70,76,84))
d.rectangle([246,96,278,101],fill=(34,28,40)); d.rectangle([247,97,277,100],fill=(110,116,124))
d.rectangle([286,112,314,130],fill=(34,28,40)); d.rectangle([287,113,313,129],fill=(150,110,70)); d.line([(287,118),(313,118)],fill=(120,84,50))
d.ellipse([60,140,110,150],fill=(70,74,96))
# lamppost (clear): pole, base, arm, lamp head
LX=196
d.rectangle([LX-4,124,LX+4,132],fill=(34,28,40)); d.rectangle([LX-3,125,LX+3,131],fill=(70,74,84))
d.rectangle([LX-2,20,LX+2,126],fill=(34,28,40)); d.rectangle([LX-1,21,LX+1,125],fill=(84,88,100)); d.line([(LX-1,21),(LX-1,125)],fill=(120,126,140))
d.arc([LX-34,14,LX+2,44],180,270,fill=(34,28,40),width=4); d.arc([LX-33,15,LX+1,43],180,270,fill=(84,88,100),width=2)
d.polygon([(LX-40,26),(LX-24,26),(LX-20,34),(LX-44,34)],fill=(34,28,40)); d.polygon([(LX-39,27),(LX-25,27),(LX-22,33),(LX-42,33)],fill=(70,74,84))
d.rectangle([LX-40,34,LX-24,37],fill=(255,236,170))
# light cone + pool
lay=Image.new('RGBA',(320,180),(0,0,0,0)); ld=ImageDraw.Draw(lay)
for i in range(10):
    a=int(10+i*2); sp=6+i*7
    ld.polygon([(LX-36,37),(LX-28,37),(LX-32+sp*1.2,130),(LX-32-sp*1.2,130)],fill=(255,220,140,a//2))
ld.ellipse([LX-32-70,118,LX-32+70,146],fill=(255,220,140,50)); ld.ellipse([LX-32-45,123,LX-32+45,141],fill=(255,226,160,50))
for r in range(18,2,-3): ld.ellipse([LX-32-r,36-r//2,LX-32+r,36+r//2],fill=(255,230,160,18))
im=Image.alpha_composite(im,lay)
# other strays, different kinds (Gordita is drawn by the game in the light)
paste(im,cat(BLACK,dark=0.8),18,100,1)
paste(im,cat(WHITE,flip=True,dark=0.85),268,99,1)   # in front of can? sits by can
paste(im,cat(CALICO,patches=[(16,14,(210,120,50)),(20,20,(40,38,46)),(12,22,(210,120,50)),(20,4,(40,38,46))],dark=0.8),250,68,1)
paste(im,cat(TUX,flip=True,dark=0.7),70,104,1)
im.save(os.path.join(OUT,'intro_street.png'))
# ---------------- 2. Hoarder house
im=Image.new('RGBA',(320,180),(70,60,52,255)); d=ImageDraw.Draw(im)
for y in range(0,130,1):
    t=y/130; d.line([(0,y),(319,y)],fill=(int(64+20*t),int(56+14*t),int(48+10*t)))
for _ in range(25):
    x,y=random.randint(0,310),random.randint(5,110); r=random.randint(6,16); d.ellipse([x,y,x+r*2,y+r],fill=(78,66,50))
# peeling wallpaper stripes
for x0 in range(0,320,18): d.line([(x0,0),(x0,128)],fill=(76,66,56))
# dirty window
d.rectangle([220,20,268,62],fill=(34,28,40)); d.rectangle([222,22,266,60],fill=(120,130,120)); d.line([(244,22),(244,60)],fill=(34,28,40)); d.line([(222,41),(266,41)],fill=(34,28,40))
for _ in range(30): d.point((random.randint(223,265),random.randint(23,59)),fill=(90,96,86))
d.polygon([(222,60),(266,60),(300,128),(200,128)],fill=(96,94,80))
# floor
d.rectangle([0,128,319,179],fill=(58,46,38))
for y in range(132,180,8): d.line([(0,y),(319,y)],fill=(48,38,30))
# trash piles: bags, boxes, newspaper stacks, cans, bottles
def bag(x,y,w,h,c):
    d.ellipse([x-1,y-1,x+w+1,y+h+1],fill=(20,18,22)); d.ellipse([x,y,x+w,y+h],fill=c); d.ellipse([x+w//4,y+h//5,x+w//2,y+h//3],fill=tuple(min(255,v+30) for v in c))
    d.polygon([(x+w//2-3,y+2),(x+w//2+3,y+2),(x+w//2,y-5)],fill=c)
def box2(x,y,w,h):
    d.rectangle([x,y,x+w,y+h],fill=(34,28,40)); d.rectangle([x+1,y+1,x+w-1,y+h-1],fill=(150,110,70)); d.line([(x+1,y+h//3),(x+w-1,y+h//3)],fill=(190,170,120)); d.line([(x+w//2,y+1),(x+w//2,y+h//3)],fill=(190,170,120))
def news(x,y,n):
    for i in range(n):
        d.rectangle([x,y-i*3,x+22,y-i*3+2],fill=(34,28,40)); d.rectangle([x+1,y-i*3+1,x+21,y-i*3+1],fill=(200,196,180) if i%2 else (180,176,160))
for (x,y,w,h,c) in [(0,96,40,34,(30,40,34)),(30,104,34,28,(40,40,46)),(250,98,44,32,(30,40,34)),(282,108,38,24,(44,44,52)),(196,112,30,20,(34,46,40))]: bag(x,y,w,h,c)
for (x,y,w,h) in [(62,90,30,40),(86,104,26,26),(232,84,22,20),(290,70,30,38)]: box2(x,y,w,h)
news(150,128,6); news(8,92,4)
for (x,y,c) in [(118,124,(170,60,60)),(124,126,(80,140,170)),(214,124,(180,180,60)),(140,126,(170,60,60)),(300,128,(90,150,90))]:
    d.rectangle([x,y,x+3,y+5],fill=(34,28,40)); d.rectangle([x+1,y+1,x+2,y+4],fill=c)
for (x,y) in [(104,118),(270,120)]:
    d.rectangle([x,y,x+3,y+10],fill=(34,28,40)); d.rectangle([x+1,y+1,x+2,y+9],fill=(80,140,90)); d.rectangle([x+1,y-3,x+2,y],fill=(34,28,40))
# gray and orange cats everywhere (siblings)
paste(im,cat(GRAY1,dark=0.75),2,66,1)
paste(im,cat(ORANGE,flip=True,dark=0.75),60,60,1)
paste(im,cat(GRAY2,flip=True,dark=0.8),228,54,1)
paste(im,cat(ORANGE2,dark=0.7),284,40,1)
paste(im,cat(GRAY1,flip=True,dark=0.85,eyes_closed_=True),252,104,1)
paste(im,cat(ORANGE,dark=0.8,stripe=None),30,104,1)
paste(im,cat(GRAY2,dark=0.85),190,104,1)
im.save(os.path.join(OUT,'intro_hoarder.png'))
# ---------------- 3. Pound: pitch dark + spotlight from the top
im=Image.new('RGBA',(320,180),(6,6,10,255)); lay=Image.new('RGBA',(320,180),(0,0,0,0)); ld=ImageDraw.Draw(lay)
for i in range(14):
    sp=4+i*5
    ld.polygon([(160-10-i,0),(160+10+i,0),(160+sp+30,132),(160-sp-30,132)],fill=(255,244,214,7))
ld.ellipse([60,120,260,146],fill=(255,244,214,40)); ld.ellipse([90,124,230,142],fill=(255,244,214,40))
lay=lay.filter(ImageFilter.GaussianBlur(2))
im=Image.alpha_composite(im,lay); d=ImageDraw.Draw(im)
d.rectangle([150,0,170,3],fill=(60,60,66)); d.rectangle([154,3,166,6],fill=(255,250,230))
im.save(os.path.join(OUT,'intro_pound.png'))
# previews
for n in ('intro_street','intro_hoarder','intro_pound'):
    Image.open(os.path.join(OUT,n+'.png')).resize((960,540),Image.NEAREST).save(os.path.join(OUT,'_preview_'+n+'.png'))
print('ok')
