import sys, os
from PIL import Image, ImageDraw
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
OUTLINE=(34,28,40,255)
CATS = {
 "ash":     dict(base=(132,136,146,255), shade=(96,100,112,255), stripe=None, eye=(255,214,40,255), pupil=(20,20,20,255), nose=(214,140,150,255), points=None),
 "gordita": dict(base=(201,150,78,255), shade=(160,110,52,255), stripe=(52,38,26,255), eye=(130,80,34,255), pupil=(20,20,20,255), nose=(196,110,100,255), points=None),
 "coco":    dict(base=(236,222,196,255), shade=(206,188,160,255), stripe=None, eye=(80,150,230,255), pupil=(20,20,20,255), nose=(150,100,90,255), points=(96,70,58,255)),
}
def rect(d,x0,y0,x1,y1,c): d.rectangle([x0,y0,x1,y1],fill=c)
def cat(p, pose="idle", f=0, eye_override=None):
    im=Image.new("RGBA",(32,32),(0,0,0,0)); d=ImageDraw.Draw(im)
    b,s=p["base"],p["shade"]; pts=p["points"] or b
    oy = 0
    if pose=="idle" and f==1: oy=1
    if pose=="jump": oy = -4 if f==0 else -1
    if pose=="nap": oy=4
    # tail
    if pose!="nap":
        rect(d,3,12+oy,5,21+oy,OUTLINE); rect(d,4,13+oy,4,20+oy,pts); rect(d,5,20+oy,8,22+oy,OUTLINE); rect(d,5,21+oy,8,21+oy,pts)
    else:
        rect(d,4,24,22,26,OUTLINE); rect(d,5,25,21,25,pts)
    # body
    rect(d,7,15+oy,22,24+oy,OUTLINE); rect(d,8,16+oy,21,23+oy,b); rect(d,8,21+oy,21,23+oy,s)
    if p["stripe"]:
        for x in (10,13,16,19): rect(d,x,16+oy,x,19+oy,p["stripe"])
    # legs
    if pose not in ("nap",):
        if pose=="walk":
            offs=[(0,2),(1,1),(2,0),(1,1)][f]
            legs=[(8,offs[0]),(11,offs[1]),(17,offs[1]),(20,offs[0])]
        elif pose=="jump" and f==0:
            legs=[(8,-1),(11,-1),(17,-1),(20,-1)]
        else:
            legs=[(8,0),(11,0),(17,0),(20,0)]
        for x,dx in legs:
            xx=x+(dx-1 if pose=="walk" else 0)
            rect(d,xx,24+oy,xx+2,29+oy,OUTLINE); rect(d,xx+1,24+oy,xx+1,28+oy,pts)
    # head
    hx=20; hy=8+oy
    if pose=="eat": hy+=6; hx+=2
    if pose=="nap": hy=14+oy-4; hx=19
    if pose=="sneeze" and f==1: hy+=2; hx+=1
    if pose=="sneeze" and f==0: hy-=1
    rect(d,hx,hy+2,hx+10,hy+10,OUTLINE); rect(d,hx+1,hy+3,hx+9,hy+9,b)
    if p["points"]: rect(d,hx+5,hy+5,hx+9,hy+9,p["points"])
    # ears
    for ex in (hx+1,hx+7):
        rect(d,ex,hy,ex+2,hy+2,OUTLINE); rect(d,ex+1,hy+1,ex+1,hy+2,pts)
    if p["stripe"]: rect(d,hx+4,hy+3,hx+4,hy+4,p["stripe"]); rect(d,hx+6,hy+3,hx+6,hy+4,p["stripe"])
    # eyes
    ec = eye_override or p["eye"]
    closed = pose=="nap" or (pose=="sneeze" and f==1) or (pose=="idle" and f==1 and False)
    for ex in (hx+3,hx+7):
        if closed: rect(d,ex,hy+6,ex+1,hy+6,OUTLINE)
        else: rect(d,ex,hy+5,ex+1,hy+6,ec); rect(d,ex+1,hy+5,ex+1,hy+6,p["pupil"] if not eye_override else ec)
    rect(d,hx+9,hy+7,hx+9,hy+7,p["nose"])
    if pose=="smack" :
        # raised paw
        px=hx+ (9 if f==1 else 4); py=hy+(6 if f==1 else 1)
        rect(d,px,py,px+3,py+3,OUTLINE); rect(d,px+1,py+1,px+2,py+2,pts)
        if f==1:
            for (x,y) in ((px+5,py-1),(px+6,py+2),(px+5,py+5)): rect(d,min(x,31),y,min(x,31),y,(255,240,120,255))
    if pose=="sneeze" and f==1:
        for (x,y) in ((30,hy+6),(31,hy+8),(29,hy+10),(31,hy+4)): rect(d,x,y,x,y,(200,230,255,255))
    if pose=="nap":
        rect(d,26,4,28,4,OUTLINE); rect(d,28,5,28,5,OUTLINE); rect(d,26,6,28,6,OUTLINE)
        if f==1: rect(d,29,1,30,1,OUTLINE); rect(d,29,2,30,2,OUTLINE)
    return im
def strip(frames, name):
    w,h=frames[0].size; s=Image.new("RGBA",(w*len(frames),h),(0,0,0,0))
    for i,fr in enumerate(frames): s.paste(fr,(i*w,0))
    s.save(os.path.join(OUT,name+".png")); return s
A=CATS["ash"]; G=CATS["gordita"]; C=CATS["coco"]
sheets={}
sheets["ash_idle"]=strip([cat(A,"idle",i) for i in range(2)],"ash_idle")
sheets["ash_walk"]=strip([cat(A,"walk",i) for i in range(4)],"ash_walk")
sheets["ash_jump"]=strip([cat(A,"jump",i) for i in range(2)],"ash_jump")
sheets["ash_sneeze"]=strip([cat(A,"sneeze",i) for i in range(3)],"ash_sneeze")
sheets["ash_eat"]=strip([cat(A,"eat",i%2) for i in range(2)],"ash_eat")
sheets["gordita_nap"]=strip([cat(G,"nap",i) for i in range(2)],"gordita_nap")
sheets["gordita_smack"]=strip([cat(G,"smack",i) for i in range(2)],"gordita_smack")
sheets["gordita_idle"]=strip([cat(G,"idle",i) for i in range(2)],"gordita_idle")
sheets["coco_idle"]=strip([cat(C,"idle",i) for i in range(2)],"coco_idle")
sheets["coco_night"]=strip([cat(C,"idle",i,eye_override=(240,30,30,255)) for i in range(2)],"coco_night")
# searcher 32x48
def person(f):
    im=Image.new("RGBA",(32,48),(0,0,0,0)); d=ImageDraw.Draw(im)
    skin=(198,140,100,255); hair=(16,14,18,255); shirt=(62,60,72,255); pants=(44,42,52,255); hl=(84,82,96,255)
    rect(d,10,2,21,13,OUTLINE); rect(d,11,3,20,12,skin); rect(d,9,0,21,4,hair); rect(d,7,2,12,27,hair); rect(d,12,4,13,6,hair)
    rect(d,17,7,18,8,OUTLINE)
    rect(d,9,14,22,30,OUTLINE); rect(d,10,15,21,29,shirt); rect(d,13,15,13,29,hl); rect(d,7,2,12,27,hair)
    sw=[0,2,0,-2][f]
    rect(d,19+sw,16,22+sw,27,OUTLINE); rect(d,20+sw,17,21+sw,26,skin)
    ls=[(11,19),(12,18),(11,19),(10,20)][f]
    for i,x in enumerate(ls):
        rect(d,x-1,30,x+2,45,OUTLINE); rect(d,x,31,x+1,44,pants); rect(d,x-1,45,x+3,47,OUTLINE)
    return im
strip([person(i) for i in range(4)],"searcher_walk")
# bowl 16x16
def bowl(full):
    im=Image.new("RGBA",(16,16),(0,0,0,0)); d=ImageDraw.Draw(im)
    if full: rect(d,3,8,12,10,(170,100,60,255)); rect(d,5,7,10,7,(190,120,70,255))
    rect(d,1,10,14,14,OUTLINE); rect(d,2,11,13,13,(220,70,90,255)); rect(d,4,11,11,11,(250,130,150,255))
    return im
strip([bowl(True),bowl(False)],"bowl")
# background 320x180
bg=Image.new("RGBA",(480,180),(250,226,190,255)); d=ImageDraw.Draw(bg)
rect(d,0,150,479,179,(150,100,70,255)); rect(d,0,150,479,151,(110,70,50,255))
rect(d,180,0,183,150,(200,170,140,255))  # wall divide
rect(d,0,0,179,10,(235,205,165,255))
# kitchen: counter (2 cabinets + 5 drawers) left, fridge, front door right
WOOD=(180,120,80,255); WOOD2=(200,140,95,255); UP=(190,130,90,255)
rect(d,4,112,98,150,OUTLINE); rect(d,5,113,97,149,WOOD); rect(d,2,107,100,112,(120,120,130,255))
for x0 in (6,31):
    rect(d,x0,115,x0+23,147,OUTLINE); rect(d,x0+1,116,x0+22,146,WOOD2)
rect(d,27,126,28,134,OUTLINE); rect(d,33,126,34,134,OUTLINE)
for k in range(5):
    y=114+k*7; rect(d,57,y,96,y+6,OUTLINE); rect(d,58,y+1,95,y+5,WOOD2); rect(d,74,y+3,79,y+3,OUTLINE)
rect(d,4,28,98,62,OUTLINE); rect(d,5,29,97,61,UP); rect(d,51,29,51,61,OUTLINE); rect(d,47,50,48,56,OUTLINE); rect(d,54,50,55,56,OUTLINE)
rect(d,102,28,148,52,OUTLINE); rect(d,103,29,147,51,UP); rect(d,125,29,125,51,OUTLINE); rect(d,121,42,122,47,OUTLINE); rect(d,128,42,129,47,OUTLINE)
rect(d,104,72,146,150,OUTLINE); rect(d,105,73,145,149,(225,235,240,255)); rect(d,105,100,145,101,OUTLINE); rect(d,109,80,111,94,OUTLINE); rect(d,109,106,111,124,OUTLINE)
# front door
rect(d,150,70,177,150,OUTLINE); rect(d,151,71,176,149,(120,70,60,255)); rect(d,155,76,172,96,(150,95,80,255)); rect(d,155,102,172,140,(150,95,80,255)); rect(d,171,112,173,114,(240,200,90,255))
# bathroom: tub
rect(d,184,0,319,149,(205,230,235,255))
bd=ImageDraw.Draw(bg)
for y in range(0,150,12): bd.line([(184,y),(319,y)],fill=(170,200,210,255))
for x in range(188,320,12): bd.line([(x,0),(x,149)],fill=(170,200,210,255))
rect(d,212,20,306,22,(150,150,160,255))
for x in range(214,250,6): rect(d,x,23,x+5,112,(120,190,200,255)); rect(d,x,23,x,112,(95,160,172,255))
rect(d,215,115,305,150,OUTLINE); rect(d,216,116,304,149,(250,250,252,255)); rect(d,216,116,304,119,(220,225,235,255))
rect(d,290,95,294,115,OUTLINE)
# laundry room 324-479
rect(d,320,0,323,150,(200,170,140,255))
rect(d,324,0,479,149,(232,222,240,255))
# stacked washer + dryer
for (y0,y1) in ((60,104),(105,149)):
    rect(d,340,y0,384,y1,OUTLINE); rect(d,341,y0+1,383,y1-1,(245,245,248,255))
    rect(d,341,y0+1,383,y0+7,(210,212,220,255))
    cx,cy=362,(y0+y1)//2+3
    d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=OUTLINE); d.ellipse([cx-10,cy-10,cx+10,cy+10],fill=(170,200,225,255))
# cabinet with doors (Ash hides inside)
rect(d,400,100,465,149,OUTLINE); rect(d,401,101,464,148,(170,140,190,255)); rect(d,432,101,433,148,OUTLINE)
rect(d,427,120,429,128,OUTLINE); rect(d,436,120,438,128,OUTLINE)
# shelf above
rect(d,398,55,468,58,(150,120,90,255)); rect(d,405,45,418,55,(240,200,90,255)); rect(d,422,47,434,55,(120,180,230,255))
# reorder rooms: kitchen | laundry | bathroom
nb=Image.new("RGBA",(480,180)); nb.paste(bg.crop((0,0,184,180)),(0,0)); nb.paste(bg.crop((324,0,480,180)),(184,0))
nb.paste(bg.crop((320,0,324,180)),(340,0)); nb.paste(bg.crop((184,0,320,180)),(344,0))
fl=ImageDraw.Draw(nb); fl.rectangle([0,150,479,179],fill=(150,100,70,255)); fl.rectangle([0,150,479,151],fill=(110,70,50,255))
bg=nb
bg.save(os.path.join(OUT,"house_bg.png"))
# preview sheet scaled
names=["ash_idle","ash_walk","ash_jump","ash_sneeze","ash_eat","gordita_idle","gordita_nap","gordita_smack","coco_idle","coco_night","searcher_walk","bowl"]
imgs=[Image.open(os.path.join(OUT,n+".png")) for n in names]
S=6; W=max(i.width for i in imgs)*S+20; H=sum(i.height*S+10 for i in imgs)+10
pv=Image.new("RGBA",(W,H),(245,240,230,255)); y=10
for im in imgs:
    pv.paste(im.resize((im.width*S,im.height*S),Image.NEAREST),(10,y),im.resize((im.width*S,im.height*S),Image.NEAREST)); y+=im.height*S+10
pv.save(os.path.join(OUT,"_preview_sprites.png"))
bg.resize((1440,540),Image.NEAREST).save(os.path.join(OUT,"_preview_house.png"))
print("ok")
