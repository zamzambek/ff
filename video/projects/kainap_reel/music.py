# Минималистичная электронная музыка для ролика KAINAP (синтез, без сторонних сэмплов).
# 120 BPM, A-минор → C-мажор. Развитие по сценам:
#   0–4  пэд + «пинг»   | 4–9 мягкий кик + саб | 9–15 хэты + арпеджио
#   15–26 полный грув    | 26–35 пик (клэп, яркий фильтр) | 35–42 брейкдаун (без ударных)
#   42+  финальный аккорд, затухание
import numpy as np, wave, sys
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
TOTAL = float(sys.argv[1]) if len(sys.argv) > 1 else 48.5
N = int(TOTAL * SR)
BEAT = 0.5
rng = np.random.default_rng(3)
# сценическое время → реальное (после растяжения под голос)
import json, os
_W = json.load(open('build/timings.json')).get('warp') if os.path.exists('build/timings.json') else None
def W(x):
    if not _W: return x
    A, B = _W['scene'], _W['real']
    for k in range(len(A) - 1):
        if x <= A[k + 1]: return B[k] + (x - A[k]) * (B[k + 1] - B[k]) / (A[k + 1] - A[k])
    return B[-1]
def WB(x): return round(W(x) / 0.5) * 0.5        # на сетку долей

def t_arr(n): return np.arange(n) / SR
def env_adsr(n, a, d, s, r, hold=None):
    a, d, r = int(a*SR), int(d*SR), int(r*SR); hold = n - a - d - r if hold is None else int(hold*SR)
    hold = max(0, hold)
    e = np.concatenate([np.linspace(0, 1, max(a,1)), np.linspace(1, s, max(d,1)), np.full(hold, s), np.linspace(s, 0, max(r,1))])
    return np.pad(e, (0, max(0, n - len(e))))[:n]
def lp(x, fc, order=2): return sosfilt(butter(order, fc, 'low', fs=SR, output='sos'), x)
def hp(x, fc, order=2): return sosfilt(butter(order, fc, 'high', fs=SR, output='sos'), x)
def bl_saw(f, n, harm=24, detune=0.0):
    t = t_arr(n); y = np.zeros(n)
    for k in range(1, harm + 1):
        if f * k > SR / 2.2: break
        y += np.sin(2*np.pi*f*k*t*(1+detune) + rng.uniform(0, 6.28)) / k
    return y * 0.55
def midi(m): return 440 * 2 ** ((m - 69) / 12)

L = np.zeros(N); R = np.zeros(N)
def add(buf, x, t0, g=1.0):
    i = int(t0 * SR); j = min(N, i + len(x))
    if i < N and j > i: buf[i:j] += x[:j-i] * g
def addst(x, t0, g=1.0, pan=0.0):
    add(L, x, t0, g * (1 - max(0, pan))); add(R, x, t0, g * (1 + min(0, pan)))

# ---- гармония: по 2 такта (4 c) ----
CH = [[57, 60, 64, 71], [53, 57, 60, 64], [48, 55, 60, 64], [55, 59, 62, 67]]   # Am9 · Fmaj7 · C · G
ROOT = [45, 41, 48, 43]
def chord_at(t): return int(t // 4) % 4

# ---- пэд: детюн-пилы, фильтр открывается по сценам ----
def cutoff(t):
    pts = [(0, 500), (W(4), 900), (W(9), 1400), (W(15), 1900), (W(26), 2600), (W(35), 1100), (W(42), 2200), (TOTAL, 900)]
    for (a, fa), (b, fb) in zip(pts, pts[1:]):
        if a <= t <= b: return fa + (fb - fa) * (t - a) / (b - a)
    return 900
for k in range(int(np.ceil(TOTAL / 4))):
    t0 = k * 4; n = int(4.4 * SR); c = CH[k % 4]
    seg = np.zeros(n)
    for m in c:
        seg += bl_saw(midi(m), n, 18, 0.0025) + bl_saw(midi(m), n, 18, -0.0031)
    seg = lp(seg, cutoff(t0 + 2)) * env_adsr(n, 0.6, 0.3, 0.85, 0.7)
    g = 0.05 if t0 < 4 else 0.06
    if WB(35) <= t0 < WB(42): g = 0.07
    addst(seg, t0, g, pan=-0.15); addst(np.roll(seg, 900), t0, g, pan=0.15)

# ---- сайдчейн от кика ----
kick_times = [b * BEAT for b in range(int(TOTAL / BEAT)) if (WB(4) <= b * BEAT < WB(35)) or (WB(42) <= b * BEAT < WB(42) + 4)]
duck = np.ones(N)
for kt in kick_times:
    i = int(kt * SR); n = int(0.32 * SR); j = min(N, i + n)
    duck[i:j] = np.minimum(duck[i:j], 1 - 0.45 * np.exp(-np.arange(j - i) / (0.09 * SR)))
L *= duck; R *= duck

# ---- кик ----
def kick():
    n = int(0.42 * SR); t = t_arr(n)
    f = 46 + 90 * np.exp(-t / 0.035); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.16) + 0.05 * rng.standard_normal(n) * np.exp(-t / 0.004)
K = kick()
for kt in kick_times:
    g = 0.34 if kt < WB(9) else 0.42
    if kt >= WB(42): g = 0.4
    addst(K, kt, g)
add(L, K * 1.1, WB(42), 0.25); add(R, K * 1.1, WB(42), 0.25)

# ---- саб-бас (восьмые, мягко) ----
for b in range(int(WB(4) / BEAT), int(WB(35) / BEAT)):
    t0 = b * BEAT
    m = ROOT[chord_at(t0)] - 12; n = int(0.45 * SR); t = t_arr(n)
    x = np.sin(2 * np.pi * midi(m) * t) + 0.25 * np.sin(4 * np.pi * midi(m) * t)
    x *= env_adsr(n, 0.01, 0.1, 0.7, 0.15)
    addst(x, t0 + BEAT * 0.5 if t0 >= WB(15) else t0, 0.12)

# ---- хэты (оффбит) с 9 c ----
def hat(open_=False):
    n = int((0.12 if open_ else 0.045) * SR); x = hp(rng.standard_normal(n), 7000) * np.exp(-t_arr(n) / (0.04 if open_ else 0.012))
    return x
for b in range(int(WB(9) / BEAT), int(WB(35) / BEAT)):
    t0 = b * BEAT + BEAT / 2
    addst(hat(b % 4 == 3), t0, 0.05 if t0 < WB(15) else 0.065, pan=0.3)
    if t0 >= WB(15): addst(hat(), b * BEAT + BEAT * 0.25, 0.022, pan=-0.3)

# ---- клэп на 2 и 4, с 21 c ----
def clap():
    n = int(0.25 * SR); x = np.zeros(n)
    for d in (0, 0.011, 0.022):
        i = int(d * SR); m = n - i; x[i:] += rng.standard_normal(m) * np.exp(-t_arr(m) / 0.02)
    x = sosfilt(butter(2, [900, 3200], 'band', fs=SR, output='sos'), x)
    return x * 0.8
for b in range(int(WB(21) / BEAT), int(WB(35) / BEAT)):
    if b % 2 == 1: addst(clap(), b * BEAT, 0.1)

# ---- арпеджио (плак) ----
def pluck(f, n=int(0.35 * SR), bright=3000):
    t = t_arr(n); x = (np.sin(2*np.pi*f*t) + 0.35*np.sin(4*np.pi*f*t) + 0.12*np.sin(6*np.pi*f*t)) * np.exp(-t / 0.13)
    return lp(x, bright)
step = 0.25
for i in range(int(WB(9) / step), int(WB(42) / step)):
    t0 = i * step
    if t0 < WB(15) and i % 2: continue           # восьмые до 15 c, шестнадцатые после
    c = CH[chord_at(t0)]; pat = [0, 2, 1, 3, 2, 1, 3, 2]
    m = c[pat[i % 8]] + 12
    g = 0.045 if t0 < WB(26) else 0.055
    if t0 >= WB(35): g = 0.04
    addst(pluck(midi(m), bright=2500 if t0 < WB(26) else 4200), t0, g, pan=0.35 if i % 2 else -0.35)

# ---- «пинги» интро и финала ----
def bell(f, n=int(2.5 * SR)):
    t = t_arr(n); return (np.sin(2*np.pi*f*t) + 0.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/0.3)) * np.exp(-t / 0.9)
for t0, m, g in [(0.25, 81, 0.05), (W(2.7), 76, 0.06), (W(2.7), 84, 0.04), (W(41.95), 72, 0.06), (W(41.95), 79, 0.05), (W(41.95), 84, 0.04)]:
    addst(bell(midi(m)), t0, g)
# финальный аккорд
n = int(6.5 * SR); fin = np.zeros(n)
for m in [48, 55, 60, 64, 67, 71]: fin += bl_saw(midi(m), n, 14, 0.002)
fin = lp(fin, 1800) * env_adsr(n, 0.05, 1.2, 0.5, 3.5)
addst(fin, W(41.95), 0.05)

# ---- лёгкий тейл (ревёрб) ----
ir_n = int(2.2 * SR); ir = rng.standard_normal(ir_n) * np.exp(-t_arr(ir_n) / 0.55); ir /= np.abs(ir).sum() / 6
Lw = L + 0.22 * fftconvolve(L, ir)[:N]; Rw = R + 0.22 * fftconvolve(R, ir[::-1].copy())[:N]
# фейды
fade = np.ones(N); fi = int(0.05 * SR); fade[:fi] = np.linspace(0, 1, fi)
fo = int(3.0 * SR); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
out = np.stack([Lw * fade, Rw * fade], 1)
out = hp(out.T, 28).T
out *= 0.8 / np.abs(out).max()
with wave.open(sys.argv[2] if len(sys.argv) > 2 else 'build/music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('music ok', TOTAL)
