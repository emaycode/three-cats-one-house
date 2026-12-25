# Cats in the "chunky sitting" pixel style chosen for the game. Overwrites cat sprite strips.
import sys, os
from PIL import Image
OUT=sys.argv[1]
SIT = """
..O.........O..............
.OAO.......OAO.............
.OIAO.....OAIO.............
.OIAHOOOOOHAIO.............
.OHHHHHHHHHHHO.............
OHHHHHHHHHHHHHO............
OHHEEHHHHHEEHHO............
OHHEKHHHHHEKHHO......OOO...
OHHHHHMNMHHHHHO.....OTTTO..
.OHHHMMMMMHHHO......OTOOTO.
..OOBBMMMBBOO.......OTO.OO.
...OBBMMMBBBO.......OTO....
..OBBBMMMBBBBO.....OTTO....
..OBBBMMMBBBBBO...OTTO.....
..OBBBMMMBBBBBBO.OTTO......
..OBBBBMBBBBBBDBOTTO.......
..OBBBBBBBBBBDBDTTO........
..OBBBBBBBBBBBDBDBO........
..OBBOBBOBBBBDBDBBO........
..OWWOWWOBBBDBDBBO.........
..OOOOOOOOOOOOOOO..........
""".strip('\n').split('\n')
G=[list(r.ljust(27,'.')) for r in SIT]
for r in range(10,len(G)):
    G[r]=['C' if ch=='M' else ch for ch in G[r]]
# Siamese-style mask: widen muzzle area on rows 7-9 (only matters for cats whose M is dark)

COCO_SIT = """
..O.........O..............
.OAO.......OAO.............
.OIAO.....OAIO.............
.OIAHOOOOOHAIO.............
.OHHHHHHHHHHHO.......OO....
OHHHHHHHHHHHHHO....OOTTOO..
OHHEEHHHHHEEHHO...OTTTTTTO.
OHHEKHHHHHEKHHO..OTTTTOTTTO
OHHHHHMNMHHHHHO..OTTTTO.OTO
.OHHHMMMMMHHHO..OTTTTO...O.
..OOBBMMMBBOO...OTTTTO.....
...OBBMMMBBBO..OTTTTO......
..OBBBMMMBBBBO.OTTTTO......
..OBBBMMMBBBBBOTTTTO.......
..OBBBMMMBBBBBBTTTTO.......
..OBBBBMBBBBBBDTTTO........
..OBBBBBBBBBBDBDTTO........
..OBBBBBBBBBBBDBDBO........
..OBBOBBOBBBBDBDBBO........
..OWWOWWOBBBDBDBBO.........
..OOOOOOOOOOOOOOO..........
""".strip('\n').split('\n')
GC=[list(r.ljust(27,'.')) for r in COCO_SIT]
for r in range(10,len(GC)):
    GC[r]=['C' if ch=='M' else ch for ch in GC[r]]
HEAD_ROWS=10
OUTL=(34,28,40,255)
PAL={
 'ash':     dict(H=(136,140,150),B=(136,140,150),D=(104,108,120),M=(196,200,206),C=(196,200,206),W=(196,200,206),A=(136,140,150),I=(214,150,160),E=(255,214,40),K=(25,22,30),N=(214,140,150),T=(136,140,150)),
 'gordita': dict(H=(146,108,72),B=(146,108,72),D=(110,80,52),M=(206,182,146),W=(206,182,146),A=(146,108,72),I=(200,140,130),E=(172,112,48),K=(25,22,30),N=(176,104,96),T=(146,108,72),S=(62,44,30),C=(206,182,146)),
 'coco':    dict(H=(240,228,206),B=(240,228,206),D=(214,198,170),C=(240,228,206),M=(110,80,64),W=(110,80,64),A=(110,80,64),I=(150,105,95),E=(80,160,235),K=(25,22,30),N=(60,40,36),T=(110,80,64)),
}
def stripes(g):
    for (r,c) in [(4,6),(4,8),(5,7),(4,10),(4,4),(12,9),(12,10),(14,10),(14,11),(16,9),(16,10),(13,4),(15,4),(17,4),(11,15) ]:
        if g[r][c] in 'HB': g[r][c]='S'
    for r in (12,14,16):
        for c in (18,19):
            if g[r][c]=='T': g[r][c]='S'
def render(g, pal, dx=0, dy=0, extra=None):
    im=Image.new('RGBA',(32,32),(0,0,0,0)); px=im.load()
    H=len(g); W=len(g[0])
    for r in range(H):
        for c in range(W):
            ch=g[r][c]
            if ch=='.': continue
            col = OUTL if ch=='O' else pal.get(ch, pal['B'])+(255,) if len(pal.get(ch,pal['B']))==3 else pal[ch]
            x=2+(W-1-c)+dx; y=29-(H-1)+r+dy   # mirrored so the cat faces right
            if 0<=x<32 and 0<=y<32: px[x,y]=col
    if extra:
        for (x,y,col) in extra:
            if 0<=x<32 and 0<=y<32: px[x,y]=col
    return im
def copyg(g): return [r[:] for r in g]
def eyes_closed(g):
    g=copyg(g)
    for r in (6,7):
        for c in range(len(g[r])):
            if g[r][c] in 'EK': g[r][c]='H'
    for c in (3,4,10,11): g[7][c]='O'
    return g
def red_eyes(g):
    g=copyg(g)
    for r in (6,7):
        for c in range(len(g[r])):
            if g[r][c] in 'EK': g[r][c]='R'
    return g
def head_down(g,n):
    body=copyg(g)
    for r in range(HEAD_ROWS):
        for c in range(15): body[r][c]='.'
    out=copyg(body)
    for r in range(HEAD_ROWS):
        for c in range(15):
            if g[r][c]!='.' and r+n<len(g): out[r+n][c]=g[r][c]
    return out
def tail_flick(g):
    g=copyg(g)
    for r in range(7,11):
        row=g[r]; seg=row[19:27]; g[r]=row[:19]+(['.']+seg[:-1])
    return g
def paw_up(g, out=False):
    g=copyg(g)
    # replace front-left paw with body, draw raised paw near head (grid coords, mirrored on render)
    g[19][3]='B'; g[19][4]='B'
    extra=[]
    return g
def build(name, pal, striped=False):
    g=copyg(GC if name=='coco' else G)
    if striped: stripes(g)
    if name=='coco':
        for r in range(6,10):
            for c in range(2,13):
                if g[r][c]=='H' and not (r==6 and c in (2,12)): g[r][c]='M'
    pal=dict(pal); pal['R']=(240,30,30)
    def R(gg,**k): return render(gg,pal,**k)
    frames={}
    frames['idle']=[R(g),R(tail_flick(g))]
    frames['walk']=[R(g,dy=0),R(g,dy=-2),R(tail_flick(g),dy=-3),R(g,dy=-1)]
    frames['jump']=[R(g,dy=-1),R(g)]
    spray=[(x,y,(190,230,255,255)) for (x,y) in [(29,15),(30,13),(31,17),(29,18),(30,11)]]
    frames['sneeze']=[R(eyes_closed(g)),R(eyes_closed(head_down(g,1)),extra=spray),R(g)]
    frames['eat']=[R(head_down(g,3)),R(head_down(g,4))]
    frames['nap']=[R(eyes_closed(g)),R(eyes_closed(tail_flick(g)))]
    # smack: paw swipe pixels in front of face
    pawc=pal['W']+(255,)
    def pawbox(x0,y0):
        e=[]
        for x in range(x0-1,x0+4):
            for y in range(y0-1,y0+4): e.append((x,y,OUTL))
        for x in range(x0,x0+3):
            for y in range(y0,y0+3): e.append((x,y,pawc))
        return e
    swoosh=[(31,y,(255,240,120,255)) for y in (14,16,18)]
    frames['smack']=[R(g,extra=pawbox(26,12)),R(g,extra=pawbox(28,16)+swoosh)]
    frames['night']=[R(red_eyes(g)),R(red_eyes(tail_flick(g)))]
    return frames
def strip(frames,fn):
    s=Image.new('RGBA',(32*len(frames),32),(0,0,0,0))
    for i,f in enumerate(frames): s.paste(f,(i*32,0))
    s.save(os.path.join(OUT,fn+'.png'))
A=build('ash',PAL['ash']); Gd=build('gordita',PAL['gordita'],striped=True); C=build('coco',PAL['coco'])
for k in ('idle','walk','jump','sneeze','eat'): strip(A[k],'ash_'+k)
strip(Gd['idle'],'gordita_idle'); strip(Gd['nap'],'gordita_nap'); strip(Gd['smack'],'gordita_smack')
strip(C['idle'],'coco_idle'); strip(C['night'],'coco_night')
# big preview of the three on blue like the reference
pv=Image.new('RGBA',(32*3+40,52),(170,196,240,255))
for i,(fr) in enumerate([Gd['idle'][0],A['idle'][0],C['idle'][0]]): pv.paste(fr,(8+i*40,10),fr)
pv.resize((pv.width*8,pv.height*8),Image.NEAREST).save(os.path.join(OUT,'_preview_cats_new_style.png'))
print('ok')
names=["ash_idle","ash_walk","ash_jump","ash_sneeze","ash_eat","gordita_idle","gordita_nap","gordita_smack","coco_idle","coco_night","searcher_walk","bowl"]
imgs=[Image.open(os.path.join(OUT,n+".png")) for n in names if os.path.exists(os.path.join(OUT,n+".png"))]
S=6; W=max(i.width for i in imgs)*S+20; H=sum(i.height*S+10 for i in imgs)+10
pv=Image.new("RGBA",(W,H),(245,240,230,255)); y=10
for im in imgs:
    b=im.resize((im.width*S,im.height*S),Image.NEAREST); pv.paste(b,(10,y),b); y+=im.height*S+10
pv.save(os.path.join(OUT,"_preview_sprites.png"))
