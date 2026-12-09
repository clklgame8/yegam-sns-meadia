import sys; sys.path.insert(0,'/home/claude/pix/lesson'); sys.path.insert(0,'/home/claude/pix/char_code')
from attack_common import front, back
from PIL import Image, ImageDraw, ImageFont
import rig
F='/home/claude/pix/fontdl/package/dist/Galmuri11-Bold.ttf'
W,H=1280,720; NAVY=(36,46,60); GOLD=(240,184,72); TEAL=(110,210,196); CREAM=(250,242,224)
im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im); d.fontmode='1'
for y in range(0,H,12):
    for x in range((y//12)%2*6,W,24): d.point((x,y),fill=(44,56,72))
def sh(xy,s,sz,c): f=ImageFont.truetype(F,sz); d.text((xy[0]+8,xy[1]+8),s,font=f,fill=(0,0,0)); d.text(xy,s,font=f,fill=c)
sh((60,60),'커지는',132,CREAM); sh((60,210),'자리',132,GOLD)
def bars(x,yb,w,h,env,col):
    n=24; bw=w//n
    for i in range(n):
        v=max(0.05,env(i/(n-1))); hh=int(h*v)
        d.rectangle((x+i*bw,yb-hh,x+i*bw+bw-6,yb),fill=col)
        d.line((x+i*bw,yb-hh,x+i*bw+bw-6,yb-hh),fill=tuple(min(255,c+40) for c in col),width=3)
bars(60,640,300,230,front,GOLD); bars(400,640,300,230,back,TEAL)
d.rectangle((50,648,710,656),fill=CREAM)
ch=rig.frame(0,0,0); ch=ch.resize((ch.width*3,ch.height*3),Image.NEAREST)
im.paste(ch,(W-ch.width-10,H-ch.height+30),ch)
im.save('/home/claude/out/어택타이밍/유튜브_썸네일_1280x720.png'); im.resize((320,180)).save('/tmp/thumb_small.png')
