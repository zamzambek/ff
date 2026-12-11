# Нарезка широкой картинки (обычно 1536×1024 из ChatGPT) на 3 обложки Reels 1080×1920 без рамок и растяжения.
# python3 slice.py banner.png  → banner_1.png, banner_2.png, banner_3.png (+ превью сетки)
import sys
from PIL import Image, ImageFilter
src = sys.argv[1]; base = src.rsplit('.', 1)[0]
im = Image.open(src).convert('RGB')
W, H = 3240, 1920
k = max(W / im.width, H / im.height)                       # «cover»: закрыть кадр целиком
im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=2))
x0, y0 = (im.width - W) // 2, (im.height - H) // 2
im = im.crop((x0, y0, x0 + W, y0 + H))
grid = Image.new('RGB', (3 * 360 + 8, 480), (0, 0, 0))
for i in range(3):
    t = im.crop((i * 1080, 0, (i + 1) * 1080, 1920)); t.save(f'{base}_{i+1}.png')
    grid.paste(t.crop((0, 240, 1080, 1680)).resize((360, 480)), (i * 364, 0))
grid.save(f'{base}_grid_preview.png')
print('ok', k)
