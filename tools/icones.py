# Gera os ícones do app (PWA) em docs/icones/. Rodar: python tools/icones.py
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
S = 1024
SAIDA = os.path.join(os.path.dirname(__file__), '..', 'docs', 'icones')
os.makedirs(SAIDA, exist_ok=True)

def fundo():
    im = Image.new('RGB', (S, S))
    px = im.load()
    for y in range(S):
        for x in range(S):
            d = (((x - S * .3) ** 2 + (y - S * .25) ** 2) ** .5) / (S * 1.1)
            d = min(d, 1)
            a, b = (92, 48, 190), (26, 13, 61)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * d) for i in range(3))
    return im

def ficha(im, cx, cy, w, h, topo, base, sombra, letra, cor_letra, ang=0):
    camada = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    r = int(w * .2)
    # sombra difusa
    sb = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(sb).rounded_rectangle((cx - w / 2, cy - h / 2 + h * .12, cx + w / 2, cy + h / 2 + h * .16), r, fill=(0, 0, 0, 120))
    camada.alpha_composite(sb.filter(ImageFilter.GaussianBlur(w * .08)))
    d.rounded_rectangle((cx - w / 2, cy - h / 2 + h * .08, cx + w / 2, cy + h / 2 + h * .08), r, fill=sombra)
    # degradê vertical da ficha
    g = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    y0, y1 = int(cy - h / 2), int(cy + h / 2)
    for y in range(y0, y1):
        t = (y - y0) / (y1 - y0)
        gd.line((0, y, S, y), fill=tuple(int(topo[i] + (base[i] - topo[i]) * t) for i in range(3)) + (255,))
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).rounded_rectangle((cx - w / 2, y0, cx + w / 2, y1), r, fill=255)
    camada.paste(g, (0, 0), m)
    f = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', int(h * .78))
    d.text((cx, cy + h * .02), letra, font=f, fill=cor_letra, anchor='mm')
    if ang: camada = camada.rotate(ang, resample=Image.BICUBIC, center=(cx, cy))
    im.alpha_composite(camada)

def gerar():
    im = fundo().convert('RGBA')
    # duas fichas de fundo (letras) + ficha "?" na frente, tudo dentro da zona segura (80%)
    ficha(im, S * .33, S * .44, S * .27, S * .31, (255, 255, 255), (228, 220, 255), (164, 147, 230, 255), 'A', (42, 20, 94), 10)
    ficha(im, S * .67, S * .44, S * .27, S * .31, (255, 122, 192), (255, 61, 150), (181, 31, 102, 255), 'S', (255, 255, 255), -10)
    ficha(im, S * .5, S * .55, S * .36, S * .41, (255, 230, 128), (255, 194, 26), (192, 138, 0, 255), '?', (107, 59, 0), 0)
    return im.convert('RGB')

im = gerar()
for n in (512, 192, 180, 96):
    im.resize((n, n), Image.LANCZOS).save(os.path.join(SAIDA, f'icone-{n}.png'), optimize=True)
print('ok')
