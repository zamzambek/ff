# Музыка (music.wav, 48 кГц стерео) + деликатные SFX → build/final.wav и build/sfx_only.wav
import json, sys, wave
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import mix
from scipy.io import wavfile
SR = 48000
b = Path('build')
ev = json.loads((b / 'events.json').read_text())
sr_m, mus = wavfile.read(b / 'music.wav'); mus = mus.astype(np.float32)
if mus.dtype != np.float32 or np.abs(mus).max() > 2: mus = mus / 32768.0
n = int(ev['total'] * SR)
mus = mus[:n] if len(mus) >= n else np.pad(mus, ((0, n - len(mus)), (0, 0)))
sfx = np.zeros(n, np.float32)
rng = np.random.default_rng(7)
# появление заголовков — очень тихий «поп»
text_t = [0.15, 2.85, 4.85, 9.35, 10.25, 15.25, 17.75, 21.0, 22.6, 26.0, 29.95, 32.5, 35.65, 42.5]
events = ev['sfx'] + [{'t': t, 'name': 'softpop', 'g': .05} for t in text_t] + [{'t': 41.95, 'name': 'ding', 'g': .10}]
for e in events:
    c = mix.sfx_clip(e['name'], rng).astype(np.float32) * e.get('g', .5)
    c = np.interp(np.arange(int(len(c) * SR / mix.SR)) * mix.SR / SR, np.arange(len(c)), c).astype(np.float32)
    i = int(e['t'] * SR); j = min(n, i + len(c)); sfx[i:j] += c[:j - i]
def write(p, x):
    x = x * (0.89 / max(1e-6, np.abs(x).max()))
    with wave.open(str(p), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
st = np.stack([sfx, sfx], 1)
write(b / 'final.wav', mus * 0.85 + st * 1.6)
write(b / 'sfx_only.wav', st)
print('ok', n / SR)
