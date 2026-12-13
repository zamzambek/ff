# Субтитры из расшифровки ElevenLabs (build/stt.json) → build/timings.json
# Время сцены = время исходника − OFF (первые 2.2 с — подготовка кадра, вырезаем).
import json
OFF = 2.2
TOTAL = 30.6            # 28.9 с видео + концовка
FIX = {'Qaynap': 'KAINAP', 'Азыртан': 'Азыр'}
d = json.load(open('build/stt.json'))
W = [w for w in d['words'] if w['type'] == 'word']
for w in W:
    w['text'] = FIX.get(w['text'], w['text'])
# «40 проценттик» → «40%»
for i, w in enumerate(W):
    if w['text'] == '40':
        w['text'] = '40%'; W[i + 1]['text'] = ''
# реплики: (первое слово, кол-во слов, кто говорит)
CH = [(0, 8, 'm'), (8, 3, 'm'), (11, 3, 'f'), (14, 5, 'm'), (19, 5, 'm'), (24, 3, 'f'),
      (27, 5, 'm'), (32, 6, 'm'), (38, 7, 'm'), (45, 6, 'm'), (51, 3, 'm'), (54, 4, 'm'), (58, 1, 'f'),
      (59, 5, 'm'), (64, 3, 'm'), (67, 3, 'm'), (70, 4, 'm')]
subs = []
for a, n, who in CH:
    ws = [w for w in W[a:a + n] if w['text']]
    subs.append(dict(who=who, start=round(ws[0]['start'] - OFF - 0.08, 2), end=round(ws[-1]['end'] - OFF + 0.12, 2),
                     words=[dict(w=w['text'], s=round(w['start'] - OFF, 2), e=round(w['end'] - OFF, 2)) for w in ws]))
for i in range(len(subs) - 1):          # без дыр между близкими репликами
    if subs[i + 1]['start'] - subs[i]['end'] < 0.35: subs[i]['end'] = subs[i + 1]['start']
json.dump(dict(total=TOTAL, off=OFF, subs=subs), open('build/timings.json', 'w'), ensure_ascii=False, indent=1)
open('build/timings.js', 'w').write('window.TIMINGS=' + json.dumps(dict(total=TOTAL, subs=subs), ensure_ascii=False) + ';')
for s in subs: print(s['start'], s['end'], s['who'], ' '.join(w['w'] for w in s['words']))
