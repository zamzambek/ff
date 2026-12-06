# Озвучка одним дублем (без склеек) + тайминги сегментов/слов в build/timings.json
import json, sys, subprocess
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'tools'))
import elevenlabs as el
S = json.loads(Path('script.json').read_text())
cfg = S['tts']; lead = S.get('lead_seconds', 0.5); tail = S.get('tail_seconds', 2.5)
text = ' '.join(s['say'] for s in S['segments'])
mp3, chars = el.synth(cfg, text, cache_dir=Path('build/el-cache'))
Path('build/take.mp3').write_bytes(mp3)
words = el.word_spans(chars)
segs, i = [], 0
for s in S['segments']:
    n = len(s['say'].split()); ws = words[i:i+n]; i += n
    segs.append({'id': s['id'], 'start': ws[0][1]+lead, 'end': ws[-1][2]+lead,
                 'words': [{'w': w, 'start': a+lead, 'end': b+lead} for w, a, b in ws]})
dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','build/take.mp3']))
total = round(max(dur+lead, segs[-1]['end']) + tail, 2)
subprocess.run(['ffmpeg','-y','-v','error','-i','build/take.mp3','-af',f'adelay={int(lead*1000)},apad','-t',str(total),'-ar','44100','-ac','1','build/voice.wav'], check=True)
T = {'segments': segs, 'total': total}
Path('build/timings.json').write_text(json.dumps(T, ensure_ascii=False))
Path('build/timings.js').write_text('window.TIMINGS=' + json.dumps(T, ensure_ascii=False) + ';')
for s in segs: print(s['id'], round(s['start'],2), round(s['end'],2), ' '.join(f"{k}:{w['w']}@{w['start']:.2f}" for k,w in enumerate(s['words'])))
print('total', total)
