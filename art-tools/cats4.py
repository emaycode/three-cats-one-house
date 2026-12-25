# Ash: standing, walking, jumping, sneezing, eating. Gordita: napping, smacking. Run after cats3.py (it re-runs it).
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE,'cats3.py')).read())
LEG_SHORT=["OBBO","OWWO","OOOO"]
def side_custom(name, legs, body_dy=0, head_dy=0, short=False):
    g=side(name, [], 0, 0)  # body only
    H=len(g)+4; W=len(g[0]); out=[['.']*W for _ in range(H)]
    L=LEG_SHORT if short else LEG
    def put_leg(x,kind):
        rows = L if kind=='near' else [r.replace('B','F').replace('W','F') for r in L]
        for i,row in enumerate(rows):
            for j,ch in enumerate(row):
                y=15+body_dy+i
                if 0<=x+j<W and 0<=y<H: out[y][x+j]=ch
    for x,k in legs:
        if k=='far': put_leg(x,k)
    for phase in (0,1):
        for r in range(16):
            for c in range(W):
                ch=g[r][c]
                if ch=='.': continue
                ishead=(r<10 and c<15)
                if (phase==1)!=ishead: continue
                rr=r+body_dy+(head_dy if ishead else 0)
                if 0<=rr<H: out[rr][c]=ch
    for x,k in legs:
        if k=='near': put_leg(x,k)
    while out and all(ch=='.' for ch in out[-1]): out.pop()
    return out
pal=dict(PAL['ash']); pal['R']=(240,30,30)
# --- Ash jump: crouch, leap, land
crouch=side_custom('ash',[(7,'far'),(19,'far'),(4,'near'),(16,'near')],short=True)
leap=side_custom('ash',[(2,'far'),(21,'far'),(1,'near'),(20,'near')])
land=side_custom('ash',[(5,'far'),(18,'far'),(3,'near'),(17,'near')],short=True,head_dy=1)
jump=[render2(crouch,pal),render2(leap,pal,dy=-2),render2(land,pal)]
# --- Ash eat: head down to the bowl, chewing
eat=[render2(side_custom('ash',[(7,'far'),(19,'far'),(4,'near'),(16,'near')],head_dy=h),pal) for h in (4,5,4,5)]
# --- Ash sneeze (sitting): wind-up (head back, eyes squeezed), ACHOO (head forward + spray), recover (blink)
gA=copyg(G)
def head_up(g,n):
    out=copyg(g)
    for r in range(HEAD_ROWS):
        for c in range(15): out[r][c]='.'
    for r in range(HEAD_ROWS):
        for c in range(15):
            if g[r][c]!='.' and 0<=r-n: out[r-n][c]=g[r][c]
    return out
spray=[(x,y,(190,230,255,255)) for (x,y) in [(22,19),(24,18),(26,20),(23,21),(25,22),(27,18),(21,22),(28,21)]]
sneeze=[render(head_up(eyes_closed(gA),1),pal), render(head_down(eyes_closed(gA),2),pal,extra=spray), render(eyes_closed(gA),pal), render(gA,pal)]
# --- Gordita smack: glare + paw wind-up, swipe, follow-through
gp=dict(PAL['gordita']); gp['R']=(240,30,30)
gG=copyg(G); stripes(gG)
def glare(g):
    g=copyg(g)
    for c in (3,4,10,11): g[6][c]='O'   # heavy brows / narrowed eyes
    for r in (0,1):                      # flatten ear tips
        for c in range(15):
            if g[r][c] in 'OA': g[r][c]='.'
    g[2]=[('O' if ch in 'AI' and False else ch) for ch in g[2]]
    return g
def paw(x0,y0,col):
    e=[]
    for x in range(x0-1,x0+4):
        for y in range(y0-1,y0+4): e.append((x,y,OUTL))
    for x in range(x0,x0+3):
        for y in range(y0,y0+3): e.append((x,y,col))
    return e
pc=gp['W']+(255,)
sw=(255,240,120,255)
def limb(rects,col):
    e=[]
    for (x0,y0,x1,y1) in rects:
        for x in range(x0-1,x1+2):
            for y in range(y0-1,y1+2): e.append((x,y,OUTL))
    for (x0,y0,x1,y1) in rects:
        for x in range(x0,x1+1):
            for y in range(y0,y1+1): e.append((x,y,col))
    return e
bc=gp['B']+(255,)
def arm(rects,pawr):
    return limb(rects,bc)+limb([pawr],pc)
smack=[render(glare(gG),gp,extra=arm([(24,13,25,21),(25,10,26,13)],(25,7,27,9))),
       render(glare(gG),gp,extra=arm([(23,19,26,20),(26,18,28,19)],(28,17,30,19))+[(31,y,sw) for y in (13,16,22)]+[(30,y,sw) for y in (14,21)]),
       render(glare(gG),gp,extra=arm([(23,20,25,22),(25,22,26,24)],(25,25,27,27)))]
nap=out['gordita']['sleep']
standing=out['ash']['breathe']; walking=out['ash']['walk']
def strip(frames,fn):
    st=Image.new('RGBA',(32*len(frames),32),(0,0,0,0))
    for i,f in enumerate(frames): st.paste(f,(i*32,0))
    st.save(os.path.join(OUT,fn+'.png'))
strip(jump,'ash_jump'); strip(eat,'ash_eat'); strip(sneeze,'ash_sneeze'); strip(smack,'gordita_smack'); strip(nap,'gordita_nap')
def sheet(rows,fn,labels):
    from PIL import ImageDraw
    n=max(len(r) for r in rows)
    st=Image.new('RGBA',(32*n,32*len(rows)),(0,0,0,0))
    for ri,r in enumerate(rows):
        for i,f in enumerate(r): st.paste(f,(i*32,ri*32))
    st.save(os.path.join(OUT,fn+'.png'))
    # labeled, enlarged guide
    S=6; lab=150
    big=Image.new('RGBA',(lab+32*n*S,32*len(rows)*S),(170,196,240,255)); d=ImageDraw.Draw(big)
    from PIL import ImageFont
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
    for ri,r in enumerate(rows):
        d.text((12,ri*32*S+80),labels[ri],font=F,fill=(34,28,40))
        for i,f in enumerate(r):
            b=f.resize((32*S,32*S),Image.NEAREST); big.paste(b,(lab+i*32*S,ri*32*S),b)
        d.line([(0,ri*32*S),(big.width,ri*32*S)],fill=(140,160,210),width=2)
    big.save(os.path.join(OUT,'_'+fn+'_guide.png'))
sheet([standing,walking,jump,sneeze,eat],'ash_frames',['Standing','Walking','Jumping','Sneezing','Eating'])
sheet([nap,smack],'gordita_frames',['Napping','Smacking'])
# animated gif of all 7 animations
frames=[]
anims=[('Ash standing',standing),('Ash walking',walking),('Ash jumping',jump),('Ash sneezing',sneeze),('Ash eating',eat),('Gordita napping',nap),('Gordita smacking',smack)]
from PIL import ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',16)
for i in range(12):
    fr=Image.new('RGB',(4*200,2*230),(170,196,240)); d=ImageDraw.Draw(fr)
    for k,(lbl,seq) in enumerate(anims):
        x=(k%4)*200; y=(k//4)*230
        f=seq[(i//(2 if 'standing' in lbl or 'napping' in lbl else 1))%len(seq)].resize((192,192),Image.NEAREST)
        fr.paste(f,(x+4,y+4),f); d.text((x+100,y+205),lbl,font=F,fill=(34,28,40),anchor='mm')
    frames.append(fr)
frames[0].save(os.path.join(OUT,'_ash_gordita_frames.gif'),save_all=True,append_images=frames[1:],duration=180,loop=0)
print('cats4 ok')
