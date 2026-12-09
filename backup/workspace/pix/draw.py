from PIL import Image, ImageDraw
W,H=64,80
BG=(26,24,22,255)
OUT=(12,10,10,255)
C={'ch':(52,50,48),'ch2':(74,70,66),'ch3':(98,92,84),'gold':(214,160,60),'gold2':(242,198,96),'gold3':(150,104,34),
   'cream':(236,222,190),'cream2':(200,182,150),'white':(250,246,236),'blk':(20,18,18),'red':(170,60,50),'brown':(120,80,50),'brown2':(160,112,70)}
def c(k): return C[k]+(255,)
def outline(im):
    px=im.load(); w,h=im.size; o=im.copy(); op=o.load()
    for y in range(h):
        for x in range(w):
            if px[x,y][3]==0:
                for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
                    nx,ny=x+dx,y+dy
                    if 0<=nx<w and 0<=ny<h and px[nx,ny][3]>0:
                        op[x,y]=OUT;break
    return o
def finish(im,name,title):
    im=outline(im)
    bg=Image.new('RGBA',(W,H),BG)
    d=ImageDraw.Draw(bg)
    for i in range(0,W,2): d.point((i,H-6),fill=c('gold3'))
    bg.alpha_composite(im)
    big=bg.resize((W*8,H*8),Image.NEAREST)
    big.save(name)

# ---------- B: owl mascot ----------
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# body
d.ellipse((16,30,48,72),fill=c('ch2'))
d.ellipse((22,40,42,70),fill=c('cream2'))
for y in range(44,68,4):
    for x in range(24,41,4): d.point((x+(y//4)%2*2,y),fill=c('brown2'))
# wings
d.ellipse((12,40,22,64),fill=c('ch'))
d.ellipse((42,40,52,64),fill=c('ch'))
# head
d.ellipse((14,10,50,42),fill=c('ch2'))
d.ellipse((18,14,46,40),fill=c('ch3'))
# ear tufts
d.polygon([(17,16),(14,4),(23,12)],fill=c('ch2'))
d.polygon([(47,16),(50,4),(41,12)],fill=c('ch2'))
# headphone band
d.arc((12,6,52,40),200,340,fill=c('gold'),width=2)
d.rectangle((10,20,16,32),fill=c('gold')); d.rectangle((11,22,13,30),fill=c('gold2'))
d.rectangle((48,20,54,32),fill=c('gold')); d.rectangle((51,22,53,30),fill=c('gold3'))
# eyes
for ex in (25,39):
    d.ellipse((ex-6,20,ex+6,32),fill=c('cream'))
    d.ellipse((ex-4,22,ex+4,30),fill=c('gold'))
    d.ellipse((ex-2,24,ex+2,28),fill=c('blk'))
    d.point((ex-1,24),fill=c('white')); d.point((ex,24),fill=c('white'))
# beak
d.polygon([(30,30),(34,30),(32,35)],fill=c('gold2'))
# feet
for fx in (26,36):
    d.rectangle((fx-2,70,fx+2,73),fill=c('gold'))
# mic in wing
d.rectangle((50,46,52,62),fill=c('ch3'))
d.ellipse((46,36,56,48),fill=c('gold')); 
for yy in range(38,47,2): d.line((48,yy,54,yy),fill=c('gold3'))
d.ellipse((47,37,50,40),fill=c('gold2'))
finish(im,'B_owl.png','')

# ---------- C: sound knight ----------
im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
# cape
d.polygon([(18,26),(46,26),(52,74),(12,74)],fill=c('red'))
d.polygon([(20,30),(24,30),(18,74),(14,74)],fill=(130,44,38,255))
# legs
d.rectangle((24,58,30,74),fill=c('ch3')); d.rectangle((34,58,40,74),fill=c('ch3'))
d.rectangle((23,70,31,75),fill=c('ch')); d.rectangle((33,70,41,75),fill=c('ch'))
# torso armor
d.rectangle((21,30,43,58),fill=c('ch2'))
d.rectangle((23,32,41,44),fill=c('ch3'))
d.line((32,32,32,56),fill=c('gold'))
d.rectangle((21,52,43,55),fill=c('gold3'))
# soundwave emblem
pts=[(25,40),(27,38),(29,42),(31,36),(33,44),(35,37),(37,41),(39,39)]
d.line(pts,fill=c('gold2'))
# pauldrons
d.ellipse((15,27,25,36),fill=c('gold')); d.ellipse((39,27,49,36),fill=c('gold'))
# arm holding spear
d.rectangle((44,34,48,48),fill=c('ch3')); d.rectangle((43,46,49,50),fill=c('ch'))
# helmet
d.ellipse((20,6,44,30),fill=c('ch3'))
d.rectangle((24,15,40,22),fill=c('blk'))
d.line((25,18,39,18),fill=c('gold2'))
d.rectangle((31,8,33,15),fill=c('gold'))
# headphone earcups on helmet
d.ellipse((15,12,23,26),fill=c('gold')); d.ellipse((17,15,21,23),fill=c('gold3'))
d.ellipse((41,12,49,26),fill=c('gold')); d.ellipse((43,15,47,23),fill=c('gold3'))
d.arc((16,1,48,30),200,340,fill=c('gold'),width=2)
# mic-stand spear
d.line((54,14,54,76),fill=c('ch3'),width=2)
d.line((50,76,58,76),fill=c('ch3'),width=1)
d.ellipse((50,2,59,15),fill=c('gold')); 
for yy in range(4,14,2): d.line((52,yy,57,yy),fill=c('gold3'))
d.ellipse((51,3,54,6),fill=c('gold2'))
d.rectangle((49,15,60,17),fill=c('gold3'))
finish(im,'C_knight.png','')
