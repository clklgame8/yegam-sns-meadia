"""Code-drawn pixel character of 김준성 (vocal coach). 96x120 canvas, layered rig."""
from PIL import Image, ImageDraw
import numpy as np

W, H = 96, 120
OUT = (38, 22, 22)
SK_L, SK, SK_D, SK_DD = (248, 206, 170), (236, 182, 144), (210, 146, 112), (178, 114, 88)
HA_D, HA, HA_L, HA_H = (30, 20, 20), (52, 34, 30), (78, 52, 42), (112, 76, 58)
DN_L, DN, DN_D, DN_DD, DN_S = (150, 186, 218), (112, 150, 190), (80, 112, 152), (58, 84, 120), (186, 210, 232)
TEE, TEE_D = (246, 244, 240), (212, 210, 210)
GO_L, GO, GO_D = (255, 226, 140), (226, 172, 64), (160, 110, 36)
BK, BK_L = (30, 28, 34), (64, 62, 70)
EYE_W, IRIS, MOUTH, TEETH, LIP = (250, 248, 244), (54, 32, 26), (104, 40, 42), (250, 246, 240), (214, 128, 110)

def layer():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); return im, ImageDraw.Draw(im)

def outline(im, col=OUT):
    a = np.array(im); al = a[:, :, 3] > 0
    n = np.zeros_like(al)
    n[1:, :] |= al[:-1, :]; n[:-1, :] |= al[1:, :]; n[:, 1:] |= al[:, :-1]; n[:, :-1] |= al[:, 1:]
    edge = n & ~al
    a[edge] = col + (255,)
    return Image.fromarray(a, 'RGBA')

def P(d, pts, c): d.polygon(pts, fill=c)
def R(d, x0, y0, x1, y1, c): d.rectangle((x0, y0, x1, y1), fill=c)
def px(d, x, y, c): d.point((x, y), fill=c)

# ---------- body ----------
def body():
    im, d = layer()
    # shirt silhouette
    P(d, [(10, 120), (12, 92), (16, 78), (26, 70), (38, 66), (58, 66), (70, 70), (80, 78), (84, 92), (86, 120)], DN)
    # shading: right side darker, left lighter
    P(d, [(64, 70), (70, 70), (80, 78), (84, 92), (86, 120), (70, 120), (68, 90)], DN_D)
    P(d, [(12, 92), (16, 78), (24, 72), (20, 92), (18, 120), (10, 120)], DN_L)
    # tee in the open front
    P(d, [(40, 66), (56, 66), (58, 120), (38, 120)], TEE)
    P(d, [(52, 70), (56, 66), (58, 120), (54, 120)], TEE_D)
    R(d, 41, 66, 55, 67, TEE_D)  # neckline
    # placket edges
    d.line([(38, 70), (36, 120)], fill=DN_DD); d.line([(58, 70), (60, 120)], fill=DN_DD)
    for y in (82, 96, 110): px(d, 35, y, DN_S); px(d, 35, y + 1, DN_DD)
    # collars (open, lighter)
    P(d, [(38, 65), (30, 68), (34, 80), (40, 72)], DN_L)
    P(d, [(58, 65), (66, 68), (62, 80), (56, 72)], DN)
    d.line([(30, 68), (34, 80)], fill=DN_DD); d.line([(66, 68), (62, 80)], fill=DN_DD)
    # chest pockets with flap + button
    for x0 in (20, 64):
        R(d, x0, 86, x0 + 11, 97, DN_D if x0 > 40 else DN)
        R(d, x0, 85, x0 + 11, 88, DN_L if x0 < 40 else DN)
        d.line([(x0, 89), (x0 + 11, 89)], fill=DN_DD)
        d.rectangle((x0, 85, x0 + 11, 97), outline=DN_DD)
        px(d, x0 + 5, 88, DN_S)
    # shoulder seams / stitching
    d.line([(26, 70), (18, 82)], fill=DN_S); d.line([(70, 70), (78, 82)], fill=DN_DD)
    return outline(im)

def neck():
    im, d = layer()
    R(d, 43, 58, 53, 68, SK)
    R(d, 43, 58, 53, 62, SK_D)
    R(d, 51, 62, 53, 68, SK_D)
    return outline(im)

def headphones_back():
    im, d = layer()
    d.arc((30, 56, 66, 78), 200, 340, fill=BK, width=3)   # band around back of neck
    return im

def headphones_front():
    im, d = layer()
    for (x0, flip) in ((27, False), (60, True)):
        # cup
        d.ellipse((x0, 62, x0 + 10, 76), fill=GO)
        d.ellipse((x0 + 2, 64, x0 + 8, 74), fill=GO_D if flip else GO_L)
        d.ellipse((x0 + 3, 65, x0 + 7, 73), fill=GO)
        # black cushion facing neck
        if flip: R(d, x0 - 1, 64, x0 + 1, 74, BK)
        else: R(d, x0 + 9, 64, x0 + 11, 74, BK)
        px(d, x0 + 4, 66, GO_L)
    return outline(im)

# ---------- head ----------
FACE = [(31, 28), (65, 28), (66, 40), (64, 48), (60, 55), (54, 60), (48, 62), (42, 60), (36, 55), (32, 48), (30, 40)]
def head():
    im, d = layer()
    for x0 in (26, 65):
        d.ellipse((x0, 38, x0 + 5, 51), fill=SK)
        d.line([(x0 + 2, 41), (x0 + 2, 48)], fill=SK_D)
    P(d, FACE, SK)
    P(d, [(60, 30), (65, 28), (66, 40), (64, 48), (60, 55), (54, 60), (52, 60), (58, 52), (61, 44), (61, 34)], SK_D)
    P(d, [(33, 30), (38, 30), (36, 44), (34, 48), (32, 48), (30, 40)], SK_L)
    return outline(im)

def hair():
    im, d = layer()
    d.ellipse((25, 3, 71, 46), fill=HA)
    a = np.array(im); a[29:, 31:66] = 0
    im = Image.fromarray(a, 'RGBA'); d = ImageDraw.Draw(im)
    P(d, [(25, 22), (31, 24), (31, 42), (28, 45), (25, 34)], HA)
    P(d, [(71, 22), (65, 24), (65, 42), (68, 45), (71, 34)], HA_D)
    tips = [(31, 33), (34, 36), (37, 33), (40, 36), (43, 34), (46, 36), (49, 33), (52, 36), (55, 34), (58, 36), (61, 33), (64, 35), (66, 31)]
    P(d, [(30, 20)] + tips + [(67, 20)], HA)
    for x in range(32, 66, 4): d.line([(x, 12), (x + 1, 31)], fill=HA_D)
    for x in range(34, 62, 6): d.line([(x, 8), (x + 2, 17)], fill=HA_L)
    d.line([(36, 6), (50, 3)], fill=HA_H); d.line([(38, 7), (46, 5)], fill=HA_H)
    P(d, [(62, 6), (71, 20), (71, 32), (66, 22)], HA_D)
    return outline(im)

def eyes(state=0):
    """0 open, 1 half, 2 closed"""
    im, d = layer()
    for cx in (40, 56):
        if state == 0:
            R(d, cx - 2, 41, cx + 2, 43, EYE_W); px(d, cx - 3, 42, EYE_W); px(d, cx + 3, 42, EYE_W)
            R(d, cx - 1, 41, cx + 1, 43, IRIS)
            px(d, cx, 41, EYE_W)
            d.line([(cx - 2, 40), (cx + 2, 40)], fill=OUT)
            px(d, cx - 3, 41, OUT); px(d, cx + 3, 41, OUT); px(d, cx - 4, 42, OUT); px(d, cx + 4, 42, OUT)
            d.line([(cx - 2, 44), (cx + 2, 44)], fill=SK_D)
        elif state == 1:
            R(d, cx - 3, 42, cx + 3, 43, EYE_W); R(d, cx - 1, 42, cx + 1, 43, IRIS)
            d.line([(cx - 3, 41), (cx + 3, 41)], fill=OUT)
            px(d, cx - 4, 42, OUT); px(d, cx + 4, 42, OUT)
            d.line([(cx - 2, 44), (cx + 2, 44)], fill=SK_D)
        else:
            d.line([(cx - 3, 43), (cx + 3, 43)], fill=OUT)
            px(d, cx - 4, 42, OUT); px(d, cx + 4, 42, OUT)
    for (x0, x1) in ((37, 43), (53, 59)):
        d.line([(x0, 37), (x1, 37)], fill=HA_D); px(d, x0 - 1, 38, HA_D) if x0 < 48 else px(d, x1 + 1, 38, HA_D)
    return im

def nose_mouth(mouth=0):
    im, d = layer()
    d.line([(49, 45), (50, 50)], fill=SK_D); d.line([(46, 51), (50, 51)], fill=SK_D); px(d, 46, 51, SK_DD); px(d, 50, 51, SK_DD)
    if mouth == 0:
        d.line([(45, 55), (51, 55)], fill=SK_DD); px(d, 44, 54, SK_DD); px(d, 52, 54, SK_DD)
        d.line([(46, 57), (50, 57)], fill=SK_D)
    elif mouth == 1:
        R(d, 45, 55, 51, 56, MOUTH); d.line([(46, 55), (50, 55)], fill=TEETH)
        px(d, 44, 54, SK_DD); px(d, 52, 54, SK_DD); d.line([(46, 58), (50, 58)], fill=LIP)
    else:
        R(d, 45, 55, 51, 58, MOUTH); d.line([(45, 55), (51, 55)], fill=TEETH)
        R(d, 46, 57, 50, 58, (150, 70, 70))
        px(d, 44, 54, SK_DD); px(d, 52, 54, SK_DD); d.line([(46, 59), (50, 59)], fill=LIP)
    return im

# ---------- arms ----------
def mic_arm():
    """viewer-left hand holding a gold vintage mic in front of chest"""
    im, d = layer()
    # forearm sleeve rising from bottom-left
    P(d, [(16, 120), (14, 106), (24, 96), (32, 96), (30, 108), (26, 120)], DN)
    P(d, [(24, 96), (32, 96), (30, 108), (27, 104)], DN_D)
    # mic handle
    R(d, 33, 78, 36, 104, BK); d.line([(34, 78), (34, 104)], fill=BK_L)
    d.line([(35, 104), (36, 120)], fill=BK)  # cable
    # mic head (vintage capsule)
    d.rounded_rectangle((28, 62, 41, 79), radius=4, fill=GO)
    for y in range(64, 78, 2): d.line([(30, y), (39, y)], fill=GO_D)
    d.line([(30, 63), (30, 77)], fill=GO_L)
    R(d, 31, 79, 38, 81, GO_D)
    # hand gripping
    d.rounded_rectangle((29, 88, 40, 99), radius=3, fill=SK)
    for y in (90, 93, 96): d.line([(31, y), (39, y)], fill=SK_D)
    R(d, 38, 88, 40, 99, SK_D)
    return outline(im)

GEST = {
    0: dict(hand=(76, 80), tilt=0),
    1: dict(hand=(77, 75), tilt=1),
    2: dict(hand=(75, 85), tilt=-1),
}
HAND = [
"..o.o.o.o...",
".oSoSoSoSo..",
".oSoSoSoSo..",
".oSoSoSoSo..",
".oSSSSSSSDo.",
"ooSSSSSSSDo.",
"oSoSSSSSSDo.",
"oSSoSSSSSDo.",
".oSSSSSSSDo.",
"..oSSSSSSDo.",
"...oSSSSDo..",
]
def gesture_arm(pose=0):
    im, d = layer()
    hx, hy = GEST[pose]['hand']
    P(d, [(78, 120), (92, 112), (hx + 10, hy + 14), (hx + 2, hy + 14)], DN)
    P(d, [(hx + 10, hy + 14), (92, 112), (90, 119)], DN_D)
    R(d, hx + 2, hy + 11, hx + 10, hy + 14, DN_S)
    im = outline(im); d = ImageDraw.Draw(im)
    cmap = {'o': OUT, 'S': SK, 'D': SK_D}
    for j, row in enumerate(HAND):
        for i, ch in enumerate(row):
            if ch in cmap: px(d, hx + i, hy + j, cmap[ch])
    return im

def compose(eye=0, mouth=0, pose=0, head_dy=0, body_dy=0):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    def put(l, dy=0): im.alpha_composite(l, (0, dy))
    put(headphones_back(), body_dy)
    put(body(), body_dy)
    put(neck(), body_dy)
    put(headphones_front(), body_dy)
    h = head(); h.alpha_composite(eyes(eye)); h.alpha_composite(nose_mouth(mouth)); h.alpha_composite(hair())
    put(h, body_dy + head_dy)
    put(mic_arm(), body_dy)
    put(gesture_arm(pose), body_dy)
    return im

if __name__ == '__main__':
    import sys
    sheet = Image.new('RGBA', (W * 4 + 30, H), (28, 26, 30, 255))
    for i, k in enumerate([dict(), dict(mouth=2, pose=1), dict(eye=2, mouth=1, pose=2), dict(eye=1)]):
        sheet.alpha_composite(compose(**k), (i * (W + 10), 0))
    sheet.resize((sheet.width * 4, sheet.height * 4), Image.NEAREST).save('/tmp/hand_sheet.png')
    compose().resize((W * 6, H * 6), Image.NEAREST).save('/tmp/hand_big.png')
