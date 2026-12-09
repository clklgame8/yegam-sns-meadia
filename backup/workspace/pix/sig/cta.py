"""마지막 '카카오톡 채널 검색' 안내 화면 — 릴스(1080x1920) / 카드뉴스(1080x1440, 1080x1350) 공용."""
import sys
sys.path.insert(0, '/home/claude/pix/alt')
from kit import DH, character, ease_back
from PIL import Image, ImageDraw, ImageFont

KAKAO = (254, 229, 0)
WHITE, GRAY, YEL = (246, 247, 249), (170, 178, 190), (255, 214, 120)


def BHS(n):
    return ImageFont.truetype('/home/claude/fonts2/gf/ofl/blackhansans/BlackHanSans-Regular.ttf', n)


def draw_cta(im, top, t=9.0, char=True):
    """im 위에 top(y)부터 안내 블록을 그림. t는 등장 애니메이션 시간(초)."""
    W = im.width
    d = ImageDraw.Draw(im)
    if t > 0.0:
        lab = '대치동 1:1 보컬 레슨'
        tw = d.textlength(lab, font=DH(46))
        d.rounded_rectangle((W // 2 - tw / 2 - 30, top, W // 2 + tw / 2 + 30, top + 74), radius=37, outline=YEL, width=4)
        d.text((W // 2, top + 37), lab, font=DH(46), fill=YEL, anchor='mm')
    if t > 0.15:
        d.text((W // 2, top + 130), '내 목소리, 어디서', font=DH(86), fill=WHITE, anchor='ma')
        d.text((W // 2, top + 232), '막히는지 궁금하다면', font=DH(86), fill=WHITE, anchor='ma')
    if t > 0.35:
        d.text((W // 2, top + 372), '카카오톡 채널에서 검색해 주세요', font=DH(46), fill=GRAY, anchor='ma')
        s = ease_back(min(1.0, (t - 0.35) / 0.3))
        bw, bh = int(860 * s), int(150 * s)
        if bw > 20:
            x0, y0 = (W - bw) // 2, top + 450 + (150 - bh) // 2
            d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=int(40 * s), fill=KAKAO)
            if s > 0.9:
                # 돋보기 아이콘
                cx, cy, r = x0 + 95, y0 + bh // 2 - 8, 30
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(30, 30, 30), width=10)
                d.line((cx + 20, cy + 20, cx + 52, cy + 52), fill=(30, 30, 30), width=12)
                d.text((x0 + 175, y0 + bh // 2), '예감스튜디오', font=BHS(92), fill=(24, 24, 24), anchor='lm')
    if t > 0.7:
        d.text((W // 2, top + 650), "채널 추가 후 '레슨 문의'를 보내 주세요", font=DH(52), fill=WHITE, anchor='ma')
        d.text((W // 2, top + 740), '현역 프로듀서, 녹음 디렉터 보컬 트레이너 김준성', font=DH(40), fill=GRAY, anchor='ma')
        d.text((W // 2, top + 800), '인스타 DM으로도 문의 가능해요  @yegam2020', font=DH(40), fill=GRAY, anchor='ma')
    return im


def cta_scene(bg):
    """릴스용 장면 함수 (lt, fi, T) → 이미지"""
    def f(lt, fi, T):
        im = bg.copy().convert('RGB')
        draw_cta(im, 420, lt)
        ch, bob = character(fi, T, False, 3)
        im.paste(ch, ((im.width - ch.width) // 2, im.height - ch.height + 120 + bob), ch)
        return im
    return f
