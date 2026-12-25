# Animation frames (breathe, walk, sleep) in the chunky style. Run after cats2.py.
import sys, os
from PIL import Image
sys.argv_out=sys.argv[1]
OUT=sys.argv[1]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"cats2_lib.py")).read())
def grid(txt):
    rows=txt.strip('\n').split('\n'); w=max(len(r) for r in rows)
    return [list(r.ljust(w,'.')) for r in rows]
SIDE_TOP = """
..O.........O...............
.OAO.......OAO..............
.OIAO.....OAIO..............
.OIAHOOOOOHAIO..............
.OHHHHHHHHHHHO..............
OHHHHHHHHHHHHHO.........OO..
OHHEEHHHHHEEHHO........OTTO.
OHHEKHHHHHEKHHO........OTO..
OHHHHHMNMHHHHHO.......OTO...
.OHHHMMMMMHHHOOOOOOOOOTTO...
..OOCCCCCBBBBBBBBBBBBBBO....
...OCCCCBBBBBBBBBBBBBBBO....
...OCCCBBBBBBBBBBBBBBDBO....
...OBBBBBBBBBBBBBBBDBDBO....
...OBBCCCCCCCCCCBBBDBDO.....
...OOOOOOOOOOOOOOOOOOO......
"""
SIDE_TOP_COCO = """
..O.........O...............
.OAO.......OAO..............
.OIAO.....OAIO..............
.OIAHOOOOOHAIO.........OO...
.OHHHHHHHHHHHO........OTTO..
OHHHHHHHHHHHHHO......OTTTTO.
OHHEEHHHHHEEHHO.....OTTTTTO.
OHHEKHHHHHEKHHO.....OTTTTO..
OHHHHHMNMHHHHHO....OTTTTO...
.OHHHMMMMMHHHOOOOOOTTTTO....
..OOCCCCCBBBBBBBBBBBBBBO....
...OCCCCBBBBBBBBBBBBBBBO....
...OCCCBBBBBBBBBBBBBBDBO....
...OBBBBBBBBBBBBBBBDBDBO....
...OBBCCCCCCCCCCBBBDBDO.....
...OOOOOOOOOOOOOOOOOOO......
"""
LEG=["OBBO","OBBO","OWWO","OOOO"]
LEGF=["OFFO","OFFO","OFFO","OOOO"]   # far legs (shade)
def side(name, legs, dy=0, headdy=0):
    top=grid(SIDE_TOP_COCO if name=='coco' else SIDE_TOP)
    H=len(top)+3; W=len(top[0])
    g=[['.']*W for _ in range(H)]
    # far legs first
    for (x,kind) in legs:
        L=LEGF if kind=='far' else None
        if L:
            for i,row in enumerate(L):
                for j,ch in enumerate(row):
                    if 0<=x+j<W: g[15+i][x+j]=ch
    for r in range(len(top)):
        for c in range(W):
            if top[r][c]!='.':
                rr=r+(headdy if (r<10 and c<15) else 0)
                if 0<=rr<H: g[rr][c]=top[r][c]
    for (x,kind) in legs:
        if kind=='near':
            for i,row in enumerate(LEG):
                for j,ch in enumerate(row):
                    if 0<=x+j<W: g[15+i][x+j]=ch
    if name=='gordita':
        for (r,c) in [(4,6),(4,8),(5,7),(4,4),(4,10),(10,12),(11,12),(10,15),(11,15),(12,15),(10,18),(11,18),(12,18)]:
            if g[r][c] in 'HB': g[r][c]='S'
    if name=='coco':
        for r in range(6,10):
            for c in range(2,13):
                if g[r][c]=='H' and not (r==6 and c in (2,12)): g[r][c]='M'
    return g
def walk_frames(name):
    # near front, far front, near back, far back x positions per frame
    seq=[(4,7,16,19),(5,6,17,18),(6,5,18,17),(5,6,17,18)]
    bob=[0,-1,0,-1]
    out=[]
    for (nf,ff,nb,fb),b in zip(seq,bob):
        out.append((side(name,[(ff,'far'),(fb,'far'),(nf,'near'),(nb,'near')]),b))
    return out
SLEEP = """
...O.....O..............
..OAO...OAO..OOOOOO.....
..OIAOOOAIO.OBBBBBBOO...
.OHHHHHHHHHOBBBBBBBBBO..
OHHHHHHHHHHHOBBBBBBBBBO.
OHHOOHHHOOHHOBBBBBBDBBO.
OHHHHHMNHHHHBBBBBBDBDBO.
.OHHMMMMMHHOBBBBBDBDBBBO
..OOWWOWWOOBBBBBDBDBDBBO
.OTTTTTTTTTTTTTTTTOBBBO.
OTTTTTTTTTTTTTTTTTTOOO..
.OOOOOOOOOOOOOOOOOO.....
"""
def sleep_grid(name, inhale):
    g=grid(SLEEP)
    if inhale:  # back rises 1px
        for c in range(11,len(g[0])):
            col=[g[r][c] for r in range(0,9)]
            for r in range(0,9):
                g[r][c]= col[r+1] if r+1<9 else 'B' if col[8] in 'BD' else col[8]
    if name=='gordita':
        for (r,c) in [(3,4),(3,6),(3,8),(4,15),(5,15),(3,18),(4,18),(6,14),(9,4),(9,8),(9,12),(10,6),(10,10),(10,14)]:
            if g[r][c] in 'HBT': g[r][c]='S'
    if name=='coco':
        for r in range(5,8):
            for c in range(1,11):
                if g[r][c]=='H': g[r][c]='M'
    return g
def render2(g,pal,dy=0,extra=None,baseline=29):
    im=Image.new('RGBA',(32,32),(0,0,0,0)); px=im.load(); H=len(g); W=len(g[0])
    x0=(32-W)//2
    for r in range(H):
        for c in range(W):
            ch=g[r][c]
            if ch=='.': continue
            if ch=='O': col=OUTL
            else:
                cc = pal.get(ch) or (pal['D'] if ch=='F' else pal['B'])
                col=cc+(255,) if len(cc)==3 else cc
            x=x0+(W-1-c); y=baseline-(H-1)+r+dy
            if 0<=x<32 and 0<=y<32: px[x,y]=col
    if extra:
        for (x,y,col) in extra:
            if 0<=x<32 and 0<=y<32: px[x,y]=col
    return im
def breathe(name,pal,striped):
    g=copyg(GC if name=='coco' else G)
    if striped: stripes(g)
    if name=='coco':
        for r in range(6,10):
            for c in range(2,13):
                if g[r][c]=='H' and not (r==6 and c in (2,12)): g[r][c]='M'
    inh=head_down(g,1)
    return [render(g,pal),render(inh,pal),render(inh if name=='coco' else tail_flick(inh),pal),render(g,pal)]
def zz(i):
    Z=(240,240,255,255); pts=[]
    def Zs(x,y): return [(x,y),(x+1,y),(x+2,y),(x+3,y),(x+2,y+1),(x+1,y+2),(x,y+3),(x+1,y+3),(x+2,y+3),(x+3,y+3)]
    sets=[Zs(24,12),Zs(27,5)]
    for k in range(min(i+1,2)):
        for (x,y) in sets[k]: pts.append((x,y-(0 if i<2 else 1),Z))
    return pts
out={}
for name,striped in (('ash',False),('gordita',True),('coco',False)):
    pal=dict(PAL[name]); pal['R']=(240,30,30)
    b=breathe(name,pal,striped)
    w=[render2(g,pal,dy=d) for g,d in walk_frames(name)]
    s=[render2(sleep_grid(name,i in (1,2)),pal,extra=zz(i)) for i in range(4)]
    out[name]=dict(breathe=b,walk=w,sleep=s)
def strip(frames,fn):
    st=Image.new('RGBA',(32*len(frames),32),(0,0,0,0))
    for i,f in enumerate(frames): st.paste(f,(i*32,0))
    st.save(os.path.join(OUT,fn+'.png'))
for n in out:
    strip(out[n]['breathe'],n+'_idle'); strip(out[n]['walk'],n+'_walk'); strip(out[n]['sleep'],n+'_sleep')
# game uses gordita_nap = sleep
strip(out['gordita']['sleep'],'gordita_nap')
# jump for ash: walk frame 0 (stretched) and 2
strip([out['ash']['walk'][0],out['ash']['walk'][2]],'ash_jump')
# per-cat sheet: rows breathe / walk / sleep, and animated GIF preview
SC=6
for n in out:
    sheet=Image.new('RGBA',(32*4,32*3),(0,0,0,0))
    for r,k in enumerate(('breathe','walk','sleep')):
        for i,f in enumerate(out[n][k]): sheet.paste(f,(i*32,r*32))
    sheet.save(os.path.join(OUT,f'{n}_sheet.png'))
frames=[]
for i in range(8):
    fr=Image.new('RGBA',(3*112+16,3*36+16),(170,196,240,255))
    for col,n in enumerate(('gordita','ash','coco')):
        for row,(k,speed) in enumerate((('breathe',1),('walk',2),('sleep',1))):
            f=out[n][k][(i*speed//2 if speed==1 else i)%4]
            fr.paste(f,(8+col*112+40,8+row*36),f)
    frames.append(fr.resize((fr.width*4,fr.height*4),Image.NEAREST).convert('RGB'))
frames[0].save(os.path.join(OUT,'_animations_preview.gif'),save_all=True,append_images=frames[1:],duration=160,loop=0)
print('ok')
names=["ash_idle","ash_walk","ash_jump","ash_sneeze","ash_eat","gordita_idle","gordita_walk","gordita_nap","gordita_smack","coco_idle","coco_walk","coco_sleep","coco_night","searcher_walk","bowl"]
imgs=[Image.open(os.path.join(OUT,n+".png")) for n in names if os.path.exists(os.path.join(OUT,n+".png"))]
S=6; W=max(i.width for i in imgs)*S+20; H=sum(i.height*S+10 for i in imgs)+10
pv=Image.new("RGBA",(W,H),(245,240,230,255)); y=10
for im in imgs:
    b=im.resize((im.width*S,im.height*S),Image.NEAREST); pv.paste(b,(10,y),b); y+=im.height*S+10
pv.save(os.path.join(OUT,"_preview_sprites.png"))
