# Original slim the human, taller and in proportion with the house (32x72 frames; about door height).
import sys, os
from PIL import Image, ImageDraw
OUT=sys.argv[1]
O=(34,28,40,255)
def R(d,x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def person(f, arm=True):
    im=Image.new("RGBA",(32,72),(0,0,0,0)); d=ImageDraw.Draw(im)
    skin=(198,140,100,255); hair=(16,14,18,255); shirt=(62,60,72,255); pants=(44,42,52,255); hl=(84,82,96,255)
    # long hair behind
    R(d,8,2,13,38,hair); R(d,9,38,12,40,hair)
    # head
    R(d,11,2,20,13,O); R(d,12,3,19,12,skin); R(d,10,0,20,4,hair); R(d,12,4,13,7,hair)
    R(d,17,7,17,8,O); R(d,19,10,19,10,(228,132,122,255))
    # neck
    R(d,14,13,17,15,O); R(d,15,13,16,15,skin)
    # torso
    R(d,11,15,19,41,O); R(d,12,16,18,40,shirt); R(d,14,16,14,40,hl)
    R(d,8,15,12,36,hair)   # hair falls over the back of the shoulders
    # arm with swing
    sw=[0,1,0,-1][f]
    if arm: R(d,17+sw,17,19+sw,38,O); (R(d,18+sw,18,18+sw,35,shirt), R(d,18+sw,35,18+sw,37,skin)) if arm else None
    # legs
    ls=[(13,17),(14,16),(13,17),(12,18)][f]
    for x in ls:
        R(d,x-1,41,x+1,68,O); R(d,x,42,x,67,pants); R(d,x-1,68,x+2,71,O); R(d,x,69,x+1,70,(210,210,220,255))
    return im
fr=[person(i) for i in range(4)]
s=Image.new('RGBA',(128,72),(0,0,0,0))
for i,f in enumerate(fr): s.paste(f,(i*32,0))
s.save(os.path.join(OUT,'searcher_walk.png'))
pv=Image.new('RGBA',(144,80),(170,196,240,255)); pv.paste(s,(8,4),s)
pv.resize((pv.width*5,pv.height*5),Image.NEAREST).save(os.path.join(OUT,'_preview_human.png'))
# holding Ash: The human (no free arm) + Ash breathing frames + cradling forearm in front
ash=Image.open(os.path.join(OUT,'ash_idle.png'))
hold=Image.new('RGBA',(48*4,72),(0,0,0,0))
for i in range(4):
    fr=Image.new('RGBA',(48,72),(0,0,0,0))
    k=person(0,arm=False); fr.paste(k,(0,0),k)
    a=ash.crop((i*32,0,i*32+32,32)); fr.paste(a,(5,6),a)
    d=ImageDraw.Draw(fr)
    # forearm under Ash, hand at the end
    R(d,11,33,31,37,O); R(d,12,34,28,36,(62,60,72,255)); R(d,28,34,30,36,(198,140,100,255))
    # little heart
    if i in (1,2):
        for (x,y) in [(34,4),(36,4),(33,5),(34,5),(35,5),(36,5),(37,5),(34,6),(35,6),(36,6),(35,7)]: d.point((x,y),fill=(240,90,120,255))
    hold.paste(fr,(i*48,0))
hold.save(os.path.join(OUT,'human_hold.png'))
pv2=Image.new('RGBA',(48*4+16,80),(170,196,240,255)); pv2.paste(hold,(8,4),hold)
pv2.resize((pv2.width*5,pv2.height*5),Image.NEAREST).save(os.path.join(OUT,'_preview_human_hold.png'))
print('ok')
