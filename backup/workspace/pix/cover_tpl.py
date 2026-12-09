from PIL import Image, ImageDraw, ImageFont
import math
F='/home/claude/pix/fontdl/package/dist/'
fB=ImageFont.truetype(F+'Galmuri11-Bold.ttf',11); fB22=ImageFont.truetype(F+'Galmuri11-Bold.ttf',22)
f9=ImageFont.truetype(F+'Galmuri9.ttf',10)
GOLD=(214,160,60,255); GOLD2=(150,104,34,255); CH=(26,24,24,255); CH2=(44,40,38,255); CREAM=(240,228,200,255)
bust=Image.open('bust_cutout.png')
def frame(d,x0,y0,x1,y1):
    d.rectangle((x0-3,y0-3,x1+3,y1+3),outline=GOLD2)
    d.rectangle((x0-2,y0-2,x1+2,y1+2),outline=GOLD)
    for cx,cy in ((x0-3,y0-3),(x1-1,y0-3),(x0-3,y1-1),(x1-1,y1-1)):
        d.rectangle((cx,cy,cx+4,cy+4),fill=GOLD)
def wave(d,x,y,w,h,seed=0):
    for i in range(0,w,2):
        a=int(h*abs(math.sin((i+seed)/5))*abs(math.sin((i+seed)/23)))+1
        d.line((x+i,y-a,x+i,y+a),fill=GOLD)
def bg_fill(im):
    d=ImageDraw.Draw(im)
    W,H=im.size
    d.rectangle((0,0,W,H),fill=CH)
    for y in range(0,H,6):
        for x in range((y//6)%2*3,W,6): d.point((x,y),fill=CH2)
    return d
def text(d,xy,s,f,fill,anchor='la'):
    x,y=xy
    d.text((x+1,y+1),s,font=f,fill=(0,0,0,255),anchor=anchor); d.text((x,y),s,font=f,fill=fill,anchor=anchor)

# ---- 16:9 overlay (YouTube) 480x270 ----
def make169(title,artist,out):
    W,H=480,270; im=Image.new('RGBA',(W,H)); d=bg_fill(im); d.fontmode='1'
    vx0,vy0,vx1,vy1=16,16,384,223  # video window ~16:9 (368x207)
    frame(d,vx0,vy0,vx1,vy1)
    d.rectangle((vx0,vy0,vx1,vy1),fill=(0,0,0,0))
    # COVER tag
    d.rectangle((vx0+6,vy0+6,vx0+48,vy0+20),fill=GOLD); text(d,(vx0+27,vy0+8),'COVER',fB,CH,'ma')
    # right panel
    text(d,(432,24),'VOCAL',f9,GOLD,'ma'); text(d,(432,36),'NOTE',f9,GOLD,'ma')
    b=bust.resize((bust.width*45//100,bust.height*45//100),Image.NEAREST).transpose(Image.FLIP_LEFT_RIGHT)
    im.alpha_composite(b,(W-b.width,232-b.height)); d=ImageDraw.Draw(im); d.fontmode='1'
    # bottom bar
    d.rectangle((0,232,W,H),fill=(18,17,17,255)); d.line((0,232,W,232),fill=GOLD2)
    text(d,(16,238),title,fB22,CREAM); text(d,(16+d.textlength(title,font=fB22)+8,248),artist,fB,GOLD)
    text(d,(W-12,240),'보컬 트레이너 김준성',f9,CREAM,'ra'); text(d,(W-12,254),'@yegam2020',f9,GOLD,'ra')
    wave(d,392,120,80,8,3)
    im.resize((W*4,H*4),Image.NEAREST).save(out)
    return (vx0*4,vy0*4,vx1*4,vy1*4)

# ---- 9:16 overlay (Reels/Shorts) 270x480 ----
def make916(title,artist,out):
    W,H=270,480; im=Image.new('RGBA',(W,H)); d=bg_fill(im); d.fontmode='1'
    d.rectangle((0,0,W,52),fill=(18,17,17,255)); d.line((0,52,W,52),fill=GOLD2)
    d.rectangle((10,8,52,22),fill=GOLD); text(d,(31,10),'COVER',fB,CH,'ma')
    text(d,(60,7),title,fB22,CREAM); text(d,(60,33),artist,fB,GOLD)
    vx0,vy0,vx1,vy1=8,62,262,380   # 254x318 (4:5)
    frame(d,vx0,vy0,vx1,vy1); d.rectangle((vx0,vy0,vx1,vy1),fill=(0,0,0,0))
    b=bust.resize((bust.width*42//100,bust.height*42//100),Image.NEAREST)
    im.alpha_composite(b,(0,H-b.height)); d=ImageDraw.Draw(im); d.fontmode='1'
    wave(d,b.width+8,402,W-b.width-20,6,9)
    text(d,(W-10,418),'프로듀서의 귀로 다시 부른 커버',f9,GOLD,'ra')
    text(d,(W-10,438),'보컬 트레이너 김준성',fB,CREAM,'ra'); text(d,(W-10,456),'@yegam2020',f9,GOLD,'ra')
    im.resize((W*4,H*4),Image.NEAREST).save(out)
    return (vx0*4,vy0*4,vx1*4,vy1*4)

# ---- thumbnail 320x180 ----
def thumb(title,artist,out):
    W,H=320,180; im=Image.new('RGBA',(W,H)); d=bg_fill(im); d.fontmode='1'
    frame(d,6,6,W-7,H-7)
    d.rectangle((14,14,56,28),fill=GOLD); text(d,(35,16),'COVER',fB,CH,'ma')
    text(d,(16,48),title,fB22,CREAM); text(d,(16,76),artist,fB,GOLD)
    wave(d,16,120,150,10,5)
    text(d,(16,146),'보컬 트레이너 김준성',f9,CREAM)
    b=bust.resize((bust.width*56//100,bust.height*56//100),Image.NEAREST).transpose(Image.FLIP_LEFT_RIGHT)
    im.alpha_composite(b,(W-b.width-7,H-b.height-7))
    im.resize((W*4,H*4),Image.NEAREST).convert('RGB').save(out)

import sys
r1=make169('곡 제목','원곡 아티스트','cover_tpl/커버틀_가로_16x9.png')
r2=make916('곡 제목','원곡 아티스트','cover_tpl/커버틀_세로_9x16.png')
thumb('곡 제목','원곡 아티스트','cover_tpl/커버_썸네일_예시.png')
print(r1,r2)
