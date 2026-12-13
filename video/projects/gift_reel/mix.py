# Звук: голос из исходника (с 2.2 с) + синтезированные SFX по build/events.json → build/final.wav
import json, subprocess, numpy as np, wave
SR = 48000
subprocess.run(['ffmpeg','-v','error','-y','-ss','2.2','-i','src/date_take.mov','-vn','-ac','2','-ar',str(SR),
    '-af','highpass=f=90,lowpass=f=12000,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-15:TP=-1.5:LRA=8',
    'build/voice.wav'], check=True)
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a.reshape(-1, w.getnchannels())
v = rd('build/voice.wav')
T = json.load(open('build/timings.json'))['total']
out = np.zeros((int(T * SR) + SR, 2), np.float32); out[:len(v)] += v
rng = np.random.default_rng(3)
def env(n, a=0.003, d=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def pop():
    n = int(.16 * SR); t = np.arange(n) / SR; f = 300 + 900 * np.exp(-t / .02)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .045)
def tick():
    n = int(.08 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 1700 * t) * env(n, .001, .018) * .8
def bell(f0, d=1.2, parts=((1, 1), (2.76, .45), (5.4, .25), (8.9, .12))):
    n = int(d * 1.6 * SR); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * (2.2 + m) / d) for m, a in parts) * np.minimum(1, t / .002)
def ding(): return bell(1318, .9) * .6 + np.pad(bell(1760, .9) * .5, (int(.09 * SR), 0))[:int(.9 * 1.6 * SR)]
def chime():
    s = np.zeros(int(1.9 * SR))
    for i, f in enumerate([1047, 1319, 1568, 2093]):
        b = bell(f, 1.0) * .4; o = int(i * .08 * SR); s[o:o + len(b)] += b[:len(s) - o]
    return s
def sparkle():
    s = np.zeros(int(1.2 * SR))
    for i in range(9):
        b = bell(rng.uniform(2400, 4200), .25) * .22; o = int(rng.uniform(0, .7) * SR); s[o:o + len(b)] += b[:len(s) - o]
    return s
def whoosh():
    n = int(.45 * SR); x = rng.standard_normal(n); t = np.arange(n) / SR
    from numpy.fft import rfft, irfft
    X = rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X *= np.exp(-((fr - 2500) / 1800) ** 2); y = irfft(X, n)
    return y / np.abs(y).max() * np.sin(np.pi * t / t[-1]) ** 2 * .6
GEN = dict(pop=pop, tick=tick, ding=ding, chime=chime, sparkle=sparkle, whoosh=whoosh)
for e in json.load(open('build/events.json')):
    s = GEN[e['s']]() * e['g'] * .35; o = int(e['t'] * SR)
    out[o:o + len(s)] += s[:len(out) - o, None]
out = out[:int(T * SR)]
fade = int(.4 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
out /= max(1, np.abs(out).max() / .95)
w = wave.open('build/final.wav', 'w'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close(); print('ok', len(out) / SR)
