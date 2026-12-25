# Kids' room at night (320x180) for Coco's Night Prank:
# white walls, 2 separate beds with gray sheets, window between the beds, school uniforms (blue shirts, khaki pants) as the mess.
# Drawn in daylight colors; the game darkens it for night. Kids + blankets are drawn by the game.
import sys, random
from PIL import Image, ImageDraw
OUT=sys.argv[1]; random.seed(5)
O=(34,28,40)
im=Image.new('RGB',(320,180)); d=ImageDraw.Draw(im)
def R(x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def box(x0,y0,x1,y1,fill,shade=None,hl=None):
    R(x0,y0,x1,y1,O); R(x0+1,y0+1,x1-1,y1-1,fill)
    if shade: R(x1-2,y0+1,x1-1,y1-1,shade); R(x0+1,y1-2,x1-1,y1-1,shade)
    if hl: R(x0+1,y0+1,x1-3,y0+1,hl); R(x0+1,y0+1,x0+1,y1-3,hl)
WALL=(246,245,240); TOP=(232,228,220); WHITE=(246,245,240); WSH=(214,212,206); WHL=(255,255,252)
GRAY=(150,152,160); GSH=(118,120,130); GHL=(178,180,188)
BLUE=(110,150,214); BSH=(84,118,180); KHAKI=(196,170,120); KSH=(164,140,96)
R(0,0,319,149,WALL); R(0,0,319,8,TOP); R(0,8,319,9,(214,208,198))
# door on the left (The human comes in here)
box(4,66,36,150,WHITE,WSH,WHL); box(8,72,32,106,WHITE,WSH,WHL); box(8,110,32,144,WHITE,WSH,WHL); R(30,108,33,110,(170,176,186))
# window between the beds, night sky outside
X0,X1,Y0,Y1=140,206,30,94
R(X0,Y0,X1,Y1,O)
for y in range(Y0+2,Y1-1):
    t=(y-Y0)/(Y1-Y0); R(X0+2,y,X1-2,y,(int(20+20*t),int(28+26*t),int(64+40*t)))
for (x,y) in ((148,40),(160,52),(190,44),(170,74),(198,64),(152,80),(184,82)): R(x,y,x,y,(255,255,230))
d.ellipse([182,34,194,46],fill=(246,240,206)); d.ellipse([186,32,198,44],fill=(24,32,70))
R(X0+2,Y1-14,X1-2,Y1-2,(18,22,40))   # rooftops/trees silhouette
for x in range(X0+3,X1-12,9): d.ellipse([x,Y1-20,x+10,Y1-8],fill=(18,22,40))
R(X0,Y0,X1,Y0+1,WHITE); R(X0,Y1-1,X1,Y1,WHITE); R(X0,Y0,X0+1,Y1,WHITE); R(X1-1,Y0,X1,Y1,WHITE)
R((X0+X1)//2,Y0,(X0+X1)//2+1,Y1,WHITE); R(X0,(Y0+Y1)//2,X1,(Y0+Y1)//2+1,WHITE)
box(X0-4,Y1,X1+4,Y1+4,WHITE,WSH,WHL)
# night light under the window
box(171,130,177,137,(255,226,160)); R(172,137,176,138,(200,200,196))
# baseboard
R(0,145,319,149,WHITE); R(0,145,319,145,WSH)
# beds: white frames, gray sheets
def bed(x0,x1,headleft):
    hb=x0-3 if headleft else x1-3; fb=x1-2 if headleft else x0-2
    box(hb,88,hb+6,150,WHITE,WSH,WHL)            # headboard
    box(fb,108,fb+5,150,WHITE,WSH,WHL)           # footboard
    box(x0,124,x1,138,WHITE,WSH,WHL)             # frame
    box(x0+1,114,x1-1,125,GRAY,GSH,GHL)          # gray sheets / mattress top
    R(x0+4,139,x0+6,149,O); R(x1-6,139,x1-4,149,O)
    R(x0+8,140,x1-8,149,(40,32,30))              # dark gap under the bed (Coco's hiding spot)
bed(46,134,True); bed(214,304,False)
# school uniforms draped over the footboards
R(128,104,140,118,BLUE); R(128,104,140,104,O); R(131,104,133,108,WHITE); R(138,110,140,120,BSH)
R(212,106,222,126,KHAKI); R(216,116,217,126,KSH); R(212,106,222,106,O)
# floor (dark wood, same as the rest of the house)
R(0,150,319,179,(92,62,44)); R(0,150,319,151,(60,40,28))
for i,y in enumerate(range(152,180,6)):
    d.line([(0,y+5),(319,y+5)],fill=(70,46,32)); off=(i*37)%60
    for x in range(off,320,60): d.line([(x,y),(x,y+5)],fill=(70,46,32))
    for k in range(6):
        gx=random.randint(0,310); d.line([(gx,y+2),(gx+random.randint(4,10),y+2)],fill=(104,72,52))
# a few static uniform bits on the floor (the noisy piles are drawn by the game)
R(84,151,96,154,KHAKI); R(84,151,84,154,O); R(262,151,272,153,BLUE)
im.save(OUT+'/kids_room.png'); im.resize((960,540),Image.NEAREST).save(OUT+'/_preview_kids_room.png'); print('ok')
