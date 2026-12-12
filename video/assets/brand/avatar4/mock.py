# Подставляет аватарку в настоящий скрин профиля (src/profile_now.png):
# круг аватарки на скрине: центр (176.5, 508.5), радиус 129.
from PIL import Image, ImageDraw
import sys
CX, CY, R = 176.5, 508.5, 129.4
SS = 4
def put(av_path, out):
    base = Image.open('src/profile_now.png').convert('RGB')
    d = round(2 * R)
    av = Image.open(av_path).convert('RGB').resize((d, d), Image.LANCZOS)
    m = Image.new('L', (d * SS, d * SS), 0)
    ImageDraw.Draw(m).ellipse((0, 0, d * SS - 1, d * SS - 1), fill=255)
    m = m.resize((d, d), Image.LANCZOS)
    base.paste(av, (round(CX - R), round(CY - R)), m)
    base.save(out)
for v in sys.argv[1:]:
    put(f'kainap_avatar_{v}.png', f'mock_profile_{v}.png'); print(v)
# текущая аватарка с экрана — для сравнения в мелких размерах
b = Image.open('src/profile_now.png').convert('RGB')
b.crop((round(CX - 128), round(CY - 128), round(CX + 128), round(CY + 128))).save('src/avatar_now_from_screenshot.png')
