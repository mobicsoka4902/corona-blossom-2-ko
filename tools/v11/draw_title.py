# Vol.2 타이틀 부제 "저 너머에서 온 진실" 그림 (vol.2 배지는 원본 중국어 부제 그림에서 그대로)
# python -X utf8 tools/v11/draw_title.py <원본 sub_title_cn png> <출력 png> [글자]
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
COLOR = (68, 76, 176)
def render(text, size=(231, 24), x0=40, font='C:/Windows/Fonts/malgunbd.ttf', fs=16, pitch=20, y=18):
    f = ImageFont.truetype(font, fs)
    m = Image.new('L', (size[0] * 4, size[1] * 4), 0); d = ImageDraw.Draw(m)
    F = ImageFont.truetype(font, fs * 4)
    x = x0 * 4
    for ch in text:
        if ch != ' ': d.text((x, y * 4), ch, font=F, fill=255, anchor='ls')
        x += pitch * 4 if ch != ' ' else pitch * 4 * 0.35
    m = m.resize(size, Image.LANCZOS)
    out = np.zeros((size[1], size[0], 4), np.uint8); out[..., :3] = COLOR; out[..., 3] = np.array(m)
    return Image.fromarray(out, 'RGBA')
def make(src, text='저 너머에서 온 진실', **kw):
    b = Image.open(src).convert('RGBA'); A = np.array(b)
    t = render(text, b.size, **kw); T = np.array(t)
    T[:, :34] = A[:, :34]  # vol.2 배지
    return Image.fromarray(T, 'RGBA')
if __name__ == '__main__':
    make(sys.argv[1], *(sys.argv[3:4])).save(sys.argv[2])


