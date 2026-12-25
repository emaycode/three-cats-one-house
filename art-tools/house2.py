# Cozy morning house background (480x180) with its final colors. Same layout/coords as before.
import sys, os, random
from PIL import Image, ImageDraw
OUT=sys.argv[1]; random.seed(7)
O=(34,28,40)
im=Image.new('RGB',(480,180)); d=ImageDraw.Draw(im)
def R(x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def box(x0,y0,x1,y1,fill,shade=None,hl=None):
    R(x0,y0,x1,y1,O); R(x0+1,y0+1,x1-1,y1-1,fill)
    if shade: R(x1-2,y0+1,x1-1,y1-1,shade); R(x0+1,y1-2,x1-1,y1-1,shade)
    if hl: R(x0+1,y0+1,x1-3,y0+1,hl); R(x0+1,y0+1,x0+1,y1-3,hl)
WALL_K=(250,242,228); WALL_L=(247,241,231); TOP=(234,222,204)
WHITE=(246,245,240); WSH=(214,212,206); WHL=(255,255,252); SILVER=(170,176,186)
# walls
R(0,0,179,149,WALL_K); R(184,0,339,149,WALL_L)
# bathroom tiles
R(344,0,479,149,(244,244,242))
for y in range(0,150,10): d.line([(344,y),(479,y)],fill=(212,212,208))
for row,y in enumerate(range(0,150,10)):
    off=0 if row%2==0 else 6
    for x in range(344+off,480,12): d.line([(x,y),(x,min(149,y+9))],fill=(212,212,208))
# ceiling strip + dividers (door frames)
R(0,0,479,8,TOP); R(0,8,479,9,(220,206,186))
for x0 in (180,340): R(x0,0,x0+3,150,(214,196,170)); R(x0,0,x0,150,(190,170,146))
# morning sunlight shafts (warm, soft) across walls
sun=Image.new('RGBA',(480,180),(0,0,0,0)); sd=ImageDraw.Draw(sun)
for x in (20,70,215,250,380,420):
    sd.polygon([(x,10),(x+22,10),(x+62,150),(x+40,150)],fill=(255,226,150,40))
im.paste(Image.alpha_composite(im.convert('RGBA'),sun).convert('RGB'))
d=ImageDraw.Draw(im)
# baseboards
for (a,b) in ((0,179),(184,339)): R(a,145,b,149,WHITE); R(a,145,b,145,WSH)
# ---------- floor: dark wood planks
R(0,150,479,179,(92,62,44)); R(0,150,479,151,(60,40,28))
for i,y in enumerate(range(152,180,6)):
    d.line([(0,y+5),(479,y+5)],fill=(70,46,32))
    off=(i*37)%60
    for x in range(off,480,60): d.line([(x,y),(x,y+5)],fill=(70,46,32))
    for k in range(10):
        gx=random.randint(0,470); d.line([(gx,y+2),(gx+random.randint(4,10),y+2)],fill=(104,72,52))
# ---------- KITCHEN
# upper cabinets (white, silver handles)
box(4,28,98,62,WHITE,WSH,WHL); R(51,29,51,61,O)
for x in (47,54): R(x,50,x+1,56,SILVER)
box(102,28,148,52,WHITE,WSH,WHL); R(125,29,125,51,O)
for x in (121,128): R(x,42,x+1,47,SILVER)
# counter base + gray top
box(4,112,98,150,WHITE,WSH)
R(2,106,100,112,O); R(3,107,99,111,(128,130,138)); R(3,107,99,107,(156,158,166)); R(3,111,99,111,(104,106,114))
for x0 in (6,31):
    box(x0,115,x0+23,147,WHITE,WSH,WHL)
R(26,128,27,134,SILVER); R(34,128,35,134,SILVER)
for i in range(5):
    y=114+i*7; box(57,y,96,y+6,WHITE,WSH); R(73,y+3,80,y+3,SILVER)
# microwave on counter
box(8,90,40,106,(236,236,232),WSH); R(11,93,31,103,O); R(12,94,30,102,(60,62,72)); R(13,95,18,96,(110,114,128))
R(34,93,37,94,(120,124,132)); R(34,97,37,98,(120,124,132)); R(34,101,37,102,(60,200,120))
# stainless fridge
R(104,72,146,150,O); R(105,73,145,149,(196,202,210)); R(105,100,145,101,O)
R(108,74,110,148,(228,232,238)); R(141,74,144,148,(166,172,182))
R(112,80,113,94,(130,136,146)); R(112,106,113,124,(130,136,146))
# fridge magnets
box(116,76,128,86,(250,248,240)); R(118,78,126,84,(150,190,220)); R(119,82,121,84,(214,160,120)); R(123,81,125,84,(214,160,120)); R(121,75,122,76,(230,70,80))
box(131,78,142,92,(255,255,255)); d.line([(133,88),(136,81),(139,87)],fill=(240,80,120)); d.ellipse([133,80,137,84],outline=(255,190,0)); R(136,77,137,78,(70,140,230))
box(130,104,140,116,(250,250,246)); [R(132,107+k*3,138,107+k*3,(160,160,170)) for k in range(3)]; R(134,103,135,104,(60,170,90))
# front door: white, silver handle
R(150,70,177,150,O); R(151,71,176,149,WHITE); R(174,71,176,149,WSH)
box(154,75,173,104,WHITE,WSH,WHL); box(154,108,173,144,WHITE,WSH,WHL)
R(170,110,173,112,SILVER); R(170,110,170,115,SILVER)
# light switch + rug by door
box(156,56,161,63,WHITE,WSH); R(158,58,159,61,(200,200,196))
# ---------- LAUNDRY (offsets from layout)
# white washer + dryer stacked
for (y0,y1) in ((60,104),(105,149)):
    box(200,y0,244,y1,WHITE,WSH,WHL)
    R(201,y0+1,243,y0+7,(232,232,228)); R(201,y0+8,243,y0+8,WSH)
    R(232,y0+3,235,y0+5,SILVER); R(226,y0+3,228,y0+5,(120,124,132)); R(205,y0+3,215,y0+4,(150,200,230))
    cx,cy=222,(y0+y1)//2+3
    d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=O); d.ellipse([cx-11,cy-11,cx+11,cy+11],fill=(200,204,210))
    d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=(150,178,200)); R(cx-5,cy-6,cx-3,cy-3,(214,230,240))
# white cabinet (Ash hides inside)
box(260,100,325,149,WHITE,WSH,WHL); R(292,101,292,148,O)
box(263,104,290,145,WHITE,WSH,WHL); box(294,104,322,145,WHITE,WSH,WHL)
R(287,120,288,128,SILVER); R(296,120,297,128,SILVER)
# white shelf with orange + blue detergent
R(258,55,328,59,O); R(259,56,327,58,WHITE); R(259,58,327,58,WSH)
box(266,38,280,55,(240,130,40),(206,100,26),(255,170,90)); R(270,34,276,38,O); R(271,35,275,37,(240,130,40)); box(269,43,277,50,(255,240,220))
box(286,40,300,55,(60,120,220),(40,90,180),(110,160,240)); R(290,36,296,40,O); R(291,37,295,39,(60,120,220)); box(289,45,297,51,(240,246,255))
# rectangle laundry basket on floor (left of washer)
R(185,132,198,150,O); R(186,133,197,149,(214,190,150))
for y in range(135,149,3): R(186,y,197,y,(186,160,120))
R(187,130,191,133,(120,150,200)); R(192,131,196,133,(230,120,140))
# ---------- BATHROOM
# black towel on a bar
R(352,40,372,41,SILVER); box(354,41,370,72,(36,34,40),(22,20,26),(70,68,78)); R(355,66,369,67,(70,68,78))
# tub
R(375,115,465,150,O); R(376,116,464,149,(252,252,250)); R(376,116,464,119,(226,228,234)); R(462,120,464,149,WSH); R(376,146,464,149,WSH)
R(448,95,452,115,O); R(449,96,451,114,SILVER); R(440,95,452,98,O); R(441,96,451,97,SILVER)
# curtain rod + black curtain bunched left
R(372,20,467,22,SILVER); R(372,22,467,22,(130,134,142))
R(374,23,412,112,O)
for i,x in enumerate(range(375,412,4)):
    R(x,23,x+3,111,(44,42,50) if i%2==0 else (30,28,34)); R(x,23,x,111,(70,68,78))
for x in range(376,412,6): R(x,21,x+1,24,(150,154,160))
# black bath mat on floor in front of tub
R(392,150,440,154,O); R(393,150,439,153,(40,38,46)); R(393,150,439,150,(70,68,78))
im.save(os.path.join(OUT,'house_bg.png'))
im.resize((1440,540),Image.NEAREST).save(os.path.join(OUT,'_preview_house.png'))
print('ok')
