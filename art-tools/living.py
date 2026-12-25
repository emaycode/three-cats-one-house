# Living room (210x180) that sits LEFT of the kitchen in Gordita's level. Same style as _house2.py.
import sys, random
from PIL import Image, ImageDraw
OUT=sys.argv[1]; random.seed(11)
O=(34,28,40)
LW=210
im=Image.new('RGB',(LW,180)); d=ImageDraw.Draw(im)
def R(x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def box(x0,y0,x1,y1,fill,shade=None,hl=None):
    R(x0,y0,x1,y1,O); R(x0+1,y0+1,x1-1,y1-1,fill)
    if shade: R(x1-2,y0+1,x1-1,y1-1,shade); R(x0+1,y1-2,x1-1,y1-1,shade)
    if hl: R(x0+1,y0+1,x1-3,y0+1,hl); R(x0+1,y0+1,x0+1,y1-3,hl)
WALL=(247,241,231); TOP=(234,222,204); WHITE=(246,245,240); WSH=(214,212,206); WHL=(255,255,252)
R(0,0,LW-1,149,WALL); R(0,0,LW-1,8,TOP); R(0,8,LW-1,9,(220,206,186))
R(LW-4,0,LW-1,150,(214,196,170)); R(LW-4,0,LW-4,150,(190,170,146))   # opening into the kitchen
# window with the outside view (flowers, bugs, birds)
WX0,WX1,WY0,WY1=12,112,36,103
R(WX0,WY0,WX1,WY1,O)
for y in range(WY0+2,WY1-1):
    t=(y-WY0)/(WY1-WY0); R(WX0+2,y,WX1-2,y,(int(150+70*t),int(205+30*t),int(242-6*t)))
d.ellipse([WX0+34,WY0+6,WX0+46,WY0+18],fill=(255,240,170))
d.ellipse([WX0+6,WY0+10,WX0+22,WY0+17],fill=(255,255,255)); d.ellipse([WX0+10,WY0+7,WX0+19,WY0+14],fill=(255,255,255))
R(WX0+2,WY0+44,WX1-2,WY1-2,(108,176,84))
for i in range(40):
    x=random.randint(WX0+3,WX1-3); y=random.randint(WY0+45,WY1-3); R(x,y,x,y,random.choice([(92,156,70),(130,196,100)]))
d.ellipse([WX0+40,WY0+22,WX0+58,WY0+46],fill=(84,150,80)); R(WX0+48,WY0+40,WX0+50,WY0+48,(110,78,52))
for x,y,c in ((WX0+8,WY0+52,(240,90,120)),(WX0+18,WY0+58,(255,210,70)),(WX0+30,WY0+54,(200,120,230)),(WX0+44,WY0+60,(255,255,255)),(WX0+52,WY0+53,(240,90,120))):
    R(x,y,x,y+4,(70,130,60)); R(x-1,y-1,x+1,y+1,c)
R(WX0+20,WY0+28,WX0+23,WY0+30,(90,110,170)); R(WX0+23,WY0+27,WX0+24,WY0+28,(90,110,170)); R(WX0+25,WY0+28,WX0+25,WY0+28,(240,170,60))  # bird
R(WX0+36,WY0+40,WX0+37,WY0+41,(255,200,60)); R(WX0+35,WY0+39,WX0+35,WY0+39,(255,255,255)); R(WX0+38,WY0+39,WX0+38,WY0+39,(255,255,255))  # butterfly
d.ellipse([WX0+74,WY0+18,WX0+94,WY0+46],fill=(96,162,86)); R(WX0+83,WY0+40,WX0+85,WY0+48,(110,78,52))
for x,y,c in ((WX0+64,WY0+55,(255,210,70)),(WX0+72,WY0+61,(240,90,120)),(WX0+88,WY0+56,(200,120,230)),(WX0+94,WY0+62,(255,150,60))):
    R(x,y,x,y+4,(70,130,60)); R(x-1,y-1,x+1,y+1,c)
d.ellipse([WX0+60,WY0+8,WX0+74,WY0+14],fill=(255,255,255))
R(WX0+68,WY0+34,WX0+69,WY0+35,(255,150,200)); R(WX0+67,WY0+33,WX0+67,WY0+33,(255,255,255)); R(WX0+70,WY0+33,WX0+70,WY0+33,(255,255,255))  # 2nd butterfly
# frame + cross bars + curtains
R(WX0,WY0,WX1,WY0+1,WHITE); R(WX0,WY1-1,WX1,WY1,WHITE); R(WX0,WY0,WX0+1,WY1,WHITE); R(WX1-1,WY0,WX1,WY1,WHITE)
R(WX0+33,WY0,WX0+34,WY1,WHITE); R(WX0+66,WY0,WX0+67,WY1,WHITE); R(WX0,(WY0+WY1)//2,WX1,(WY0+WY1)//2+1,WHITE)
# deep window sill (Gordita's spot)
box(8,103,116,108,WHITE,WSH,WHL)
# sunlight shaft from the window onto the floor
sun=Image.new('RGBA',(LW,180),(0,0,0,0)); sd=ImageDraw.Draw(sun)
sd.polygon([(14,108),(110,108),(160,150),(60,150)],fill=(255,226,150,46))
im.paste(Image.alpha_composite(im.convert('RGBA'),sun).convert('RGB')); d=ImageDraw.Draw(im)
# picture frames over the couch
box(150,46,170,64,(250,248,240)); R(152,48,168,62,(150,190,220)); R(155,55,158,62,(214,160,120)); R(161,53,164,62,(90,70,60))
box(176,50,192,62,(250,248,240)); R(178,52,190,60,(240,200,120))
# cozy couch (back top is a high spot)
COUCH=(52,50,58); CSH=(30,28,36); CHL=(84,82,94)
box(138,106,204,130,COUCH,CSH,CHL)                 # back
box(134,118,208,140,COUCH,CSH,CHL)                 # seat
box(132,112,142,140,COUCH,CSH,CHL); box(200,112,210,140,COUCH,CSH,CHL)  # arms
R(170,120,171,138,CSH)
box(146,110,162,122,(70,68,78),(44,42,50),(98,96,108))   # cushion
R(138,140,141,149,O); R(202,140,205,149,O)          # legs
# baseboard + plant
R(0,145,LW-5,149,WHITE); R(0,145,LW-5,145,WSH)
# cactus in a pot, next to the sofa
CG=(92,158,88); CD=(64,120,64); CL=(130,190,110)
box(112,136,126,149,(200,120,80),(170,96,62),(222,146,104)); R(111,136,127,138,(180,104,70)); R(111,136,127,136,O)
box(115,113,123,136,CG,CD,CL)                        # main stem
R(116,112,122,112,O); R(117,111,121,111,O)
box(108,121,114,127,CG,CD,CL); box(107,115,111,124,CG,CD,CL)   # left arm
box(124,126,129,131,CG,CD,CL); box(126,119,130,128,CG,CD,CL)   # right arm
for (x,y) in ((117,116),(120,121),(117,126),(120,131),(109,117),(128,122)): R(x,y,x,y,(240,240,220))
R(118,109,119,110,(240,110,150))                     # little pink flower on top
# floor (matches the house)
R(0,150,LW-1,179,(92,62,44)); R(0,150,LW-1,151,(60,40,28))
for i,y in enumerate(range(152,180,6)):
    d.line([(0,y+5),(LW-1,y+5)],fill=(70,46,32)); off=(i*37)%60
    for x in range(off-60,LW,60): d.line([(x+40,y),(x+40,y+5)],fill=(70,46,32))
    for k in range(4):
        gx=random.randint(0,LW-10); d.line([(gx,y+2),(gx+random.randint(4,10),y+2)],fill=(104,72,52))
# rug

im.save(OUT+'/living_bg.png')
# preview: living room + house side by side
try:
    h=Image.open(OUT+'/house_bg.png'); p=Image.new('RGB',(LW+480,180)); p.paste(im,(0,0)); p.paste(h,(LW,0)); p.resize(((LW+480)*2,360),Image.NEAREST).save(OUT+'/_preview_living.png')
except Exception as e: print(e)
print('ok')
