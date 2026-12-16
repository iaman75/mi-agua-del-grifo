# uso: python3 sonido.py eventos.json duracion salida.wav [estilo]
# Música original sintetizada (sin derechos de autor) + efectos sincronizados con el vídeo.
import json, sys, wave
import numpy as np

ev = json.load(open(sys.argv[1])); dur = float(sys.argv[2]); salida = sys.argv[3]
estilo = sys.argv[4] if len(sys.argv) > 4 else 'mapa'
sr = 44100; n = int(sr * (dur + 0.5)); out = np.zeros(n); rng = np.random.RandomState(7)

def add(t0, sig, g=1.0):
    i = int(t0 * sr)
    if i >= n: return
    j = min(n, i + len(sig)); out[i:j] += sig[:j - i] * g

def env(L, a=0.005, d=8.0):
    x = np.arange(L) / sr; return np.minimum(1, x / a) * np.exp(-x * d)

def x_(s): return np.arange(int(s * sr)) / sr

# --- efectos
def kick(): x = x_(.4); return np.sin(2 * np.pi * (40 + 110 * np.exp(-x * 30)) * x) * np.exp(-x * 7)
def hat(): x = x_(.05); return (rng.rand(len(x)) * 2 - 1) * np.exp(-x * 90) * .25
def snare(): x = x_(.25); return ((rng.rand(len(x)) * 2 - 1) * .5 + np.sin(2 * np.pi * 190 * x) * .5) * np.exp(-x * 18) * .5
def hit():  # golpe grave + chasquido
    x = x_(.9); return (np.sin(2 * np.pi * (35 + 90 * np.exp(-x * 20)) * x) * np.exp(-x * 4) * 1.1 + (rng.rand(len(x)) * 2 - 1) * np.exp(-x * 40) * .5)
def boom():
    x = x_(1.6); return np.sin(2 * np.pi * (30 + 60 * np.exp(-x * 8)) * x) * np.exp(-x * 2.2) * 1.2 + (rng.rand(len(x)) * 2 - 1) * np.exp(-x * 12) * .35
def whoosh():
    x = x_(.55); w = rng.rand(len(x)) * 2 - 1
    # ruido filtrado que barre de grave a agudo (filtro de un polo variable)
    y = np.zeros_like(w); a = np.linspace(.02, .45, len(w)); acc = 0.0
    for i in range(len(w)): acc += a[i] * (w[i] - acc); y[i] = acc
    return y * np.sin(np.pi * x / x[-1]) ** 2 * 1.6
def pop():
    x = x_(.16); return np.sin(2 * np.pi * (1300 * np.exp(-x * 25) + 400) * x) * np.exp(-x * 30) * .6
def tick(): x = x_(.03); return np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 160) * .3
def ding():
    x = x_(1.4); return sum(np.sin(2 * np.pi * f * x) * g for f, g in ((1318.5, .5), (1975.5, .25), (2637, .12))) * np.exp(-x * 3.5) * .55
def riser():
    x = x_(1.2); return (rng.rand(len(x)) * 2 - 1) * (x / x[-1]) ** 2 * .45 + np.sin(2 * np.pi * (200 + 900 * (x / x[-1]) ** 2) * x) * (x / x[-1]) ** 2 * .15
FX = dict(hit=hit, boom=boom, whoosh=whoosh, pop=pop, tick=tick, ding=ding, riser=riser)

# --- base musical (bpm según estilo)
bpm = {'mapa': 100, 'kinetic': 124, 'provincia': 96, 'duelo': 132}.get(estilo, 110)
beat = 60 / bpm
acordes = {'mapa': [[110, 130.8, 164.8], [87.3, 110, 130.8], [130.8, 164.8, 196], [98, 123.5, 146.8]],   # Am F C G
           'kinetic': [[146.8, 174.6, 220], [116.5, 146.8, 174.6], [130.8, 164.8, 196], [110, 138.6, 164.8]],
           'provincia': [[130.8, 164.8, 196], [110, 130.8, 164.8], [87.3, 110, 130.8], [98, 123.5, 146.8]],
           'duelo': [[82.4, 98, 123.5], [82.4, 98, 123.5], [65.4, 82.4, 98], [73.4, 92.5, 110]]}.get(estilo, [[110, 130.8, 164.8], [87.3, 110, 130.8], [130.8, 164.8, 196], [98, 123.5, 146.8]])   # duelo: Em Em C D
musica = np.zeros(n)
def addm(t0, sig, g=1.0):
    i = int(t0 * sr)
    if i >= n: return
    j = min(n, i + len(sig)); musica[i:j] += sig[:j - i] * g
nb = int(dur / beat) + 1
for b in range(nb):
    s = b * beat
    if estilo == 'provincia':
        if b % 2 == 0: addm(s, kick(), .7)
        addm(s + beat / 2, hat(), .6)
        if b % 4 == 2: addm(s, snare(), .6)
    else:
        addm(s, kick(), .85)
        addm(s + beat / 2, hat()); addm(s + beat * .75, hat(), .5)
        if b % 2 == 1: addm(s, snare(), .8)
compas = beat * 4
for c in range(int(dur / compas) + 1):
    ch = acordes[c % 4]; s = c * compas
    L = int(compas * sr); x = np.arange(L) / sr
    pad = sum(np.sin(2 * np.pi * f * x) + .3 * np.sin(2 * np.pi * 2 * f * x) for f in ch) * np.minimum(1, x / .25) * np.exp(-x * .5) * .035
    addm(s, pad)
    bajo = ch[0] / 2
    for k in range(4):
        y = x_(beat * .9); addm(s + k * beat, np.sin(2 * np.pi * bajo * y) * env(len(y), .01, 3) * .22)
    if estilo == 'duelo':  # golpes de cuerda en contratiempo, tipo tráiler
        for k in (0, 1.5, 3):
            y = x_(beat * .35); f = ch[0] * 2
            addm(s + k * beat, (np.sign(np.sin(2 * np.pi * f * y)) * .5 + np.sin(2 * np.pi * f * 1.5 * y) * .5) * env(len(y), .002, 14) * .07)
    if estilo == 'kinetic':  # arpegio
        for k in range(8):
            y = x_(beat * .45); f = ch[k % 3] * 2
            addm(s + k * beat / 2, (np.sign(np.sin(2 * np.pi * f * y)) * .3 + np.sin(2 * np.pi * f * y) * .7) * env(len(y), .003, 9) * .05)
musica *= np.minimum(1, np.arange(n) / sr / .15) * np.clip((dur - np.arange(n) / sr) / 1.2, 0, 1)
# "ducking": la música baja un poco con cada efecto fuerte
duck = np.ones(n)
for t0, s, v in ev:
    if s in ('hit', 'boom'):
        i = int(t0 * sr); L = int(.5 * sr); j = min(n, i + L)
        if i < n: duck[i:j] = np.minimum(duck[i:j], 1 - .5 * np.exp(-np.arange(j - i) / sr * 6))
out += musica * duck * .9
for t0, s, v in ev: add(t0, FX[s](), .8 * v)
out = out[:int(sr * dur)]
out = np.tanh(out / max(1e-9, np.max(np.abs(out))) * 1.6) * .89
with wave.open(salida, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok', salida)
