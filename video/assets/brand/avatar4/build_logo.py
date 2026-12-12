# Векторный логотип KAINAP: молекула — точная геометрия (подогнана к оригиналу, IoU 0.956),
# K — многоугольник, P с каплей — контур potrace. Координаты в системе оригинала 640×640.
import json, math
# P: ножка 351–405, чаша — полуэллипс (центр 463,278; rx 86, ry 95); капля: круг r36.5 в (449.5,300), остриё (449.5,235)
P_OUT = 'M351 183 H463 A86 95 0 0 1 463 373 H405 V455 H351 Z'
DROP = ('M449.5 235 C459.5 246 486 270 486 300 A36.5 36.5 0 0 1 413 300 '
        'C413 270 439.5 246 449.5 235 Z')
P = P_OUT + ' ' + DROP
K = 'M242 183 L315 183 L268 295 L331 455 L242 455 Z'
MOL = dict(cx=150, cy=303, R=59, w=12.5, ar=17.6,
           atoms=[[150, 198.2], [151.4, 407.6], [194.3, 441.2]])
BOX = [92, 180, 549, 459]  # x0 y0 x1 y1 исходного логотипа
open('logo.js', 'w').write('window.LOGO=' + json.dumps(dict(K=K, P=P, P_OUT=P_OUT, DROP=DROP, MOL=MOL, BOX=BOX)) + ';\n')

def mol_svg(w, ar, color):
    m = MOL; pts = [(m['cx'] + m['R'] * math.cos(math.radians(-90 + 60 * i)),
                     m['cy'] + m['R'] * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
    a = m['atoms']
    hexa = ' '.join('%.2f,%.2f' % p for p in pts)
    lines = [(pts[0], a[0]), (pts[3], a[1]), (a[1], a[2])]
    s = f'<g fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round">'
    s += f'<polygon points="{hexa}"/>'
    s += ''.join(f'<line x1="{p[0]:.2f}" y1="{p[1]:.2f}" x2="{q[0]:.2f}" y2="{q[1]:.2f}"/>' for p, q in lines)
    s += '</g>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{ar}" fill="{color}"/>' for x, y in a)
    return s

def logo_svg(color, bg=None, w=12.5, ar=17.6):
    x0, y0, x1, y1 = BOX; pad = 8
    vb = f'{x0-pad} {y0-pad} {x1-x0+2*pad} {y1-y0+2*pad}'
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">'
    if bg: s += f'<rect x="{x0-pad}" y="{y0-pad}" width="{x1-x0+2*pad}" height="{y1-y0+2*pad}" fill="{bg}"/>'
    s += mol_svg(w, ar, color) + f'<path d="{K}" fill="{color}"/><path d="{P}" fill="{color}" fill-rule="evenodd"/></svg>'
    return s

open('kainap_logo.svg', 'w').write(logo_svg('#3A3CF4'))
open('kainap_logo_white.svg', 'w').write(logo_svg('#FFFFFF'))
open('kainap_logo_small_sizes.svg', 'w').write(logo_svg('#3A3CF4', w=15, ar=19))
print('ok')
