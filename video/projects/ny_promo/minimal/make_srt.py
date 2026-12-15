# Builds KAINAP_ny_minimal.srt from the cue table in minimal/minimal.html
import re, ast, pathlib
here = pathlib.Path(__file__).resolve().parent
s = (here / 'minimal.html').read_text()
block = s[s.index('const C=['):s.index('];', s.index('const C=['))]
cues = re.findall(r"\{t0:([\d.]+),\s*t1:([\d.]+),.*?L:(\[\[.*?\]\])\}", block)
ts = lambda t: '%02d:%02d:%02d,%03d' % (0, int(t) // 60, int(t) % 60, round((t % 1) * 1000))
out = []
for i, (a, b, L) in enumerate(cues, 1):
    lines = ast.literal_eval(L)
    text = '\n'.join(' '.join(w[0] for w in ln) for ln in lines)
    end = min(float(b), 23.267)
    out.append(f"{i}\n{ts(float(a))} --> {ts(end)}\n{text}\n")
(here.parent / 'KAINAP_ny_minimal.srt').write_text('\n'.join(out))
print(len(cues), 'cues')
