"""도트툰 캐러셀 #1 (고퀄 버전): 1080x1350 native, big pixel fonts, Gemini pixel-art illustrations."""
import sys, math, os
sys.path.insert(0, '/home/claude/pix/char_code')
from PIL import Image, ImageDraw, ImageFont
import rig

F = '/home/claude/pix/fontdl/package/dist/'
B = lambda s: ImageFont.truetype(F + 'Galmuri11-Bold.ttf', s)
W, H = 1080, 1350
INK = (24, 20, 26); BG = (36, 46, 60); CARD = (26, 32, 44); CREAM = (250, 242, 224); GOLD = (240, 184, 72)
TEAL = (110, 210, 196); PINK = (240, 150, 150); RED = (240, 112, 96); PAPER = (250, 246, 236)
A = '/home/claude/pix/toon/assets/'
SP = {k: Image.open(A + k + '.png') for k in ('syringe', 'folds_open', 'folds_closed', 'folds_long', 'folds_short', 'head', 'ingredients', 'burnt')}
CFG = {'T': 9, 'series': '보컬 RPG · 도트툰'}

def sh(d, xy, s, f, fill, anchor='la'):
    d.text((xy[0] + 3, xy[1] + 3), s, font=f, fill=(0, 0, 0), anchor=anchor); d.text(xy, s, font=f, fill=fill, anchor=anchor)

def base(n, title=None):
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im); d.fontmode = '1'
    d.rectangle((20, 20, W - 20, H - 20), fill=BG)
    for y in range(20, H - 20, 12):
        for x in range(20 + (y // 12) % 2 * 6, W - 20, 24): d.point((x, y), fill=(44, 56, 72))
    d.rectangle((20, 20, W - 20, H - 20), outline=CREAM, width=4)
    sh(d, (50, 46), CFG['series'], B(33), GOLD)
    sh(d, (W - 50, 46), f"{n}/{CFG['T']}", B(33), CREAM, 'ra')
    if title: sh(d, (W // 2, 112), title, B(55), CREAM, 'ma')
    return im, d

def put(im, key, box, keep=True):
    sp = SP[key]; x0, y0, x1, y1 = box
    s = min((x1 - x0) / sp.width, (y1 - y0) / sp.height)
    r = sp.resize((int(sp.width * s), int(sp.height * s)), Image.LANCZOS)
    im.paste(r, (x0 + (x1 - x0 - r.width) // 2, y0 + (y1 - y0 - r.height) // 2), r)
    d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def char(im, eye=0, mouth=0, hand=0, x=0, scale=3, bottom=H - 20):
    ch = rig.frame(eye, mouth, hand); ch = ch.resize((ch.width * scale, ch.height * scale), Image.NEAREST)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); layer.paste(ch, (x, bottom - ch.height + 12), ch)
    layer = layer.crop((20, 20, W - 20, H - 20)); im.paste(layer, (20, 20), layer)
    d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def face(im, xy, mouth=0, scale=3):
    fc = rig.frame(0, mouth, 0).crop((45, 15, 135, 115)); fc = fc.resize((fc.width * scale, fc.height * scale), Image.NEAREST)
    im.paste(fc, xy, fc); d = ImageDraw.Draw(im); d.fontmode = '1'; return d

def card(d, box, col=CREAM, fill=CARD):
    d.rounded_rectangle(box, radius=18, fill=fill, outline=col, width=4)

def lines(d, x, y, rows, size=44, gap=62, anchor='ma'):
    for i, r in enumerate(rows):
        col = CREAM
        if r.startswith('!'): col, r = GOLD, r[1:]
        elif r.startswith('~'): col, r = TEAL, r[1:]
        elif r.startswith('^'): col, r = PINK, r[1:]
        sh(d, (x, y + i * gap), r, B(size), col, anchor)

def bubble(d, box, rows, tail):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=20, fill=PAPER, outline=INK, width=5)
    tx, ty = tail; d.polygon([(tx - 18, y1 - 3), (tx + 18, y1 - 3), (tx + 4, ty)], fill=PAPER, outline=INK)
    d.line([(tx - 15, y1 - 3), (tx + 15, y1 - 3)], fill=PAPER, width=6)
    y = (y0 + y1) // 2 - 31 * len(rows) + 8
    for i, r in enumerate(rows):
        col = INK
        if r.startswith('!'): col, r = (196, 120, 20), r[1:]
        d.text(((x0 + x1) // 2, y + i * 62), r, font=B(44), fill=col, anchor='ma')

def arrow(d, x0, y0, x1, y1, col=CREAM, w=10):
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1 + 10 * math.cos(a), y1 + 10 * math.sin(a)), (x1 - 30 * math.cos(a - 0.5), y1 - 30 * math.sin(a - 0.5)), (x1 - 30 * math.cos(a + 0.5), y1 - 30 * math.sin(a + 0.5))], fill=col)

def chip(d, x, y, label, col, w=180):
    d.rounded_rectangle((x, y, x + w, y + 70), radius=12, fill=col, outline=INK, width=4)
    d.text((x + w // 2, y + 13), label, font=B(44), fill=INK, anchor='ma')


def gauge(d, x, y, w, h, frac, cl, cr, ll='', lr=''):
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, fill=(18, 22, 30), outline=CREAM, width=4)
    m = x + 6 + int((w - 12) * frac)
    if m > x + 6: d.rectangle((x + 6, y + 6, m, y + h - 6), fill=cl)
    if m < x + w - 6: d.rectangle((m, y + 6, x + w - 6, y + h - 6), fill=cr)
    for k in range(x + 6, x + w - 6, 12): d.line([(k, y + 6), (k, y + 9)], fill=(255, 255, 255))
    if ll: sh(d, (x, y + h + 12), ll, B(33), cl)
    if lr: sh(d, (x + w, y + h + 12), lr, B(33), cr, 'ra')

def save(S, name):
    out = f'/home/claude/pix/toon/out/{name}'; os.makedirs(out, exist_ok=True)
    for i, s in enumerate(S, 1): s.save(f'{out}/{i:02d}.png')
    n = len(S); cols = 5
    sheet = Image.new('RGB', (216 * cols, 270 * ((n + cols - 1) // cols)), INK)
    for i, s in enumerate(S): sheet.paste(s.resize((216, 270)), ((i % cols) * 216, (i // cols) * 270))
    sheet.save(f'/tmp/{name}_sheet.png'); return out
