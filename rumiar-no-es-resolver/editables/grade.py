import sys
from PIL import Image, ImageEnhance
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
w, h = im.size; s = 1600 / min(w, h)
if s < 1: im = im.resize((round(w*s), round(h*s)), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.55)
im = Image.blend(im, Image.new('RGB', im.size, (0xF2, 0xEF, 0xED)), 0.12)
im = ImageEnhance.Brightness(im).enhance(1.04)
im.save(dst, quality=90)
