"""Builds every image in ../assets.  Usage: pip install pillow && python tools/build.py [panels]"""
import os,sys,math,random
from gfx import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')
SW,SH=240,160
WALK=walker();FOX=foxspirit();BACK=back();FRONT=front()
def put(im,s,x,y):im.paste(s,(int(x),int(y)),s)
def rr(im,b,r,fill,out=None,w=1):ImageDraw.Draw(im).rounded_rectangle(b,r,fill=fill,outline=out,width=w)
# ------------------------------------------------------------------ tiles
GR=(120,208,152);GR2=(96,184,128);GRL=(152,224,168);TG=(56,152,88);TGD=(32,112,72);TGL=(104,200,112)
PA=(232,216,152);PA2=(208,184,120)
PK=(248,168,192);PKD=(216,104,152);PKL=(255,216,224)
def tile(fn,w=16,h=16):
    im=Image.new('RGBA',(w,h),T);fn(im,ImageDraw.Draw(im));return im
def _tall(im,d):
    d.rectangle([0,0,15,15],fill=TG)
    for x,y in((0,1),(8,1),(4,8),(12,8),(-4,8)):
        d.polygon([(x,y+7),(x+1,y),(x+3,y+5),(x+6,y),(x+7,y+7)],fill=TGL);d.line([(x+1,y+1),(x+3,y+6),(x+6,y+1)],fill=TGD)
TALL=tile(_tall)
def _tree(im,d):
    part(im,pol((12,26),(20,26),(20,37),(23,39),(9,39),(12,37)),(144,96,64),(104,64,56),None,2)
    part(im,multi(ell(1,8,20,29),ell(12,8,31,29),ell(6,1,26,20)),PK,PKD,PKL,4)
    d=ImageDraw.Draw(im)
    for x,y in((8,14),(15,8),(20,15),(13,20),(24,21),(6,21),(18,24)):d.line([(x,y),(x+2,y)],fill=PKD);d.point((x+1,y-1),fill=PKL)
TREE=tile(_tree,33,41)
def flower(f):
    def g(im,d):
        for x,y in((3,3),(10,9)):
            y+=f;d.rectangle([x-1,y,x+3,y+2],fill=R);d.rectangle([x,y-1,x+2,y+3],fill=R);d.rectangle([x,y,x+2,y+2],fill=RL);d.point((x+1,y+1),fill=G)
    return tile(g)
FLOW=[flower(0),flower(1)]
def _dojo(im,d):
    part(im,pol((8,34),(88,34),(88,71),(8,71)),(248,232,200),(216,192,152),None,3)
    d=ImageDraw.Draw(im)
    for x in(8,28,66,86):d.rectangle([x,36,x+2,71],fill=(120,72,56))
    d.rectangle([8,68,88,71],fill=(136,136,152))
    for x in(13,71):
        d.rectangle([x,46,x+13,60],fill=W,outline=(120,72,56));d.line([(x+4,46),(x+4,60)],fill=(120,72,56));d.line([(x+9,46),(x+9,60)],fill=(120,72,56));d.line([(x,53),(x+13,53)],fill=(120,72,56))
    d.rectangle([39,46,57,71],fill=ND,outline=INK);d.line([(48,46),(48,71)],fill=INK)
    d.rectangle([39,46,57,52],fill=R,outline=INK)
    part(im,pol((0,34),(8,26),(20,20),(76,20),(88,26),(96,34),(92,38),(4,38)),ND,INK,N,3)
    part(im,pol((14,20),(26,10),(34,3),(62,3),(70,10),(82,20),(78,24),(18,24)),N,ND,NL,4)
    d=ImageDraw.Draw(im)
    for x in range(26,74,6):d.line([(48+(x-48)*2//3,6),(x,22)],fill=ND)
    for x in range(12,88,6):d.line([(48+(x-48)*9//10,27),(x,36)],fill=INK)
    d.rectangle([33,1,63,4],fill=G,outline=INK)
    part(im,pol((36,28),(60,28),(60,41),(36,41)),(248,232,200),None,None);text(im,49,31,"DOJO",RD,None,1,'c')
DOJO=tile(_dojo,97,73)
def _torii(im,d):
    for x in(9,39):part(im,pol((x,14),(x+5,14),(x+6,52),(x-1,52)),R,RD,None,2);part(im,pol((x-2,48),(x+7,48),(x+7,53),(x-2,53)),ND,INK,None,1)
    part(im,pol((5,20),(49,20),(49,24),(5,24)),R,RD,None,1)
    part(im,pol((24,11),(30,11),(30,20),(24,20)),G,GD,None,1)
    part(im,pol((1,6),(14,9),(40,9),(53,6),(51,14),(3,14)),R,RD,RL,2)
    part(im,pol((0,2),(14,5),(40,5),(54,2),(53,7),(40,9),(14,9),(1,7)),ND,INK,None,1)
TORII=tile(_torii,55,55)
def _lan(im,d):
    c=(176,176,192);s=(120,120,144)
    part(im,pol((5,14),(10,14),(11,23),(4,23)),c,s,None,1);part(im,pol((3,7),(12,7),(12,14),(3,14)),c,s,None,1)
    ImageDraw.Draw(im).rectangle([6,9,9,12],fill=G);part(im,pol((1,7),(6,2),(9,2),(14,7)),c,s,None,1)
LAN=tile(_lan,16,25)
MW,MH=24,13
PATH={(5,5),(5,6)}|{(x,7) for x in range(4,18)}|{(x,8) for x in range(4,18)}|{(16,y) for y in range(4,8)}|{(6,5),(6,6),(17,4),(17,5),(17,6)}|{(15,4),(15,5),(15,6)}
GRASS={(x,y) for x in range(12,22) for y in range(1,4)}
def world(f):
    im=Image.new('RGB',(MW*16,MH*16),GR);d=ImageDraw.Draw(im);rnd=random.Random(4)
    for y in range(MH):
        for x in range(MW):
            X,Y=x*16,y*16
            for _ in range(2):
                a,b=X+rnd.randrange(2,12),Y+rnd.randrange(3,13);d.line([(a,b),(a+1,b+1)],fill=GR2);d.point((a+3,b),fill=GR2);d.point((a,b-2),fill=GRL)
    for x,y in PATH:d.rounded_rectangle([x*16-2,y*16-2,x*16+17,y*16+17],3,fill=PA2)
    for x,y in PATH:d.rectangle([x*16,y*16,x*16+15,y*16+15],fill=PA)
    for x,y in sorted(PATH):
        a,b=x*16+rnd.randrange(12),y*16+rnd.randrange(13);d.rectangle([a,b,a+1,b],fill=PA2)
    # pond
    d.rounded_rectangle([128,152,220,196],10,fill=PA2);d.rounded_rectangle([130,154,218,194],9,fill=(72,152,216));d.rounded_rectangle([133,158,215,192],8,fill=(96,184,240))
    for i,(x,y) in enumerate(((145,165),(180,170),(160,182),(196,184))):
        o=(f//4+i)%3*2;d.line([(x+o,y),(x+o+7,y)],fill=(200,240,255))
    k=(f//2)%60;kx=145+(k if k<30 else 60-k);d.ellipse([kx,173,kx+7,176],fill=W);d.rectangle([kx+2,173,kx+4,175],fill=R)
    for x,y in GRASS:put(im,TALL,x*16,y*16)
    for x,y in((3,9),(6,10),(9,5),(12,5),(19,8),(20,6),(2,6),(4,10),(8,5)):put(im,FLOW[f//5%2],x*16,y*16)
    return im
BACKW=[world(f) for f in range(0,120,2)]
OBJ=[(TREE,x,y) for x,y in[(-8,30),(-8,62),(-8,94),(-8,126),(-8,158),(-8,186),(24,186),(56,190),(88,186),(120,192),(224,192),(256,186),(288,192),(320,186),(352,190),(356,30),(356,62),(356,94),(356,126),(356,158),(300,120),(326,140),(148,30),(176,34),(22,12),(150,2),(356,0),(122,20),(300,86)]]
OBJ+=[(DOJO,40,8),(TORII,237,48),(LAN,218,83),(LAN,292,83),(LAN,20,84)]
def overworld(px,py,di,fr,f,excl=False):
    im=BACKW[f//2%len(BACKW)].copy()
    it=[(o.height+y,o,x,y) for o,x,y in OBJ]+[(6*16+11,SENSEI,160,6*16-9)]
    s=WALK[di][fr];it.append((py+15,s,px,py-7))
    for b,o,x,y in sorted(it,key=lambda t:t[0]):
        ImageDraw.Draw(im).ellipse([x+2,b-3,x+13,b+1],fill=GR2) if o in(s,SENSEI) else 0
        put(im,o,x,y)
    if (round(px/16),round(py/16)) in GRASS:
        c=TALL.crop((0,8,16,16));put(im,c,px,py+8)
    if excl:rr(im,[px+2,py-25,px+13,py-9],3,W,INK);text(im,px+7,py-21,"!",R,None)
    cx=max(0,min(MW*16-SW,int(px)+8-SW//2));cy=max(0,min(MH*16-SH,int(py)+8-SH//2))
    im=im.crop((cx,cy,cx+SW,cy+SH));d=ImageDraw.Draw(im)
    for i in range(9): # drifting petals
        x=(i*53-f*(2+i%2))%260-10;y=(i*37+f*(1+i%2)*2)%176-8;d.rectangle([x,y,x+2,y+1],fill=PKL);d.point((x,y+1),fill=PKD)
    return im
def box(im,l1,l2='',n=999,arrow=False):
    rr(im,[3,116,236,157],5,(72,120,160));rr(im,[5,118,234,155],4,(168,208,224));rr(im,[7,120,232,153],3,W)
    text(im,15,125,l1[:n]);text(im,15,139,l2[:max(0,n-len(l1))])
    if arrow:ImageDraw.Draw(im).polygon([(221,143),(227,143),(224,147)],fill=R)
# ------------------------------------------------------------------ title
def title(f):
    im=Image.new('RGB',(SW,SH),(248,176,104));d=ImageDraw.Draw(im)
    for i,c in enumerate(((72,40,88),(120,48,96),(176,64,88),(224,96,80),(248,136,88))):d.rectangle([0,i*20,SW,i*20+19],fill=c)
    for i in range(4):d.line([(0,20+i*20-2),(SW,20+i*20-2)],fill=((120,48,96),(176,64,88),(224,96,80),(248,136,88))[i])
    d.ellipse([124,24,224,124],fill=(255,232,160));d.ellipse([128,28,220,120],fill=(248,240,200))
    d.polygon([(0,118),(40,96),(74,64),(88,64),(120,94),(170,110),(240,100),(240,160),(0,160)],fill=(136,64,112))
    d.polygon([(64,74),(74,64),(88,64),(97,73),(90,71),(84,77),(77,71),(70,78)],fill=PKL)
    d.polygon([(0,132),(60,118),(130,126),(240,112),(240,160),(0,160)],fill=(72,40,88))
    s=FRONT;put(im,s,134,49)
    d.rectangle([0,141,SW,160],fill=INK)
    for i in range(12):
        x=(i*47-f*3)%256-8;y=(i*29+f*2)%141;d.rectangle([x,y,x+2,y+1],fill=PKL)
    for o in((-1,0),(1,0),(0,-1),(0,2),(1,2),(-1,2)):text(im,10+o[0],14+o[1],"PRUVCODE",INK,None,3)
    text(im,10,14,"PRUVCODE",G,None,3)
    rr(im,[9,42,104,54],2,RD,INK);text(im,56,45,"SAMURAI VERSION",W,None,1,'c')
    if f//5%2==0:text(im,120,147,"PRESS START",W,None,1,'c')
    return im
# ------------------------------------------------------------------ battle
def bbg():
    im=Image.new('RGB',(SW,SH),(224,248,208));d=ImageDraw.Draw(im)
    for y in range(0,112,8):d.rectangle([0,y,SW,y+3],fill=(208,240,192))
    for x0,x1,y,h in((118,238,55,26),(-14,112,98,26)):
        d.ellipse([x0,y,x1,y+h],fill=(104,184,104));d.ellipse([x0+3,y+1,x1-3,y+h-4],fill=(152,216,128));d.ellipse([x0+12,y+4,x1-12,y+h-8],fill=(176,232,144))
    return im
BBG=bbg();CR=(248,248,216);HD=(72,88,80)
def hud(im,x,y,w,name,lv,hp,nums=False):
    h=37 if nums else 28
    rr(im,[x+2,y+2,x+w+2,y+h+2],5,(120,152,112));rr(im,[x,y,x+w,y+h],5,CR,HD,2)
    text(im,x+8,y+5,name,(64,64,72),(216,208,176));text(im,x+w-7,y+5,"Lv"+str(lv),(64,64,72),(216,208,176),1,'r')
    d=ImageDraw.Draw(im);bx=x+w-72;d.rounded_rectangle([bx-14,y+16,bx+64,y+22],2,fill=HD);text(im,bx-12,y+16,"HP",G,None)
    d.rectangle([bx+2,y+18,bx+62,y+20],fill=(200,200,184))
    if hp>0:d.rectangle([bx+2,y+18,bx+2+int(60*hp),y+20],fill=(88,208,128) if hp>.5 else (248,192,56) if hp>.2 else (240,80,56))
    if nums:text(im,x+w-7,y+26,"64/ 64",(64,64,72),(216,208,176),1,'r')
def battle(f,msg='',msg2='',n=999,menu=None,hp=1,ex=0,px=0,slash=-1,vis=True,faint=0,huds=True,arrow=False,sel=0):
    im=BBG.copy();b=(f//5)%2
    if vis and faint<72:
        s=FOX.crop((0,0,76,72-faint));put(im,s,142+ex,1+faint+(0 if faint else b))
    d=ImageDraw.Draw(im)
    if slash>=0:
        for i in range(3):
            t=slash-i
            if 0<=t<4:
                x=150+i*16;L=(18,44,62,62)[t];o=(0,0,8,34)[t]
                d.line([(x+44-o,3+o),(x+44-L,3+L)],fill=INK,width=6);d.line([(x+44-o,3+o),(x+44-L,3+L)],fill=W,width=4);d.line([(x+44-o,3+o),(x+44-L,3+L)],fill=(120,232,240),width=1)
    put(im,BACK,12+px,40+(1-b))
    if huds:hud(im,8,4,112,"FORGETSUNE",26,hp);hud(im,122,75,112,"PRUVCODE",26,1,True)
    d=ImageDraw.Draw(im);d.rectangle([0,113,SW,160],fill=INK);rr(im,[2,115,237,157],4,G,None);rr(im,[4,117,235,155],3,N);d.rectangle([6,119,233,153],fill=(48,88,112))
    if menu is None:
        text(im,14,124,msg[:n],W,ND);text(im,14,138,msg2[:max(0,n-len(msg))],W,ND)
        if arrow:ImageDraw.Draw(im).polygon([(222,143),(228,143),(225,147)],fill=R)
    else:
        rr(im,[4,117,235,155],3,W,(120,112,144),2)
        items=("RECALL","INDEX","GRAPH","RECORD") if menu=='moves' else ("FIGHT","BAG","PARTY","RUN")
        for i,t in enumerate(items):
            x,y=22+(i%2)*(68 if menu=='moves' else 68),124+(i//2)*15;text(im,x,y,t,(64,64,72))
            if i==sel:ImageDraw.Draw(im).polygon([(x-8,y),(x-8,y+6),(x-4,y+3)],fill=INK)
        ImageDraw.Draw(im).line([(152,119),(152,153)],fill=(120,112,144),width=2)
        if menu=='moves':text(im,160,124,"PP   30/30",(64,64,72));text(im,160,139,"TYPE/TRACE",(64,64,72))
        else:text(im,160,124,"What will",(64,64,72));text(im,160,139,"you do?",(64,64,72))
    return im
# ------------------------------------------------------------------ console
CW,CH=400,212;SX,SY=80,20
def shell(btn):
    im=Image.new('RGBA',(CW,CH),T);B=(200,48,56);BD=(136,24,48);BL=(240,104,96)
    for x in(10,CW-71):part(im,lambda d,x=x:d.rounded_rectangle([x,1,x+60,20],6,fill=255),(168,168,192),(112,112,144),W,2)
    part(im,multi(lambda d:d.rounded_rectangle([18,5,CW-19,CH-4],16,fill=255),lambda d:d.rounded_rectangle([1,14,CW-2,CH-26],30,fill=255)),B,BD,BL,4)
    rr(im,[SX-14,SY-10,SX+SW+13,SY+SH+20],8,INK);rr(im,[SX-12,SY-8,SX+SW+11,SY+SH+18],7,(56,56,80))
    d=ImageDraw.Draw(im);text(im,SX+SW//2,SY+SH+6,"SAMURAI BOY ADVANCE",(184,184,208),None,1,'c')
    d.rectangle([SX-9,70,SX-6,73],fill=(96,240,120))
    # d-pad
    cx,cy=36,82;part(im,ell(cx-26,cy-26,cx+26,cy+26),BD,None,None,2,BD)
    part(im,multi(lambda d:d.rounded_rectangle([cx-7,cy-21,cx+7,cy+21],2,fill=255),lambda d:d.rounded_rectangle([cx-21,cy-7,cx+21,cy+7],2,fill=255)),(80,80,104),(56,56,80),(128,128,152),2)
    d=ImageDraw.Draw(im)
    for k,dx,dy in(('u',0,-1),('d',0,1),('l',-1,0),('r',1,0)):
        x,y=cx+dx*15,cy+dy*15;p=[(x+dx*3,y+dy*3),(x-dx*2+dy*3,y-dy*2+dx*3),(x-dx*2-dy*3,y-dy*2-dx*3)]
        d.polygon(p,fill=G if k in btn else INK)
    for k,x,y in(('A',376,72),('B',346,90)):
        on=k in btn;part(im,ell(x-12,y-12,x+12,y+12),BD,None,None,1,BD)
        o=1 if on else 0;part(im,ell(x-10,y-10+o,x+10,y+10+o),G if on else (80,80,104),GD if on else (56,56,80),GL_ if on else (128,128,152),2)
        text(im,x+1,y-3+o,k,INK if on else (184,184,208),None,1,'c')
    d=ImageDraw.Draw(im)
    for k,y in(('START',132),('SELECT',152)):
        on=k in btn;rr(im,[14,y,30,y+7],3,G if on else (80,80,104),INK);text(im,34,y+1,k[:5] if k=='START' else 'SEL',W,None)
    for i in range(5):
        for j in range(4):
            d.ellipse([340+i*8+j*1,134+j*9,343+i*8+j*1,137+j*9],fill=BD)
    return im
SHC={}
FR=[]
def emit(s,btn=(),ms=80):
    k=tuple(btn)
    if k not in SHC:SHC[k]=shell(k)
    c=SHC[k].copy();c.paste(s,(SX,SY));FR.append((c,ms))
clk=[0]
def tick():clk[0]+=1;return clk[0]
def fade(s,steps=4,col=(0,0,0),rev=False):
    q=range(1,steps+1)
    for i in(reversed(q) if rev else q):
        # GBA-style blocky iris: closing bars instead of blended colours keep the palette small
        c=s.copy();d=ImageDraw.Draw(c);h=SH//2*i//steps
        d.rectangle([0,0,SW,h],fill=INK);d.rectangle([0,SH-h,SW,SH],fill=INK);emit(c)
def hero():
    for i in range(34):emit(title(i),('START',) if i>30 else ())
    fade(title(34))
    P=[5*16,5*16]
    fade(overworld(*P,'d',0,0),rev=True)
    for _ in range(4):emit(overworld(*P,'d',0,tick()))
    def walk(di,n):
        dx,dy={'d':(0,1),'u':(0,-1),'l':(-1,0),'r':(1,0)}[di]
        for i in range(n*4):
            P[0]+=dx*4;P[1]+=dy*4;emit(overworld(*P,di,(i//2)%4,tick()),(di,))
    def say(l1,l2,hold=17):
        n=0;L=len(l1+l2)
        while n<L:n+=4;s=overworld(*P,'u',0,tick());box(s,l1,l2,n);emit(s)
        for i in range(hold):s=overworld(*P,'u',0,tick());box(s,l1,l2,arrow=i//3%2==0);emit(s,('A',) if i>hold-3 else ())
    walk('d',2);walk('r',5);emit(overworld(*P,'u',0,tick()),('u',));emit(overworld(*P,'u',0,tick()),('A',))
    say("SENSEI: AI agents forget it all","when the chat ends...")
    say("PRUVCODE: Then I'll build them","a memory that lasts!")
    walk('r',6);walk('u',5)
    for i in range(7):s=overworld(*P,'u',0,tick(),True);emit(s)
    s=overworld(*P,'u',0,tick())
    for i in range(4):emit(Image.new('RGB',(SW,SH),INK if i%2 else W) if i%2==0 else s)
    for i in range(1,7): # interlaced wipe
        c=s.copy();d=ImageDraw.Draw(c)
        for y in range(0,SH,16):
            w=SW*i//6;d.rectangle([0,y,w,y+7],fill=INK);d.rectangle([SW-w,y+8,SW,y+15],fill=INK)
        emit(c)
    for i in range(9):emit(battle(0,ex=(8-i)*14,px=-(8-i)*14,huds=False))
    def bsay(a,b='',hold=11,**k):
        n=0
        while n<len(a+b):n+=4;emit(battle(tick(),a,b,n,**k))
        for i in range(hold):emit(battle(tick(),a,b,arrow=i//3%2==0,**k),('A',) if i>hold-3 else ())
    bsay("Wild FORGETSUNE appeared!","It eats your agents' context!",14)
    for i in range(8):emit(battle(tick(),menu='main'),('A',) if i>5 else ())
    def attack(sel,name,h0,h1,keys):
        cur=0
        for i in range(4):emit(battle(tick(),menu='moves',sel=0,hp=h0))
        for k,c in keys:
            for i in range(4):emit(battle(tick(),menu='moves',sel=c,hp=h0),(k,) if i<2 else ())
        for i in range(3):emit(battle(tick(),menu='moves',sel=sel,hp=h0),('A',))
        bsay("PRUVCODE used "+name+"!",hold=3,hp=h0)
        m="PRUVCODE used "+name+"!"
        for p in(6,14,20):emit(battle(0,m,px=p,hp=h0))
        for t in range(6):emit(battle(0,m,px=20,hp=h0,slash=t))
        for t in range(6):emit(battle(0,m,px=max(0,16-t*5),hp=h0,vis=t%2==1,ex=3 if t%4==1 else 0))
        for t in range(1,11):emit(battle(0,m,hp=h0+(h1-h0)*t/10))
    attack(1,"INDEX",1,.45,[('r',1)])
    bsay("The whole codebase is mapped!",hp=.45)
    attack(0,"RECALL",.45,0,[])
    bsay("It's super effective!",hp=0)
    for t in range(1,8):emit(battle(0,"It's super effective!",hp=0,faint=t*11))
    bsay("FORGETSUNE fainted!","The next chat remembers.",20,hp=0,vis=False)
    fade(battle(0,"FORGETSUNE fainted!","The next chat remembers.",hp=0,vis=False))
def gif(frames,name,scale):
    # merge identical neighbours, shared exact palette
    m=[]
    for im,ms in frames:
        if m and m[-1][0].tobytes()==im.tobytes():m[-1][1]+=ms
        else:m.append([im,ms])
    cols=set()
    for im,_ in m:cols|={c[1][:3] for c in im.getcolors(99999) if c[1][3]}
    cols=sorted(cols);assert len(cols)<=254,len(cols)
    ix={c:i for i,c in enumerate(cols)};tr=255;pal=sum(map(list,cols),[]);pal+=[0]*(768-len(pal))
    P=[]
    for im,_ in m:
        raw=im.tobytes();cache={}
        o=bytearray(im.width*im.height)
        for i in range(len(o)):
            q=raw[i*4:i*4+4];v=cache.get(q)
            if v is None:v=cache[q]=ix[tuple(q[:3])] if q[3] else tr
            o[i]=v
        p=Image.frombytes('P',im.size,bytes(o));p.putpalette(pal);P.append(p.resize((im.width*scale,im.height*scale),0))
    fn=os.path.join(OUT,name);P[0].save(fn,save_all=True,append_images=P[1:],duration=[x[1] for x in m],loop=0,transparency=tr,disposal=1,optimize=False)
    print(name,len(P),'frames',sum(x[1] for x in m)/1000,'s',len(cols),'colours',os.path.getsize(fn)//1024,'KB')
# ------------------------------------------------------------------ panels
def panel(w,h,a,b,edge=INK):
    im=Image.new('RGBA',(w,h),T);rr(im,[0,0,w-1,h-1],7,edge);rr(im,[2,2,w-3,h-3],5,b);d=ImageDraw.Draw(im)
    for y in range(6,h-6,8):d.rectangle([4,y,w-5,y+3],fill=a)
    return im
def flame(im,x,y):
    part(im,pol((x+18,y),(x+27,y+11),(x+30,y+8),(x+35,y+22),(x+30,y+34),(x+20,y+37),(x+8,y+35),(x+2,y+24),(x+7,y+11),(x+11,y+16)),(248,112,48),R,G,3)
    part(im,pol((x+19,y+15),(x+27,y+27),(x+23,y+34),(x+15,y+34),(x+11,y+27)),G,(248,168,56),GL_,2,None)
    d=ImageDraw.Draw(im);d.rectangle([x+14,y+24,x+16,y+28],fill=INK);d.rectangle([x+22,y+24,x+24,y+28],fill=INK)
def penguin(im,x,y):
    part(im,pol((x-1,y+38),(x+4,y+31),(x+32,y+31),(x+37,y+38)),(200,240,255),(120,192,232),W,2)
    for a in(x+9,x+19):part(im,ell(a,y+31,a+8,y+35),G,GD,None,1)
    part(im,pol((x+7,y+16),(x+2,y+27),(x+8,y+27)),ND,INK,None,1);part(im,pol((x+29,y+16),(x+34,y+27),(x+28,y+27)),ND,INK,None,1)
    part(im,ell(x+6,y+1,x+30,y+34),N,ND,NL,3);part(im,ell(x+10,y+14,x+26,y+33),W,WD,None,3,None)
    part(im,multi(ell(x+9,y+6,x+18,y+17),ell(x+18,y+6,x+27,y+17)),W,None,None,1,None)
    d=ImageDraw.Draw(im)
    for a in(x+13,x+21):d.rectangle([a,y+9,a+2,y+12],fill=INK);d.point((a,y+9),fill=W)
    d.polygon([(x+15,y+13),(x+21,y+13),(x+18,y+17)],fill=G)
    d.rectangle([x+8,y+18,x+28,y+20],fill=R);d.rectangle([x+23,y+20,x+26,y+26],fill=R)
ART=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art')
def art(n):return Image.open(os.path.join(ART,n+'.png')).convert('RGBA')
def scene_file(n):return lambda f:art(n)
def scene_fire(f):
    im=Image.new('RGBA',(74,56),(40,32,72));d=ImageDraw.Draw(im)
    for x,y in((6,6),(16,14),(60,5),(68,17),(52,12),(10,26)):d.point((x,y),fill=W)
    d.rectangle([0,46,74,56],fill=(24,24,48));d.rectangle([4,34,18,47],fill=(24,24,48));d.rectangle([8,24,11,34],fill=(24,24,48));d.rectangle([56,30,70,47],fill=(24,24,48));d.rectangle([62,20,65,30],fill=(24,24,48))
    for x,y in((7,38),(13,38),(59,35),(65,35),(59,41)):d.rectangle([x,y,x+2,y+2],fill=G)
    flame(im,18,11+f);return im
def scene_ice(f):
    im=Image.new('RGBA',(74,56),(168,224,248));d=ImageDraw.Draw(im)
    d.polygon([(0,40),(12,18),(22,30),(30,40)],fill=(224,240,255));d.polygon([(44,40),(58,14),(74,36),(74,40)],fill=(224,240,255));d.polygon([(58,14),(74,36),(74,40),(62,40)],fill=(176,208,240))
    d.rectangle([0,40,74,56],fill=(88,160,216))
    for i in range(10):x,y=(i*17+5)%74,(i*23+f*3)%40;d.point((x,y),fill=W)
    penguin(im,19,11+f);return im
def slot(name,ttl,sub,lines,scene,a,b,btn="> VIEW REPO"):
    fs=[]
    for f in(0,1):
        im=panel(200,100,a,b);d=ImageDraw.Draw(im);d.rectangle([6,7,83,66],fill=INK);d.rectangle([7,8,82,65],fill=W);im.paste(scene(f),(8,9))
        text(im,89,10,ttl,W,INK);text(im,89,22,sub,G,INK)
        for i,l in enumerate(lines):
            assert 89+tw(l)<196,l
            text(im,89,36+i*10,l,W,INK)
        rr(im,[7,74,192,93],4,W,INK);text(im,100,80,btn,R if f else INK,None,1,'c');fs.append((im,480))
    gif(fs,name,4)
def play():
    fs=[]
    for f in range(8):
        im=panel(200,132,(88,48,104),(72,40,88));d=ImageDraw.Draw(im)
        d.rectangle([7,8,192,80],fill=INK);w=BACKW[f].crop((190,46,374,117));im.paste(w,(8,9))
        s=WALK['r'][f%4];im.paste(s,(20+f*4,44),s);s=TORII;im.paste(s,(78,16),s)
        s=FOX.crop((0,0,76,60));im.paste(s,(122,17+f//4),s)
        rr(im,[7,86,192,106],4,G if f<4 else GL_,INK);text(im,100,93,"PLAY THE GAME",INK,None,1,'c')
        text(im,100,114,"Keyboard, mouse or touch",W,INK,1,'c');fs.append((im,160))
    gif(fs,'play.gif',4)
def known():
    im=panel(200,132,(88,128,184),(80,112,168));rr(im,[7,7,192,21],3,N,INK);text(im,13,11,"LANGUAGES KNOWN",W,ND)
    for i,(k,n,u) in enumerate((('python',"Python","TRACE, SIH26162"),('typescript',"TypeScript","All 4 quests"),('javascript',"JavaScript","All 4 quests"),('html5',"HTML","RUBARU"),('css',"CSS","All 4 quests"))):
        y=25+int(i*20.4);rr(im,[7,y,192,y+20],3,W,INK);a=ICO(k);im.paste(a,(13,y+2),a)
        text(im,38,y+7,n,(64,64,72),None);text(im,187,y+7,u,(104,104,120),None,1,'r')
    save(im,'languages.png')
def ICO(k):
    if k=='xgboost': # no official square mark, so this one is hand-drawn
        im=Image.new('RGBA',(17,17),T);d=ImageDraw.Draw(im);rr(im,[0,0,16,16],2,(24,96,160));d.rectangle([3,9,5,13],fill=W);d.rectangle([7,6,9,13],fill=W);d.rectangle([11,3,13,13],fill=GL_);return im
    return art(k)
def stack():
    im=panel(200,132,(104,160,136),(88,144,120));rr(im,[7,7,192,21],3,(32,88,72),INK);text(im,13,11,"TECH STACK",W,INK)
    L=[('nextdotjs',"Next.js"),('fastapi',"FastAPI"),('react',"React"),('postgresql',"PostgreSQL"),('astro',"Astro"),('sqlite',"SQLite"),('tailwindcss',"Tailwind"),('xgboost',"XGBoost"),('threedotjs',"Three.js"),('docker',"Docker")]
    for i,(k,n) in enumerate(L):
        x=7+i%2*94;y=25+int(i//2*20.4);rr(im,[x,y,x+91,y+20],3,W,INK);s=ICO(k);im.paste(s,(x+6,y+2),s);text(im,x+30,y+7,n,(64,64,72),None)
    save(im,'stack.png')
def save(im,n,s=4):
    im.resize((im.width*s,im.height*s),0).convert('RGBA').quantize(255,method=2).save(os.path.join(OUT,n),optimize=True);print(n,os.path.getsize(os.path.join(OUT,n))//1024,'KB')
def card():
    im=panel(200,132,(248,216,136),(248,200,104));rr(im,[7,7,192,21],3,R,INK);text(im,13,11,"TRAINER CARD",W,RD);text(im,187,11,"No.13558",W,RD,1,'r')
    rr(im,[108,27,192,124],4,(184,224,240),INK);s=FRONT;im.paste(s,(109,31),s)
    c=(72,56,64);h=(248,232,176)
    for i,(k,v) in enumerate((("NAME","PRUTHVI GOWDA"),("CLASS","SAMURAI DEV"),("TOWN","BENGALURU"),("QUEST","AI MEMORY"))):
        text(im,11,28+i*24,k,RD,None);text(im,11,38+i*24,v,c,h);ImageDraw.Draw(im).line([(11,48+i*24),(102,48+i*24)],fill=GD)
    save(im,'trainer-card.png')
def game():
    """Sprites, map and font for the playable version in ../docs"""
    import json
    DOC=os.path.join(OUT,'..','docs');S={}
    S.update(title=title(5).convert('RGBA'),map0=world(0).convert('RGBA'),map1=world(5).convert('RGBA'),bbg=BBG.convert('RGBA'),fox=FOX,back=BACK,sensei=SENSEI,tree=TREE,dojo=DOJO,torii=TORII,lan=LAN,tall=TALL.crop((0,8,16,16)))
    for k in'dulr':
        for i in range(4):S[k+str(i)]=WALK[k][i]
    sg=Image.new('RGBA',(18,18),T);part(sg,pol((8,9),(10,9),(10,16),(8,16)),(120,72,56),None,None,1);part(sg,pol((2,2),(15,2),(15,10),(2,10)),(216,160,96),(168,112,64),None,2);d=ImageDraw.Draw(sg);d.line([(4,4),(13,4)],fill=(104,64,56));d.line([(4,7),(10,7)],fill=(104,64,56));S['sign']=sg
    x=y=h=0;at={};im=Image.new('RGBA',(640,900),T)
    for k,v in sorted(S.items(),key=lambda t:-t[1].height):
        if x+v.width>640:x=0;y+=h+1;h=0
        im.paste(v,(x,y));at[k]=[x,y,v.width,v.height];x+=v.width+1;h=max(h,v.height)
    im=im.crop((0,0,640,y+h));im.quantize(255,method=2).save(os.path.join(DOC,'atlas.png'),optimize=True)
    names={id(TREE):'tree',id(DOJO):'dojo',id(TORII):'torii',id(LAN):'lan'}
    open(os.path.join(DOC,'data.js'),'w').write('const ATLAS=%s,FONT=%s,OBJ=%s,GRASS=%s,MAP=[%d,%d];\n'%tuple([json.dumps(v,separators=(',',':')) for v in(at,GL,[[names[id(o)],a,b] for o,a,b in OBJ],sorted(map(list,GRASS)))]+[MW,MH]))
    shell(()).save(os.path.join(DOC,'shell.png'),optimize=True);shell(('u','d','l','r','A','B','START','SELECT')).save(os.path.join(DOC,'shell-on.png'),optimize=True)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    if 'panels' not in sys.argv:hero();gif(FR,'hero.gif',3)
    slot('trace.gif',"TRACE","MAIN QUEST",("Local-first","memory for AI","coding agents"),scene_file('trace'),(72,168,176),(56,144,160))
    slot('sih26162.gif',"SIH26162","SIDE QUEST",("Finds industrial","fires in NASA","satellite data"),scene_fire,(232,136,80),(216,112,64))
    slot('polarsphere.gif',"POLARSPHERE 360","ICE QUEST",("India's polar","science, open","to explore"),scene_ice,(96,168,224),(72,144,208),"> VISIT SITE")
    slot('rubaru.gif',"RUBARU","TOWN QUEST",("Student-led","community of","IIIT Kalyani"),scene_file('rubaru'),(56,104,88),(40,80,72),"> VISIT SITE")
    card();known();stack();play();game()
