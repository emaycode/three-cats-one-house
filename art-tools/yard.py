# Backyard picture for Gordita's escape win screen (84x120).
import sys, random
from PIL import Image, ImageDraw
out=sys.argv[1] if len(sys.argv)>1 else '.'
W,H=84,120; im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im); random.seed(4)
R=lambda x0,y0,x1,y1,c: d.rectangle([x0,y0,x1,y1],fill=c)
for y in range(H): t=y/70; R(0,y,W-1,y,(int(150+60*t),int(200+30*t),int(240-10*t)))
d.ellipse([58,8,74,24],fill=(255,236,150)); d.ellipse([61,11,71,21],fill=(255,248,200))
for cx,cy in ((14,18),(40,12)):
    d.ellipse([cx-8,cy-3,cx+8,cy+4],fill=(255,255,255)); d.ellipse([cx-4,cy-6,cx+5,cy+2],fill=(255,255,255))
# tree
R(4,30,10,74,(110,78,52)); d.ellipse([-8,14,24,46],fill=(84,150,80)); d.ellipse([-4,10,20,32],fill=(104,172,92))
# fence
R(0,56,83,58,(240,238,230)); R(0,66,83,68,(240,238,230))
for x in range(2,84,8):
    R(x,50,x+5,80,(250,248,240)); R(x+5,50,x+5,80,(200,196,186)); d.polygon([(x,50),(x+2.5,46),(x+5,50)],fill=(250,248,240))
# grass
R(0,80,83,119,(108,176,84))
for i in range(160):
    x=random.randrange(W); y=random.randrange(80,H); R(x,y,x,y+1,random.choice([(92,156,70),(130,196,100),(84,140,64)]))
for x in range(0,84,3): R(x,78,x,80,(108,176,84))
# flowers
for x,y,c in ((8,90,(240,90,120)),(20,104,(255,210,70)),(70,92,(200,120,230)),(62,108,(240,90,120)),(36,112,(255,255,255)),(76,114,(255,210,70)),(48,88,(255,150,60))):
    R(x,y,x,y+5,(70,130,60)); R(x-1,y-1,x+1,y+1,c); R(x,y,x,y,(255,240,120))
# bird on fence
R(56,40,61,45,(90,110,170)); R(60,38,63,41,(90,110,170)); R(64,39,65,39,(240,170,60)); R(62,39,62,39,(20,20,30)); R(55,43,56,44,(70,90,140)); R(58,46,58,48,(240,170,60))
# outline
d.rectangle([0,0,W-1,H-1],outline=(34,28,40))
im.save(out+'/yard.png'); im.resize((W*4,H*4),Image.NEAREST).save(out+'/_preview_yard.png'); print('ok')
