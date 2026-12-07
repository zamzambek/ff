# Озвучка ОДНИМ дублем; затем дубль режется только в паузах между фразами,
# и каждая фраза ставится к началу своей сцены. Сцены растягиваются (time-warp),
# если фраза длиннее сцены. Пишет build/voice.wav, build/timings.json/js.
import json, sys, subprocess
import numpy as np
from pathlib import Path
from scipy.io import wavfile
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import elevenlabs as el
SR = 48000
S = json.loads(Path('script.json').read_text()); segs = S['segments']
text = ' '.join(s['say'] for s in segs)
mp3, chars = el.synth(S['tts'], text, cache_dir=Path('build/el-cache'))
Path('build/take.mp3').write_bytes(mp3)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'build/take.mp3', '-ar', str(SR), '-ac', '1', 'build/take.wav'], check=True)
_, take = wavfile.read('build/take.wav'); take = take.astype(np.float32) / 32768
words = el.word_spans(chars); i = 0; spans = []
for s in segs:
    n = len(s['say'].split()); ws = words[i:i + n]; i += n
    spans.append((ws[0][1], ws[-1][2], ws))
# границы реза — середина паузы между фразами
cuts = [0.0] + [(spans[k][1] + spans[k + 1][0]) / 2 for k in range(len(spans) - 1)] + [len(take) / SR]
# сценические якоря (время сцены) и реальные времена
SCENE_END = 48.5
A = [s['scene'] for s in segs]
anchors_s, anchors_r = [0.0], [0.0]
B = []; prev_end = 0
for k, s in enumerate(segs):
    lead = spans[k][0] - cuts[k]                       # тишина до первого слова в куске
    want = A[k] + (anchors_r[-1] - anchors_s[-1])      # реальное время, если без растяжения
    start = max(want, prev_end + 0.35)                 # не наезжать на предыдущую фразу
    B.append(start)
    prev_end = start + (spans[k][1] - spans[k][0])
# warp: сцена k (от A[k]-0.4 до A[k+1]-0.4) → реальное, растягиваем при нехватке
SA = [0.0] + [a - 0.4 for a in A[1:]] + [SCENE_END]
RA = [0.0]
for k in range(len(segs)):
    sdur = SA[k + 1] - SA[k]
    vstart = B[k] - RA[k] - (A[k] - SA[k])             # смещение начала фразы
    need = (A[k] - SA[k]) + (spans[k][1] - spans[k][0]) + (segs[k].get('tail', 0.55) if k < len(segs) - 1 else 3.2)
    rdur = max(sdur, need)
    RA.append(RA[-1] + rdur)
total = round(RA[-1], 3)
def warp_inv(ts):  # сцена → реальное
    for k in range(len(SA) - 1):
        if ts <= SA[k + 1]: return RA[k] + (ts - SA[k]) * (RA[k + 1] - RA[k]) / (SA[k + 1] - SA[k])
    return RA[-1]
voice = np.zeros(int(total * SR) + SR, np.float32); out = []
for k, s in enumerate(segs):
    st = warp_inv(A[k])                                 # фраза стартует на сценическом якоре
    a, b, ws = spans[k]
    pa, pb = max(cuts[k], a - 0.08), min(cuts[k + 1], b + 0.25)
    clip = take[int(pa * SR):int(pb * SR)].copy()
    f = int(0.01 * SR); clip[:f] *= np.linspace(0, 1, f); clip[-f * 4:] *= np.linspace(1, 0, f * 4)
    j = int((st - (a - pa)) * SR); voice[j:j + len(clip)] += clip
    off = st - a
    out.append({'id': s['id'], 'start': a + off, 'end': b + off, 'sub': s['sub'],
                'words': [{'w': w, 'start': x + off, 'end': y + off} for w, x, y in ws]})
voice = voice[:int(total * SR)]
wavfile.write('build/voice.wav', SR, (voice * 32767).astype(np.int16))
T = {'segments': out, 'total': total, 'warp': {'scene': SA, 'real': RA}}
Path('build/timings.json').write_text(json.dumps(T, ensure_ascii=False))
Path('build/timings.js').write_text('window.TIMINGS=' + json.dumps(T, ensure_ascii=False) + ';')
for k, s in enumerate(out): print(s['id'], 'scene', SA[k], '->', round(RA[k], 2), '..', round(RA[k + 1], 2), ' voice', round(s['start'], 2), round(s['end'], 2))
print('total', total)
