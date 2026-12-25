# Proper walk cycle for the human: frame 0 = standing, frames 1-6 = walk (stride legs, knee bend, arm swing, bob, hair sway).
import sys, os, math
from PIL import Image, ImageDraw
OUT=sys.argv[1]
O=(34,28,40,255); skin=(198,140,100,255); hair=(16,14,18,255); shirt=(62,60,72,255); pants=(44,42,52,255); pantsF=(32,30,40,255); hl=(84,82,96,255); sole=(210,210,220,255)
def R(d,x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def seg(d,p,a,length):
    r=math.radians(a); return (p[0]+length*math.sin(r), p[1]+length*math.cos(r))
def thick(d,p,q,col,w):
    d.line([p,q],fill=O,width=w+2); 
def leg(d,hip,th,sh,col):
    k=seg(d,hip,th,13); f=seg(d,k,sh,14)
    d.line([hip,k],fill=O,width=4); d.line([k,f],fill=O,width=4)
    d.line([hip,k],fill=col,width=2); d.line([k,f],fill=col,width=2)
    fx,fy=round(f[0]),round(f[1])
    R(d,fx-2,fy-1,fx+3,fy+2,O); R(d,fx-1,fy,fx+2,fy+1,sole)
    return fy+2
def body(d,bob,armA,hairdx):
    # hair behind
    R(d,8+hairdx,2+bob,13,38+bob,hair); R(d,9+hairdx,38+bob,12,40+bob,hair)
    R(d,11,2+bob,20,13+bob,O); R(d,12,3+bob,19,12+bob,skin); R(d,10,0+bob,20,4+bob,hair); R(d,12,4+bob,13,7+bob,hair)
    R(d,17,7+bob,17,8+bob,O); R(d,19,10+bob,19,10+bob,(228,132,122,255))
    R(d,14,13+bob,17,15+bob,O); R(d,15,13+bob,16,15+bob,skin)
    R(d,11,15+bob,19,41+bob,O); R(d,12,16+bob,18,40+bob,shirt); R(d,14,16+bob,14,40+bob,hl)
    R(d,8+hairdx,15+bob,12,36+bob,hair)
def arm(d,bob,a):
    sh=(17.5,18+bob); e=seg(d,sh,a,10); h=seg(d,e,a*0.6+ (8 if a>0 else 0),9)
    d.line([sh,e],fill=O,width=4); d.line([e,h],fill=O,width=4)
    d.line([sh,e],fill=shirt,width=2); d.line([e,h],fill=shirt,width=2)
    hx,hy=round(h[0]),round(h[1]); R(d,hx-1,hy-1,hx+1,hy+1,O); R(d,hx,hy,hx,hy,skin)
FR=[ # (thighN, shinN, thighF, shinF, bob, hairdx)
 (0,0,0,0,0,0),            # standing
 (22,10,-20,-28,1,0),
 (12,4,-10,-34,0,-1),
 (0,0,6,-24,-1,-1),
 (-20,-28,22,10,1,0),
 (-10,-34,12,4,0,-1),
 (6,-24,0,0,-1,-1),
]
frames=[]
for i,(tn,sn,tf,sf,bob,hd) in enumerate(FR):
    im=Image.new('RGBA',(32,80),(0,0,0,0)); d=ImageDraw.Draw(im)
    hip=(15,41+bob)
    if i==0:
        for x in (13,17):
            R(d,x-1,41,x+1,68,O); R(d,x,42,x,67,pants); R(d,x-1,68,x+2,71,O); R(d,x,69,x+1,70,sole)
        body(d,0,0,0); R(d,17,17,19,38,O); R(d,18,18,18,35,shirt); R(d,18,35,18,37,skin)
    else:
        leg(d,(14,41+bob),tf,sf,pantsF)
        body(d,bob,0,hd)
        arm(d,bob,-tn*0.9)
        leg(d,(16,41+bob),tn,sn,pants)
    # crop so the lowest pixel sits on row 71 (feet on the floor)
    bb=im.getbbox(); low=bb[3]-1
    out=Image.new('RGBA',(32,72),(0,0,0,0)); out.paste(im,(0,71-low),im)
    frames.append(out)
s=Image.new('RGBA',(32*len(frames),72),(0,0,0,0))
for i,f in enumerate(frames): s.paste(f,(i*32,0))
s.save(os.path.join(OUT,'searcher_walk.png'))
pv=Image.new('RGBA',(32*len(frames)+16,80),(170,196,240,255)); pv.paste(s,(8,4),s)
pv.resize((pv.width*5,pv.height*5),Image.NEAREST).save(os.path.join(OUT,'_preview_human_walk.png'))
gif=[]
for f in frames[1:]:
    g=Image.new('RGBA',(48,80),(170,196,240,255)); g.paste(f,(8,4),f); gif.append(g.resize((240,400),Image.NEAREST).convert('RGB'))
gif[0].save(os.path.join(OUT,'_human_walk.gif'),save_all=True,append_images=gif[1:],duration=110,loop=0)
print('ok')
