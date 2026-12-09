from PIL import Image, ImageDraw, ImageFont
import math
W,H=270,480; FPS=12
F='/home/claude/pix/fontdl/package/dist/'
def font(s): return ImageFont.truetype(F+'Galmuri11-Bold.ttf',s)
fT=font(22); fM=font(11); fS=ImageFont.truetype(F+'Galmuri9.ttf',10)
GOLD=(214,160,60); DIM=(110,84,40); CREAM=(240,228,200); BG=(18,17,20); GREY=(120,116,112)
syl=list('조금씩다가가는마음')
env=[0.35,0.45,0.6,0.8,1.0,0.9,0.7,0.5,0.32]
bust=Image.open('bust_cutout.png'); bs=bust.resize((bust.width*45//100,bust.height*45//100),Image.NEAREST)
def tc(d,y,s,f,fill):
    w=d.textlength(s,font=f); d.text(((W-w)//2+1,y+1),s,font=f,fill=(0,0,0)); d.text(((W-w)//2,y),s,font=f,fill=fill)
def row(d,y0,vols,cur,active):
    n=len(syl); x=14; xs=[]
    sizes=[int(11+16*v) for v in vols]
    total=sum(d.textlength(c,font=font(s)) for c,s in zip(syl,sizes))+ (n-1)*3
    x=(W-34-total)//2+6
    for i,(c,s) in enumerate(zip(syl,sizes)):
        f=font(s); w=d.textlength(c,font=f)
        col=GOLD if (active and i<=cur) else GREY
        if i==cur and active: col=CREAM
        d.text((x,y0+30-s),c,font=f,fill=col)
        xs.append((x,w)); x+=w+3
    return xs
def wave(d,y,vols,t,active,cur):
    n=len(vols)
    for i in range(0,W-40,2):
        p=i/(W-40); k=min(n-1,int(p*n))
        v=vols[k]
        a=int(2+16*v*abs(math.sin(i*0.9+t*8)))
        c=GOLD if (active and k<=cur) else DIM
        d.line((16+i,y-a,16+i,y+a),fill=c)
def fader(d,x,y0,h,v):
    d.rectangle((x-1,y0,x+1,y0+h),fill=(60,58,60))
    for k in range(0,h+1,8): d.line((x-5,y0+k,x-3,y0+k),fill=(80,78,80))
    py=y0+int(h*(1-v))
    d.rectangle((x-6,py-3,x+6,py+3),fill=(200,200,205)); d.line((x-6,py,x+6,py),fill=GOLD)
total=FPS*12
for i in range(total):
    t=i/FPS
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im); d.fontmode='1'
    tc(d,22,'한 소절 안에서도',fT,CREAM); tc(d,50,'볼륨은 움직여요',fT,GOLD)
    # progress: cycle through syllables every 4s, twice per section timing
    ph=(t%4)/4; cur=min(len(syl)-1,int(ph*len(syl)))
    showA = t<4 or t>=8; showB = t>=4
    # A: flat
    d.text((14,92),'A. 볼륨이 일정할 때',font=fM,fill=CREAM if showA else GREY)
    flat=[0.55]*len(syl)
    row(d,104,flat,cur,showA and t<4 or t>=8)
    wave(d,158,flat,t,showA and t<4 or t>=8,cur)
    fader(d,W-16,100,64,0.55)
    d.text((14,176),'→ 맞게 불렀는데 밋밋해요',font=fS,fill=GREY)
    # B: dynamic
    yb=208
    d.text((14,yb),'B. 볼륨이 움직일 때',font=fM,fill=CREAM if showB else GREY)
    activeB = (4<=t<8) or t>=8
    row(d,yb+16,env,cur,activeB)
    wave(d,yb+72,env,t,activeB,cur)
    fader(d,W-16,yb+12,64,env[cur] if activeB else 0.55)
    d.text((14,yb+90),'→ 같은 음인데 숨을 쉬어요',font=fS,fill=GOLD if activeB else GREY)
    # bottom caption box
    d.rectangle((16,330,W-16,372),fill=(30,28,32),outline=(90,70,40))
    if t<8:
        tc(d,338,'최대 볼륨은 남겨두고',fM,GOLD); tc(d,354,'커졌다 작아지는 길을 만들어요',fS,CREAM)
    else:
        tc(d,338,'크게, 작게. 그게 연주예요',fM,GOLD); tc(d,354,'다음 편: 어디서 키우고 줄일까?',fS,CREAM)
    im.paste(bs,(0,H-bs.height),bs)
    d.text((W-112,H-30),'보컬 트레이너 김준성',font=fS,fill=CREAM)
    d.text((W-80,H-16),'@yegam2020',font=fS,fill=GOLD)
    im.resize((W*4,H*4),Image.NEAREST).save(f'frames2/f{i:04d}.png')
print('ok')
