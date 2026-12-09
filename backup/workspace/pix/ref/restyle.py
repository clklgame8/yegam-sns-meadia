"""레퍼런스(한나랩 캐러셀) 느낌으로 레이아웃 변경: 위=그림, 아래=검은 띠+왼쪽 정렬 큰 문장, 페이지 표시.
사용: python3 restyle.py mat|app|pas"""
import sys, runpy, os
sys.path.insert(0, '/home/claude/pix/sig'); sys.path.insert(0, '/home/claude/pix/alt')
import kit
from PIL import Image, ImageDraw
W, H = 1080, 1920
CUR = {}
def cap(d, l1, l2=None, c2=(255, 214, 120), size=104, y=230): CUR['h'] = (l1, l2, c2)
def nofooter(d): pass
_enc = kit.encode
GRAD = Image.linear_gradient('L').resize((W, 260))

def fit(d, text, size, maxw):
    while size > 50 and d.textlength(text, font=kit.DH(size)) > maxw: size -= 2
    return kit.DH(size)

def wrap(fn, idx, n):
    def g(lt, fi, T):
        CUR.clear(); im = fn(lt, fi, T)
        if 'h' not in CUR: return im          # 개념 카드, 기억해 두세요 장면은 그대로
        l1, l2, c2 = CUR['h']
        src = im.convert('RGB'); bg = src.crop((0, 0, W, 10)).resize((W, H))
        vis = src.crop((0, 400, W, H)).resize((int(W * 0.78), int(1520 * 0.78)), Image.LANCZOS)
        out = src.crop((0, 0, W, 400)).resize((W, H)) if False else Image.new('RGB', (W, H), src.getpixel((5, 5)))
        out.paste(vis, ((W - vis.width) // 2, 90))
        band = Image.new('RGB', (W, H - 1180), (12, 14, 18)); out.paste((12, 14, 18), (0, 1180 + 260, W, H))
        out.paste(Image.new('RGB', (W, 260), (12, 14, 18)), (0, 1180), GRAD)
        d = ImageDraw.Draw(out)
        d.text((W - 60, 50), f'{idx + 1:02d} / {n:02d}', font=kit.DH(40), fill=(150, 158, 170), anchor='ra')
        y = 1440 if l2 else 1500
        d.text((72, y), l1, font=fit(d, l1, 96, W - 144), fill=(246, 247, 249))
        if l2: d.text((72, y + 122), l2, font=fit(d, l2, 104, W - 144), fill=c2)
        d.text((72, 1790), '@yegam2020', font=kit.DH(36), fill=(120, 128, 140))
        for k in range(n):
            x = W // 2 - (n - 1) * 15 + k * 30
            d.ellipse((x - 7, 1800 - 7, x + 7, 1800 + 7), fill=(240, 240, 240) if k == idx else (90, 96, 108))
        return out
    return g

def enc(out, scenes, total, wav):
    n = len(scenes); new = []
    for i, (dur, fn) in enumerate(scenes):
        fn.__globals__['headline'] = cap; fn.__globals__['footer'] = nofooter
        new.append((dur, wrap(fn, i, n)))
    out = out.replace('새디자인', '레퍼런스스타일'); os.makedirs(os.path.dirname(out), exist_ok=True)
    return _enc(out, new, total, wav)
kit.encode = enc
key = sys.argv[1]
if key == 'pas':
    sys.argv = ['passaggio_v2.py']; runpy.run_path('/home/claude/pix/sig/passaggio_v2.py', run_name='__main__')
else:
    sys.argv = ['redesign.py', key]; runpy.run_path('/home/claude/pix/sig/redesign.py', run_name='__main__')
