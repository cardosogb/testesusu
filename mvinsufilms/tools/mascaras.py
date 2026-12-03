"""Gera as máscaras dos vidros a partir da foto (assets/carro.jpg -> assets/mask-*.png).

Vidro na foto é cinza (pouca saturação); a carroceria é azul saturada. Dentro de uma região folgada
desenhada à mão para cada vidro, os pixels pouco saturados viram máscara. O retrovisor é recortado.
Coordenadas no espaço da foto (1600x900).
"""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

here = pathlib.Path(__file__).resolve().parent.parent
img = np.asarray(Image.open(here / 'assets/carro.jpg').convert('RGB')).astype(float) / 255
mx, mn = img.max(2), img.min(2)
sat = (mx - mn) / (mx + 1e-6)
W, H = 1600, 900

def px(pts):  # pontos medidos na imagem de diagnóstico (escala 2, origem 560,90)
    return [(560 + x / 2, 90 + y / 2) for x, y in pts]

REGIONS = {
    'w': px([(328, 106), (1112, 70), (1106, 346), (28, 354)]),
    'f': px([(1166, 84), (1292, 88), (1362, 352), (1176, 356)]),
    'r': px([(1294, 92), (1306, 100), (1404, 136), (1480, 184), (1540, 234), (1572, 280), (1574, 312), (1562, 340), (1364, 352)]),
}
MIRROR = px([(1190, 258), (1262, 256), (1352, 264), (1408, 292), (1424, 340), (1424, 420), (1190, 420)])

def poly_mask(pts):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m) > 0

mirror = poly_mask(MIRROR)
boxes = {}
# fronteira entre dianteiro e traseiro: a linha da coluna B (os dois polígonos dividem por ela)
for k, pts in REGIONS.items():
    region = poly_mask(pts) & ~mirror
    m = region & (sat < 0.34)
    im = Image.fromarray((m * 255).astype('uint8'))
    im = im.filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
    bbox = im.getbbox()
    crop = im.crop(bbox)
    crop.save(here / f'assets/mask-{k}.png', optimize=True)
    boxes[k] = bbox
    print(k, bbox, (here / f'assets/mask-{k}.png').stat().st_size, 'bytes')

(here / 'assets/masks.json').write_text(__import__('json').dumps(boxes))
