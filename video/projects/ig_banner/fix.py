# Убирает «рамки» (плоские тёмные полосы сверху/снизу и смазанные края) у баннера-триптиха.
import cv2, numpy as np
from PIL import Image
names = ['1_left', '2_center', '3_right']
P = np.concatenate([np.asarray(Image.open(f'src/{n}.png').convert('RGB')) for n in names], 1).astype(np.float32)
H, W = P.shape[:2]
Y0, Y1 = 400, 1450          # «чистая» часть кадра
# 1) фон без человека (для нижнего продолжения): маска героя, инпейнт в малом масштабе
pm = np.zeros((H, W), np.uint8)
cv2.ellipse(pm, (1560, 860), (230, 300), 0, 0, 360, 255, -1)                       # голова
cv2.rectangle(pm, (1020, 1060), (2100, H), 255, -1)                                 # плечи/торс
cv2.rectangle(pm, (1290, 900), (1840, 1100), 255, -1)
pm_hero = pm.copy()
# всё, что не «ткань/небо»: красные плашки, белый текст, голуби, логотип, линии
r, g, bl_ = P[..., 0], P[..., 1], P[..., 2]
fg = (((r - g) > 35) & (r > 110)) | (P.min(axis=2) > 165)
fg = fg.astype(np.uint8) * 255
fg = cv2.dilate(fg, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
pm = np.maximum(pm, fg)
k = 4
small = cv2.resize(P, (W // k, H // k), interpolation=cv2.INTER_AREA).astype(np.uint8)
ms = cv2.resize(pm, (W // k, H // k), interpolation=cv2.INTER_NEAREST)
# плоские полосы тоже «дыры» — чтобы инпейнт брал только содержательную часть
ms[:Y0 // k + 2] = 255; ms[Y1 // k - 2:] = 255
B = cv2.inpaint(small, ms, 15, cv2.INPAINT_TELEA)
cv2.imwrite('/tmp/claude-0/-home-user-ff/f3b9f30f-5c03-5786-ba41-ce517c89fdc3/scratchpad/bg.jpg', cv2.cvtColor(B, cv2.COLOR_RGB2BGR))
B = cv2.resize(B, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)
Bc = P.copy(); Bc[pm > 0] = B[pm > 0]                                                # фон без героя (полный размер)
Bc = cv2.GaussianBlur(Bc, (0, 0), 6)
# 2) продолжение вверх и вниз — зеркалом от краёв чистой зоны, с нарастающим размытием
F = np.zeros_like(P)
def mirror_rows(y_edge, ys):
    src = np.clip(2 * y_edge - ys, Y0 + 2, Y1 - 2)
    return src
ys_top = np.arange(0, Y0 + 160); ys_bot = np.arange(Y1 - 200, H)
top = Bc[mirror_rows(Y0, ys_top)]; bot = Bc[mirror_rows(Y1, ys_bot)]
def graded_blur(img, d_from_edge):   # чем дальше от края — тем сильнее размытие
    out = img.copy()
    for s, lo in [(10, 0), (22, 80), (40, 220), (60, 380)]:
        bl = cv2.GaussianBlur(img, (0, 0), s)
        m = np.clip((d_from_edge - lo) / 140, 0, 1)[:, None, None]
        out = out * (1 - m) + bl * m
    return out
top = graded_blur(top, np.clip(Y0 - ys_top, 0, None).astype(np.float32))
bot = graded_blur(bot, np.clip(ys_bot - Y1, 0, None).astype(np.float32))
# под героем: убрать швы инпейнта (сильное горизонтальное размытие) и затемнить — портретный «вылет» в глубину
bh = cv2.GaussianBlur(bot, (0, 0), sigmaX=70, sigmaY=10)
xx = np.arange(W, dtype=np.float32)
wx = np.exp(-((xx - 1560) / 620) ** 2)[None, :, None]
bot = bot * (1 - wx) + bh * wx
F[ys_top] = top; F[ys_bot] = bot
Y_, X_ = np.mgrid[0:H, 0:W].astype(np.float32)
sh = np.exp(-(((X_ - 1560) / 900) ** 2 + ((Y_ - 1760) / 330) ** 2))[..., None]
F = F * (1 - 0.42 * sh) + np.array([14, 20, 52], np.float32) * 0.42 * sh
# лёгкое затемнение к самому верху/низу (глубина), не в ноль
navy = np.array([22, 32, 78], np.float32)
yy = np.arange(H, dtype=np.float32)
dk = np.clip(np.maximum((Y0 - yy) / Y0, (yy - Y1) / (H - Y1)), 0, 1) ** 1.3 * 0.55
F = F * (1 - dk[:, None, None]) + navy * dk[:, None, None]
# 3) сшивка: оригинал внутри, мягкие переходы на краях
a = np.ones(H, np.float32)
a = np.minimum(a, np.clip((yy - (Y0 - 30)) / 150, 0, 1))     # сверху 370→520
a = np.minimum(a, np.clip(((Y1 + 10) - yy) / 170, 0, 1))      # снизу 1290→1460
a = a ** 1.2
A = np.repeat(a[:, None], W, 1)
# герой снизу растворяется чуть ниже, чтобы не обрезать плечи
hero = cv2.GaussianBlur(pm_hero.astype(np.float32) / 255, (0, 0), 25)
ah = np.clip((1545 - yy) / 140, 0, 1)[:, None]
A = np.maximum(A, hero * ah)
A = A[..., None]
out = P * A + F * (1 - A)
# лёгкое зерно, чтобы заливка не была «пластиковой»
rng = np.random.default_rng(1); out += rng.normal(0, 1.6, out.shape) * (1 - A)
out = np.clip(out, 0, 255).astype(np.uint8)
Image.fromarray(out).save('banner_full_fixed.png')
for i, n in enumerate(names):
    Image.fromarray(out[:, i * 1080:(i + 1) * 1080]).save(f'{i+1}_{n.split("_")[1]}_fixed.png', optimize=True)
Image.fromarray(out).resize((1620, 960), Image.LANCZOS).save('/tmp/claude-0/-home-user-ff/f3b9f30f-5c03-5786-ba41-ce517c89fdc3/scratchpad/fix_s.png')
print('ok')
