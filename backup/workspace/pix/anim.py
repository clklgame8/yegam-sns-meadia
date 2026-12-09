from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=270,480; FPS=12
F='/home/claude/pix/fontdl/package/dist/'
fT=ImageFont.truetype(F+'Galmuri11-Bold.ttf',22)
fM=ImageFont.truetype(F+'Galmuri11-Bold.ttf',11)
fS=ImageFont.truetype(F+'Galmuri9.ttf',10)
GOLD=(214,160,60); CREAM=(240,228,200); BG=(18,17,20)
bust=Image.open('bust_cutout.png')
bs=bust.resize((bust.width*2//3,bust.height*2//3),Image.NEAREST)
def text_c(d,y,s,f,fill,shadow=True):
    w=d.textlength(s,font=f); x=(W-w)//2
    if shadow: d.text((x+1,y+1),s,font=f,fill=(0,0,0))
    d.text((x,y),s,font=f,fill=fill)
def folds(d,cx,cy,open_,vib=0.0):
    d.ellipse((cx-70,cy-62,cx+70,cy+66),fill=(120,46,52))
    d.ellipse((cx-60,cy-54,cx+60,cy+58),fill=(150,62,68))
    d.ellipse((cx-50,cy-46,cx+50,cy+50),fill=(176,84,86))
    ax,ay=cx,cy-40; L=82
    half=0.02+0.30*open_
    by=ay+L*math.cos(half)
    lx=ax-math.sin(half)*L; rx=ax+math.sin(half)*L
    # vibration opens the middle/back slightly (elliptical gap)
    if vib>0:
        pts_l=[];pts_r=[]
        for k in range(0,21):
            f=k/20; y=ay+(by-ay)*f; x0=ax+(lx-ax)*f; x1=ax+(rx-ax)*f
            g=vib*math.sin(math.pi*f)
            pts_l.append((x0-g,y)); pts_r.append((x1+g,y))
        d.polygon(pts_l+pts_r[::-1],fill=(14,8,12))
        edges=(pts_l,pts_r)
    else:
        d.polygon([(ax,ay),(lx,by),(rx,by)],fill=(14,8,12))
        edges=([(ax,ay),(lx,by)],[(ax,ay),(rx,by)])
    # false vocal folds (outer, reddish)
    d.line([(ax-14,ay+6),(lx-22,by)],fill=(196,104,104),width=5)
    d.line([(ax+14,ay+6),(rx+22,by)],fill=(196,104,104),width=5)
    # true vocal folds: pale bands just outside the glottis edges
    for pts,sgn in ((edges[0],-1),(edges[1],1)):
        off=[(x+sgn*5,y) for x,y in pts]
        d.line(off,fill=(232,212,204),width=8)
        d.line(pts,fill=(252,242,236),width=1)
    d.ellipse((lx-22,by-4,lx+4,by+20),fill=(196,110,108)); d.ellipse((rx-4,by-4,rx+22,by+20),fill=(196,110,108))
def waves(d,cx,cy,t):
    for k in range(3):
        r=((t*40+k*22)%66)+8
        c=tuple(int(v*(1-r/80)) for v in GOLD)
        d.arc((cx-r,cy-r,cx+r,cy+r),200,340,fill=c)
def bg(d):
    d.rectangle((0,0,W,H),fill=BG)
    for y in range(0,H,4):
        if y%8==0: d.point((y*7%W,y),fill=(36,34,38))
frames=[]
total=FPS*14
for i in range(total):
    t=i/FPS
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); d.fontmode="1"; bg(d)
    text_c(d,30,'성대는 어떻게',fT,CREAM); text_c(d,58,'소리를 낼까?',fT,GOLD)
    cx,cy=W//2,215
    if t<3:
        o=1.0; lab='숨 쉴 때: 활짝 열림'; sub='공기가 그냥 지나가요'
        o=0.85+0.15*math.sin(t*2)
        folds(d,cx,cy,o)
    elif t<5:
        p=(t-3)/2; o=max(0,1-p*1.2); lab='소리 내기 직전: 닫힘'; sub='양쪽 성대가 가운데로 모여요'
        folds(d,cx,cy,o)
    elif t<10:
        vib=3.0*abs(math.sin(t*math.pi*6)); lab='닫힌 채 빠르게 떨림 = 소리'; sub='1초에 수백 번 열렸다 닫혀요'
        folds(d,cx,cy,0.0,vib); waves(d,cx,cy-60,t)
    else:
        vib=3.0*abs(math.sin(t*math.pi*6)); folds(d,cx,cy,0.0,vib); waves(d,cx,cy-60,t)
        lab='이게 발성, 노래의 "재료"예요'; sub='이 재료로 연주하는 법은 다음 편에서'
    d.rectangle((20,300,W-20,346),fill=(30,28,32),outline=(90,70,40))
    text_c(d,309,lab,fM,GOLD,False); text_c(d,327,sub,fS,CREAM,False)
    # front/back labels
    d.text((cx-10,cy-74),'앞',font=fS,fill=(150,140,130)); d.text((cx-10,cy+70),'뒤',font=fS,fill=(150,140,130))
    # character bottom-left
    im.paste(bs,(0,H-bs.height),bs)
    d.text((W-112,H-30),'보컬 트레이너 김준성',font=fS,fill=CREAM)
    d.text((W-80,H-16),'@yegam2020',font=fS,fill=GOLD)
    im.resize((W*4,H*4),Image.NEAREST).save(f'frames/f{i:04d}.png')
print('done',total)
