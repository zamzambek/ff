# Голос + SFX с громкостью по событию (g), без музыки
import json, sys, wave
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import mix
b = Path('build'); voice = mix.read_wav(b / 'voice.wav'); ev = json.loads((b / 'events.json').read_text())
out = np.zeros(max(len(voice), int(ev['total'] * mix.SR) + mix.SR), dtype=np.float32); out[:len(voice)] += voice
rng = np.random.default_rng(7)
for e in ev['sfx']:
    mix.add(out, mix.sfx_clip(e['name'], rng) * e.get('g', .5), e['t'])
out *= 0.97 / max(1e-6, np.abs(out).max())
with wave.open(str(b / 'final.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(mix.SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok')
