from PIL import Image, ImageDraw
import random
random.seed(7)
W,H=480,270
im=Image.new('RGB',(W,H),(22,20,19)); d=ImageDraw.Draw(im)
# back wall gradient
for y in range(H):
    t=y/H
    d.line((0,y,W,y),fill=(int(26+8*t),int(23+6*t),int(21+5*t)))
# acoustic foam panels (left & right walls)
def foam(x0,y0,cols,rows,s=10):
    for r in range(rows):
        for c in range(cols):
            x=x0+c*s; y=y0+r*s
            base=(40,36,33) if (r+c)%2 else (34,31,29)
            d.rectangle((x,y,x+s-1,y+s-1),fill=base)
            # wedge shading
            if (r+c)%2: d.line((x,y,x+s-1,y),fill=(52,47,42)); d.line((x,y,x,y+s-1),fill=(48,43,39))
            else: d.line((x,y+s-1,x+s-1,y+s-1),fill=(24,22,20)); d.line((x+s-1,y,x+s-1,y+s-1),fill=(26,24,22))
foam(10,20,9,12)
foam(380,20,9,12)
# frames around foam
for x0,x1 in ((8,101),(378,471)):
    d.rectangle((x0,18,x1,141),outline=(70,52,28))
# control room window in middle
d.rectangle((140,30,340,120),fill=(14,16,20),outline=(80,60,30))
d.rectangle((142,32,338,118),outline=(40,34,26))
for i in range(0,200,14):
    d.line((150+i,34,150+i-30,116),fill=(24,28,34))
# window reflections
d.line((300,36,280,114),fill=(40,46,56)); d.line((306,36,286,114),fill=(32,38,46))
# hanging warm lamp glow
glow=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(glow)
for r,a in ((110,10),(80,16),(55,24),(35,34)):
    g.ellipse((60-r,70-r,60+r,70+r),fill=(a,int(a*0.7),int(a*0.3)))
    g.ellipse((420-r,70-r,420+r,70+r),fill=(a,int(a*0.7),int(a*0.3)))
from PIL import ImageChops
im=ImageChops.add(im,glow); d=ImageDraw.Draw(im)
# wall lamps
for x in (60,420):
    d.rectangle((x-6,62,x+6,70),fill=(214,160,60)); d.rectangle((x-4,64,x+4,68),fill=(250,214,130))
    d.line((x,52,x,62),fill=(90,70,40))
# floor
d.rectangle((0,200,W,H),fill=(30,26,24))
for x in range(0,W,24): d.line((x,200,x-30,H),fill=(36,31,28))
d.line((0,200,W,200),fill=(60,48,32))
# desk with console
d.rectangle((110,150,370,165),fill=(48,40,34)); d.rectangle((110,165,370,200),fill=(36,30,26))
d.line((110,150,370,150),fill=(90,72,48))
# console faders/knobs
d.polygon([(130,150),(350,150),(340,136),(140,136)],fill=(28,28,30))
for i in range(24):
    x=146+i*8
    d.point((x,140),fill=(214,160,60)); d.point((x+2,140),fill=(160,60,50) if i%5==0 else (90,90,96))
    d.line((x,143,x,148),fill=(60,60,66)); d.rectangle((x-1,144+(i*3)%4,x+1,145+(i*3)%4),fill=(200,200,205))
# LED meters
for i in range(10):
    c=(80,200,120) if i<6 else ((230,190,60) if i<8 else (220,70,60))
    d.rectangle((232+i*3,128,233+i*3,132),fill=c)
# monitors
for x in (118,330):
    d.rectangle((x,104,x+32,148),fill=(18,18,20),outline=(60,50,40))
    d.ellipse((x+8,112,x+24,128),fill=(40,40,44),outline=(214,160,60))
    d.ellipse((x+13,117,x+19,123),fill=(20,20,22))
    d.ellipse((x+12,132,x+20,140),fill=(36,36,40))
# screen on desk
d.rectangle((200,96,280,128),fill=(16,18,22),outline=(70,60,50))
# waveform on screen
import math
for x in range(204,277):
    a=int(10*abs(math.sin(x/4))*abs(math.sin(x/17)))+1
    d.line((x,112-a,x,112+a),fill=(214,160,60))
d.rectangle((236,128,244,134),fill=(50,44,38))
# plant / gold record frame on wall
d.rectangle((110,40,128,62),outline=(214,160,60)); d.ellipse((113,43,125,59),fill=(200,150,50)); d.point((119,51),fill=(30,26,22))
d.rectangle((352,40,370,62),outline=(214,160,60)); d.ellipse((355,43,367,59),fill=(200,150,50)); d.point((361,51),fill=(30,26,22))
# dust/noise for texture
px=im.load()
for _ in range(1500):
    x=random.randrange(W); y=random.randrange(H)
    r,g,b=px[x,y]; k=random.choice((-4,4))
    px[x,y]=(max(0,r+k),max(0,g+k),max(0,b+k))
im.save('studio_bg_480.png')
im.resize((W*4,H*4),Image.NEAREST).save('녹음실_배경_도트.png')
