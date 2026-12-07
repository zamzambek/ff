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
text_t = []
events = ev['sfx'] + [{'t': t, 'name': 'softpop', 'g': .05} for t in text_t]
for e in events:
    c = mix.sfx_clip(e['name'], rng).astype(np.float32) * e.get('g', .5)
    c = np.interp(np.arange(int(len(c) * SR / mix.SR)) * mix.SR / SR, np.arange(len(c)), c).astype(np.float32)
    i = int(e['t'] * SR); j = min(n, i + len(c)); sfx[i:j] += c[:j - i]
def write(p, x):
    x = x * (0.89 / max(1e-6, np.abs(x).max()))
    with wave.open(str(p), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
st = np.stack([sfx, sfx], 1)
_, vo = wavfile.read(b / 'voice.wav'); vo = vo.astype(np.float32) / 32768
vo = vo[:n] if len(vo) >= n else np.pad(vo, (0, n - len(vo)))
# сайдчейн: музыка уходит под голос
from scipy.signal import butter, sosfilt
env = np.abs(vo); k = int(0.04 * SR); env = np.convolve(env, np.ones(k) / k, 'same')
env = np.minimum(1, env / (np.percentile(env[env > 1e-4], 60) + 1e-6))
att = sosfilt(butter(1, 3, 'low', fs=SR, output='sos'), env)
duck = 1 - 0.55 * np.clip(att * 1.4, 0, 1)
vrms = np.sqrt(np.mean(vo[vo != 0] ** 2)); mrms = np.sqrt(np.mean(mus ** 2))
voice = vo * (0.30 / vrms)                       # голос — главный
music = mus * (0.075 / mrms) * duck[:, None]
v2 = np.stack([voice, voice], 1)
write(b / 'final.wav', music + v2 + st * 1.4)
write(b / 'voice_sfx.wav', v2 + st * 1.4)
write(b / 'sfx_only.wav', st)
print('ok', n / SR)
