"""Pixel helpers, font and original sprites. Everything is drawn in code at GBA scale."""
from PIL import Image, ImageDraw, ImageChops
T=(0,0,0,0)
INK=(40,40,56)
F="""0000000000 00005F0000 0007000700 147F147F14 242A7F2A12 2313086462 3649562050 0008070300 001C224100 0041221C00 2A1C7F1C2A 08083E0808 0080703000 0808080808 0000606000 2010080402
3E5149453E 00427F4000 7249494946 2141494D33 1814127F10 2745454539 3C4A494931 4121110907 3649494936 464949291E 0000140000 0040340000 0008142241 1414141414 0041221408 0201590906
3E415D594E 7C1211127C 7F49494936 3E41414122 7F4141413E 7F49494941 7F09090901 3E41415173 7F0808087F 00417F4100 2040413F01 7F08142241 7F40404040 7F021C027F 7F0408107F 3E4141413E
7F09090906 3E4151215E 7F09192946 2649494932 03017F0103 3F4040403F 1F2040201F 3F4038403F 6314081463 0304780403 6159494D43 007F414141 0204081020 004141417F 0402010204 4040404040
0003070800 2054547840 7F28444438 3844444428 384444287F 3854545418 00087E0902 18A4A49C78 7F08040478 00447D4000 2040403D00 7F10284400 00417F4000 7C04780478 7C08040478 3844444438
FC18242418 18242418FC 7C08040408 4854545424 04043F4424 3C4040207C 1C2040201C 3C4030403C 4428102844 4C9090907C 4464544C44 0008364100 0000770000 0041360800 0201020402""".split()
GL={}
for i,h in enumerate(F):
    c=[int(h[j:j+2],16) for j in range(0,10,2)]
    if chr(32+i)!=' ':
        while c and c[0]==0:c.pop(0)
        while c and c[-1]==0:c.pop()
    else:c=[0,0,0]
    GL[chr(32+i)]=c
def tw(s): return sum(len(GL[c])+1 for c in s)-1
def text(im,x,y,s,col=(88,88,96),sh=(208,208,200),scale=1,align='l'):
    w=tw(s)*scale
    if align=='c':x-=w//2
    if align=='r':x-=w
    d=ImageDraw.Draw(im)
    for pas in ((1,sh),(0,col)):
        o,c=pas
        if c is None: continue
        cx=x
        for ch in s:
            for b in GL[ch]:
                for r in range(8):
                    if b>>r&1:
                        if o:
                            for dx,dy in((1,0),(0,1),(1,1)):
                                X,Y=cx+dx*scale,y+(r+dy)*scale
                                d.rectangle([X,Y,X+scale-1,Y+scale-1],fill=c)
                        else:d.rectangle([cx,y+r*scale,cx+scale-1,y+r*scale+scale-1],fill=c)
                cx+=scale
            cx+=scale
def shift(m,dx,dy):
    o=Image.new('L',m.size,0);o.paste(m,(dx,dy));return o
def grow(m):
    o=m
    for d in((1,0),(-1,0),(0,1),(0,-1)):o=ImageChops.lighter(o,shift(m,*d))
    return o
def part(im,fn,base,shade=None,light=None,k=3,out=INK,l=1):
    """One cel-shaded, outlined shape."""
    m=Image.new('L',im.size,0);fn(ImageDraw.Draw(m))
    if out:im.paste(out,(0,0),grow(m))
    im.paste(base,(0,0),m)
    if shade:im.paste(shade,(0,0),ImageChops.subtract(m,shift(m,-k,-k)))
    if light:
        inner=ImageChops.subtract(m,shift(m,k,k))
        im.paste(light,(0,0),ImageChops.darker(shift(inner,l,l),ImageChops.darker(m,shift(m,-k,-k))))
def ell(*b):return lambda d:d.ellipse(b,fill=255)
def pol(*p):return lambda d:d.polygon(p,fill=255)
def multi(*f):
    def g(d):
        for x in f:x(d)
    return g
# --- palette
R=(216,56,48);RD=(152,32,48);RL=(248,120,96)
G=(248,200,72);GD=(200,136,32);GL_=(255,240,160)
N=(56,72,128);ND=(40,48,88);NL=(96,120,184)
S=(248,208,168);SD=(216,152,120);W=(248,248,248);WD=(192,200,224)
PAL={'.':None,'K':INK,'R':R,'D':RD,'r':RL,'G':G,'g':GD,'S':S,'s':SD,'B':N,'b':ND,'n':NL,'W':W,'w':WD,'Y':G,'T':(144,96,56),'t':(104,64,48),'H':(168,168,184),'P':(120,96,144),'p':(88,64,112)}
def spr(s):
    L=s.split();w=max(map(len,L));im=Image.new('RGBA',(w,len(L)),T)
    for y,l in enumerate(L):
        for x,c in enumerate(l):
            if PAL[c]:im.putpixel((x,y),PAL[c]+(255,))
    return im
HEAD_D="""..G..........G..
..GG........GG..
...GG.KKKK.GG...
...KGGRrrRGGK...
..KRRGGGGGGRRK..
..KRrrRGGRrrRK..
.KRRRRRRRRRRRRK.
.KDKKKKKKKKKKDK.
KDDKSSSSSSSSKDDK
KDKSSKSSSSKSSKDK
.KKSSKSSSSKSSKK.
..KsSSSSSSSSsK..
...KWWWWWWWWK...
..KBKwWWWWwKBK..
.KRBBKwWWwKBBRK.
.KDRBBBKKBBBRDK.
.KSKYYYYYYYYKSK.
"""
HEAD_U="""..G..........G..
..GG........GG..
...GG.KKKK.GG...
...KGRrrRRGGK...
..KRRrRRRRRRRK..
..KRrRRRRRRRRK..
.KRRRRRRRRRRRRK.
.KRRRRRRRRRRRRK.
KDDDDDDDDDDDDDDK
KRRRRRRRRRRRRRRK
KDDDDDDDDDDDDDDK
.KKKKKKKKKKKKKK.
...KWWWWWWWwKGK.
..KBKWWwWWWKKK..
.KRBBKwWWKKKBRK.
.KDRBBKKKBBBRDK.
.KSKKKYYYYYYKSK.
"""
HEAD_L=""".G..............
.GG..KKKK.......
..GGKRrrRKK.....
..KGGRrRRRRK....
.KRGGRRRRRRRK...
.KRRRRRRRRRRRK..
KRRRRRRRRRDDDK..
KKKKKKKKKDRRRDK.
..KSSSSSKDDDDDK.
..KSKSSSSKRRDK..
..KSKSSSSKKDK...
..KSSSSSsK.K....
...KWWWWWWKK....
...KBBBBwWWWK...
..KBBRRBBKwWWK..
..KBRRDBBBKKK...
..KBKSSKBBKKK...
"""
LEG={'v0':"""..KKBBBBBBBBKK..
...KBBBKKBBBK...
...KbbK..KbbK...
...KKKK..KKKK...""",'v1':"""..KKBBBBBBBBKK..
...KBBBKKbbbK...
...KBBK..KKK....
...KbbK.........
...KKKK.........""",
'h0':"""...KYYYYYYKHHKK.
...KBBBBBBK.KKK.
...KbBBBbK......
...KKKKKKK......""",'h1':"""...KYYYYYYKHHKK.
..KBBBBBBBBKKKK.
.KbbKKKKbbbK....
.KKK...KKKK....."""}
def flip(i):return i.transpose(Image.FLIP_LEFT_RIGHT)
def walker():
    o={}
    for k,h in(('d',HEAD_D),('u',HEAD_U)):
        a=spr(h+LEG['v0']);b=spr(h+LEG['v1'])
        c=spr(h+'\n'.join(l[::-1] for l in LEG['v1'].split()))
        o[k]=[a,b,a,c]
    a=spr(HEAD_L+LEG['h0']);b=spr(HEAD_L+LEG['h1']);o['l']=[a,b,a,b];o['r']=[flip(x) for x in o['l']]
    return o
SENSEI=spr("""......KKKK......
....KKWWWWKK....
...KWWKKKKWWK...
...KWKSSSSKWK...
..KWKSSSSSSKWK..
..KWSSSSSSSSWK..
..KKWWSSSSWWKK..
..KSSKSSSSKSSK..
..KSSSSssSSSSK..
...KWWWWWWWWK...
...KSWWWWWWSK...
..KPKWWWWWWKPK..
.KPPPKWWWWKPPPK.
.KPpPPKWWKPPpPK.
.KSKPPPKKPPPKSK.
.KKKYYYYYYYYKKK.
...KPPPPPPPPK...
...KPpPPPPpPK...
...KppppppppK...
....KKKKKKKK....""")
def foxspirit():
    im=Image.new('RGBA',(76,72),T)
    V=(136,112,200);VD=(96,72,160);VL=(184,168,240);C=(120,232,240);CD=(72,168,216)
    # three flame tails
    for pts,tip in [(((40,58),(48,46),(47,30),(40,16),(47,8),(56,18),(59,32),(56,48),(48,62)),((40,16),(47,8),(56,18),(57,25),(51,21),(46,24))),
                    (((44,60),(56,50),(62,38),(61,25),(70,20),(75,32),(71,48),(60,60),(48,66)),((61,25),(70,20),(75,32),(73,38),(68,32),(63,34))),
                    (((44,64),(58,58),(66,52),(74,50),(73,60),(64,67),(48,69)),((66,52),(74,50),(73,60),(69,62),(69,57)))]:
        part(im,pol(*pts),V,VD,VL,3);part(im,pol(*tip),C,CD,(216,255,255),2,None)
    part(im,ell(18,34,50,69),V,VD,VL,5)
    part(im,ell(20,40,36,62),(240,240,255),(200,200,232),None,3,None)
    part(im,multi(pol((18,52),(25,52),(25,69),(15,69))),V,VD,VL,2)
    part(im,multi(pol((30,54),(38,52),(38,69),(28,69))),V,VD,VL,2)
    for x in(14,27):part(im,ell(x,64,x+11,70),(240,240,255),(200,200,232),None,2)
    # ears and head
    part(im,pol((10,24),(7,2),(22,14)),V,VD,VL,2);part(im,pol((13,19),(11,8),(18,14)),(232,136,176),None,None,1,None)
    part(im,pol((30,14),(45,2),(42,25)),V,VD,VL,2);part(im,pol((34,14),(41,8),(39,20)),(232,136,176),None,None,1,None)
    part(im,multi(ell(6,11,45,38),pol((8,30),(24,47),(42,30))),(240,240,255),(200,200,232),W,4)
    d=ImageDraw.Draw(im)
    # kitsune mask markings
    d.polygon([(23,13),(27,13),(26,22),(24,22)],fill=R);d.polygon([(17,14),(20,14),(21,20)],fill=R);d.polygon([(33,14),(30,14),(29,20)],fill=R)
    for s in(-1,1):
        c=25
        X=lambda v:c+s*v
        d.polygon([(X(4),28),(X(8),23),(X(15),21),(X(12),28),(X(7),30)],fill=INK)
        d.polygon([(X(6),27),(X(9),25),(X(12),24),(X(10),27)],fill=G);d.point((X(9),26),fill=INK);d.point((X(9),25),fill=INK)
        d.line([(X(10),33),(X(16),31)],fill=R);d.line([(X(10),35),(X(15),34)],fill=R)
    d.polygon([(22,37),(28,37),(25,40)],fill=INK);d.line([(25,40),(25,42)],fill=INK);d.line([(20,42),(25,43),(30,42)],fill=INK)
    return im
def katana(im,x0,y0,x1,y1,w=2):
    import math
    a=math.atan2(y1-y0,x1-x0);nx,ny=-math.sin(a),math.cos(a)
    P=lambda t,o:(round(x0+(x1-x0)*t+nx*o),round(y0+(y1-y0)*t+ny*o))
    part(im,pol(P(.22,-w),P(.7,-w-1),P(1,0),P(.7,w-1),P(.22,w)),(216,224,240),(144,160,192),W,1)
    part(im,pol(P(0,-w),P(.2,-w),P(.2,w),P(0,w)),ND,INK,NL,1)
    part(im,pol(P(.2,-w-3),P(.24,-w-3),P(.24,w+3),P(.2,w+3)),G,GD,None,1)
def horns(im,cx,y,s=1):
    f=lambda pts:pol(*[(cx+round(a*s),y+round(b*s)) for a,b in pts])
    p=[(1,0),(8,-3),(14,-10),(17,-20),(21,-12),(19,-2),(11,6),(1,8)]
    part(im,f(p),G,GD,GL_,2);part(im,f([(-a,b) for a,b in p]),G,GD,GL_,2)
def back():
    im=Image.new('RGBA',(92,84),T)
    katana(im,68,50,86,2)
    part(im,pol((14,62),(4,54),(0,60),(6,66),(0,74),(12,74),(22,70)),W,WD,None,3) # scarf tail
    part(im,pol((22,56),(66,56),(74,84),(16,84)),N,ND,NL,5)
    d=ImageDraw.Draw(im)
    for y in(66,72,78):
        d.line([(24,y),(66,y)],fill=ND)
        for x in range(26,66,5):d.line([(x,y),(x,y+2)],fill=R)
    part(im,pol((62,58),(74,54),(74,48),(66,44),(60,50)),N,ND,NL,2)
    part(im,ell(63,43,73,52),S,SD,None,3)
    for X in((6,56,30,62),(60,56,82,62)):
        x0,y0,x1,_=X
        for i in range(4):
            part(im,pol((x0+3-i,y0+i*6),(x1-3+i,y0+i*6),(x1+i-2,y0+i*6+5),(x0-i+2,y0+i*6+5)),R if i%2==0 else RD,RD,RL if i%2==0 else None,2)
    part(im,pol((22,50),(66,50),(62,60),(26,60)),W,WD,None,3)
    horns(im,44,17)
    part(im,ell(24,8,64,48),R,RD,RL,5)
    d=ImageDraw.Draw(im)
    for x in(34,54):d.line([(44+(x-44)//3,9),(x,20),(x+(x-44)//5,34)],fill=RD)
    d.line([(44,8),(44,34)],fill=RD)
    part(im,ell(40,5,48,11),G,GD,GL_,2)
    for i in range(3):
        part(im,pol((24-i*3,32+i*6),(64+i*3,32+i*6),(67+i*3,38+i*6),(21-i*3,38+i*6)),R if i%2 else RD,RD,None,2)
        d=ImageDraw.Draw(im)
        for x in range(26-i*3,66+i*3,6):d.line([(x,34+i*6),(x,36+i*6)],fill=G)
    return im
def front():
    im=Image.new('RGBA',(84,92),T)
    katana(im,20,84,76,16)
    part(im,pol((20,58),(64,58),(70,92),(14,92)),N,ND,NL,5)
    d=ImageDraw.Draw(im)
    for y in(74,80,86):
        d.line([(20,y),(64,y)],fill=ND)
        for x in range(22,64,5):d.line([(x,y),(x,y+2)],fill=R)
    for x0,x1 in((2,24),(60,82)):
        for i in range(4):
            part(im,pol((x0+3-i,60+i*7),(x1-3+i,60+i*7),(x1+i-2,66+i*7),(x0-i+2,66+i*7)),R if i%2==0 else RD,RD,RL if i%2==0 else None,2)
    part(im,pol((20,54),(64,54),(60,68),(42,74),(24,68)),W,WD,None,4)
    for s in(-1,1):
        X=lambda v:42+s*v
        part(im,pol((X(18),28),(X(28),38),(X(27),54),(X(18),56)),RD,None,R,2)
    part(im,pol((24,30),(60,30),(60,48),(52,58),(32,58),(24,48)),S,SD,None,4)
    d=ImageDraw.Draw(im)
    for s in(-1,1):
        X=lambda v:42+s*v
        d.line([(X(4),38),(X(13),35)],fill=INK,width=2)
        d.rectangle(sorted([X(6),X(11)])[:1]+[40]+sorted([X(6),X(11)])[1:]+[45],fill=W)
        d.rectangle(sorted([X(6),X(9)])[:1]+[40]+sorted([X(6),X(9)])[1:]+[45],fill=INK);d.point((X(8),41),fill=W)
    d.line([(41,47),(42,49)],fill=SD);d.line([(37,53),(46,52)],fill=INK)
    part(im,multi(ell(20,8,64,44)),R,RD,RL,5)
    # opening under the brim
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).rectangle([24,34,60,45],fill=255)
    f2=Image.new('RGBA',im.size,T);part(f2,pol((24,30),(60,30),(60,48),(52,58),(32,58),(24,48)),S,SD,None,4)
    im.paste(f2,(0,0),m);d=ImageDraw.Draw(im)
    for s in(-1,1):
        X=lambda v:42+s*v
        def rc(a,b,y0,y1,c):
            q=sorted([X(a),X(b)]);d.rectangle([q[0],y0,q[1],y1],fill=c)
        d.line([(X(4),39),(X(13),37)],fill=INK,width=2);rc(6,11,41,46,W);rc(6,9,41,46,INK);d.point((X(8),42),fill=W)
    part(im,pol((18,28),(66,28),(69,36),(42,33),(15,36)),RD,None,R,2)
    d=ImageDraw.Draw(im);d.line([(42,9),(42,26)],fill=RD)
    horns(im,42,21);part(im,ell(37,18,47,28),G,GD,GL_,2)
    return im
