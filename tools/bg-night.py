# 학생 화면 뒤 도트 밤 마을 그림을 만든다: python3 tools/bg-night.py (Pillow 필요)
import random,math
from PIL import Image,ImageDraw
W,H=640,360;R=random.Random(7)
B=[[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]]
hx=lambda s:tuple(int(s[i:i+2],16) for i in (0,2,4))
im=Image.new('RGB',(W,H));px=im.load();d=ImageDraw.Draw(im)
sky=[hx(c) for c in ['14123a','1b1a4a','252560','323477','45488c','6660a0','8d78a8','c0929f','e6b08f']]
hor=250
for y in range(H):
    t=min(1,(y/hor))**1.5*(len(sky)-1)
    for x in range(W):
        i=int(t);f=t-i
        if i<len(sky)-1 and f*16>B[y%4][x%4]+.5:i+=1
        px[x,y]=sky[min(i,len(sky)-1)]
for _ in range(230):
    x,y=R.randrange(W),int(R.random()**1.5*170);c=R.choice(['fff6d6','b9c6ff','8f95d8','ffffff']);px[x,y]=hx(c)
    if R.random()<.12:
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            if 0<=x+a<W and 0<=y+b<H:px[x+a,y+b]=hx('8f95d8')
# 달
mx,my,mr=548,58,24
for y in range(my-34,my+35):
    for x in range(mx-34,mx+35):
        q=math.hypot(x-mx,y-my)
        if q<mr:
            c='fff1c4' if (x-mx)*.7+(y-my)*.7<9 else ('f1d493' if (x-mx)*.7+(y-my)*.7<17 or (x+y)%2 else 'd9b27c');px[x,y]=hx(c)
        elif q<33 and (33-q)*1.4>B[y%4][x%4]:px[x,y]=hx('55559a')
for cx,cy,r in((540,52,4),(553,66,5),(556,48,2),(541,68,2)):d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=hx('ecd092'))
# 구름
def cloud(x,y,w,c1,c2):
    for k in range(int(w/7)):
        a=x+k*7+R.randrange(-3,4);r=int(4+7*math.sin(math.pi*(k+.5)/(w/7))+R.randrange(0,3));d.ellipse([a-r,y-r,a+r,y+r],fill=hx(c1))
    for yy in range(y-16,y+16):
        for xx in range(x-16,x+w+16):
            if 0<=xx<W and 0<=yy<H and px[xx,yy]==hx(c1):
                if yy>y+2:px[xx,yy]=sky[4] if False else px[xx,yy]
                if yy>y-1 and (yy-y+2)*3>B[yy%4][xx%4]:px[xx,yy]=hx(c2)
cloud(60,96,120,'5c5a9c','45467f');cloud(330,72,84,'56559a','3f407c');cloud(420,140,130,'8c7bb0','6d659f');cloud(180,160,100,'8779ad','6a62a0')
# 산
def ridge(base,amp,seed,c,l,snow=None):
    r=random.Random(seed);ph=[r.random()*9 for _ in range(5)]
    hs=[int(base-amp*(.5*abs(math.sin(x/93+ph[0]))+.3*abs(math.sin(x/41+ph[1]))+.14*abs(math.sin(x/17+ph[2]))+.06*math.sin(x/5+ph[3]))) for x in range(W)]
    for x in range(W):
        s=hs[max(0,x-3)]-hs[min(W-1,x+3)]
        for y in range(hs[x],H):
            q=y-hs[x];px[x,y]=hx(l) if (s<0 and q<26 and (26-q)*.6>B[y%4][x%4]) or q==0 else hx(c)
    return hs
ridge(238,92,3,'4a4a86','6a639e');ridge(252,62,11,'35396f','4b4f88');h3=ridge(268,40,23,'25305a','37477a')
# 나무숲 띠
def tree(x,b,h,c,l,s='1a1f3a'):
    for i in range(h):
        w=int((i%9)/9*4+i/h*h*.26)+1;y=b-h+i
        for q in range(-w,w+1):
            if 0<=x+q<W and 0<=y<H:px[x+q,y]=hx(l if q<-w*.2 and (x+q+y)%2==0 else c)
    d.rectangle([x-1,b,x+1,b+4],fill=hx(s))
for i in range(120):
    x=R.randrange(W);tree(x,282+R.randrange(-4,6),R.randrange(12,26),'1f3a4e','2f5a5e')
# 땅
G=['24523f','2f6a47','3d8250','54994f']
hg=[int(284+6*math.sin(x/70)+3*math.sin(x/23)) for x in range(W)]
for x in range(W):
    for y in range(hg[x],H):
        t=max(0,2.6-(y-hg[x])/22);i=int(t);f=t-i
        if f*16>B[y%4][x%4]+.5:i+=1
        px[x,y]=hx(G[min(3,i)])
# 길
for y in range(292,H):
    cx=320+34*math.sin((y-292)/26);w=5+(y-292)*.55
    for x in range(int(cx-w),int(cx+w)):
        e=min(x-(cx-w),(cx+w)-x);px[x,y]=hx('b98f63' if e>3 or (x+y)%2 else '7d6a4b')
        if R.random()<.03:px[x,y]=hx('8e6a49')
# 집
def house(x,b,w,h,wall,ws,roof,rs,rl,fl=1):
    d.rectangle([x,b-h,x+w,b],fill=hx(wall));d.rectangle([x+w-4,b-h,x+w,b],fill=hx(ws));d.rectangle([x,b-h,x+w,b-h+2],fill=hx(ws))
    rh=int(w*.36)
    for i in range(rh):
        a=x-6+int(i*.95);e=x+w+6-int(i*.95);yy=b-h-i
        d.line([a,yy,e,yy],fill=hx(roof if (i%4) else rs));d.point([(a,yy),(a+1,yy)],fill=hx(rl))
    d.line([x-6,b-h+1,x+w+6,b-h+1],fill=hx('171a36'))
    for f in range(fl):
        for wx in range(x+6,x+w-12,15):
            yy=b-h+7+f*18
            if R.random()<.85 and not(f==fl-1 and abs(wx+4-(x+w/2))<13):
                d.rectangle([wx-1,yy-1,wx+8,yy+9],fill=hx('4a3140'));d.rectangle([wx,yy,wx+7,yy+8],fill=hx('ffd873'));d.rectangle([wx,yy+5,wx+7,yy+8],fill=hx('f5a94d'));d.line([wx+4,yy,wx+4,yy+8],fill=hx('8a5a3c'))
                for q in range(-3,12):
                    for z in range(-3,13):
                        if (q+z)%2==0 and not(-1<=q<=8 and -1<=z<=9) and R.random()<.04:px[wx+q,yy+z]=hx('d99a63')
    dx=x+w//2-4;d.rectangle([dx,b-13,dx+8,b],fill=hx('5b3a2e'));d.point((dx+6,b-6),fill=hx('ffd873'))
    d.line([x-3,b+1,x+w+3,b+1],fill=hx('1d4236'));d.line([x,b+2,x+w+6,b+2],fill=hx('1d4236'))
house(36,300,52,26,'c7a58d','9c7f78','a3463f','7f3338','d8715a');house(112,296,40,22,'b8b3b8','8d8aa0','3f5f92','31497a','6f92c4');house(470,298,58,30,'d6bd92','a98f74','35706a','28565a','5fa394');house(556,302,46,25,'c4a0a4','96788a','6b4a86','523a70','9a76b6')
# 학교
house(186,296,96,40,'dccdb0','ab9a8c','8b3f49','6d3140','c56a63',2);d.rectangle([224,232,244,256],fill=hx('dccdb0'));d.rectangle([241,232,244,256],fill=hx('ab9a8c'));d.polygon([(219,232),(234,215),(249,232)],fill=hx('6d3140'));d.polygon([(219,232),(234,215),(236,232)],fill=hx('a94f56'));d.ellipse([230,238,238,246],fill=hx('fff1c4'));d.line([234,242,234,239],fill=hx('2a2440'));d.line([234,242,236,242],fill=hx('2a2440'))
# 앞 나무
def oak(x,b,r):
    d.rectangle([x-2,b-r,x+2,b],fill=hx('4a3140'));d.line([x-2,b-r,x-2,b],fill=hx('6e4a48'))
    bl=[(R.uniform(-.7,.7)*r,R.uniform(-.45,.45)*r,R.uniform(.38,.6)*r) for _ in range(9)]
    for yy in range(int(b-r*2.9),b-r//2):
        for xx in range(x-2*r,x+2*r):
            for ax,ay,ar in bl:
                q=math.hypot(xx-x-ax,yy-(b-r*1.7)-ay)
                if q<ar and 0<=xx<W:
                    v=((x+ax-xx)+(b-r*1.7+ay-yy))/ar
                    c='1f5146' if v<-.3 else '2c6f4d'
                    if v>.25 and (v-.1)*16>B[yy%4][xx%4]:c='4b9756'
                    px[xx,yy]=hx(c)
    for q in range(-r,r+4):
        if q%2:px[max(0,min(W-1,x+q)),b+1]=hx('1d4236')
oak(16,322,19);oak(152,308,13);oak(420,306,15);oak(620,326,20);oak(448,300,10)
# 울타리, 꽃, 풀
for x in list(range(0,250,11))+list(range(400,W,11)):
    b=338+int(3*math.sin(x/50));d.rectangle([x,b-10,x+2,b],fill=hx('c9a36f'));d.point((x+2,b-9),fill=hx('8b6548'));d.line([x,b+1,x+3,b+1],fill=hx('1d4236'));d.line([x,b-7,x+11,b-7],fill=hx('a98258'));d.line([x,b-3,x+11,b-3],fill=hx('8b6548'))
for _ in range(420):
    x=R.randrange(2,W-2);y=R.randrange(300,H-2)
    if px[x,y][1]>px[x,y][0]+20:
        c=hx(R.choice(['4f9a55','67ad58','1f4c3b']));px[x,y]=px[x-1,y-1]=px[x+1,y-1]=c
for _ in range(90):
    x=R.randrange(2,W-2);y=R.randrange(340,H-2)
    if px[x,y][1]>px[x,y][0]+20:
        c=hx(R.choice(['ff9f7a','ffd873','f3f0ff','c79bf0']));px[x,y]=px[x+1,y]=px[x,y-1]=c;px[x,y+1]=hx('1f4c3b')
import os,sys
im.quantize(96,dither=0).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','css','bg-night.png'))
