# Voz en off de los vídeos (TTS local con Kokoro, sin conexión a servicios de pago).
# uso: python3 voz.py musica.wav duracion salida.wav [estilo]      (ITEM = JSON del vídeo en el entorno)
# Escribe el guion en 3 tramos sincronizados con las escenas (gancho, dato, llamada a la web),
# lo locuta, baja la música mientras se habla y mezcla. Si algo falla, copia la música tal cual
# e imprime VOZ=no (el vídeo sale igual que antes, sin voz).
# Voz: VOZ_KOKORO=em_alex (por defecto) | ef_dora | em_santa
import json, os, re, shutil, subprocess, sys, urllib.request
import numpy as np

musica, dur, salida = sys.argv[1], float(sys.argv[2]), sys.argv[3]
estilo = sys.argv[4] if len(sys.argv) > 4 else ''
BASE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.expanduser('~/.cache/kokoro')
MODELO = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
VOZ = os.environ.get('VOZ_KOKORO', 'em_alex')


def falla(msg):
    print('VOZ=no (' + msg + ')')
    shutil.copyfile(musica, salida)
    sys.exit(0)


def num(x):
    """52.8 -> '52,8'; 42.0 -> '42'"""
    x = float(x)
    return str(int(x)) if x == int(x) else ('%.1f' % x).replace('.', ',')


def limpia(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    t = t.replace('ºf', ' grados franceses').replace('ºdH', ' grados alemanes').replace('%', ' por ciento')
    t = re.sub(r'(\d),(\d)', r'\1 coma \2', t)
    t = t.replace('miaguadelgrifo.es', 'mi agua del grifo punto es')
    t = re.sub(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]', '', t)
    return re.sub(r'\s+', ' ', t).strip()


def guion(d):
    """Devuelve [(inicio, fin, texto)] en segundos."""
    cta = '¿Y en tu ciudad? Míralo en mi agua del grifo punto es.'
    tipo = d.get('tipo', 'ciudad')
    fin = dur - 0.25
    if tipo == 'duelo' or (tipo == 'ciudad' and (estilo == 'duelo' or d.get('rival'))):
        sys.path.insert(0, BASE)
        C = json.load(open(os.path.join(BASE, '..', 'ciudades.json')))
        red = {'Barcelona': 26.7, 'Zaragoza': 15.2, 'Sevilla': 12.3}
        val = lambda n: red.get(n, next((v['num'] for v in C.values() if v['city'] == n), None))
        a, b = d['city'], d.get('rival') or ''
        va, vb = val(a), val(b)
        medio = f'{a}: {num(va)} grados franceses. {b}: {num(vb)}.'
        if va and vb:
            g, p = (a, b) if va > vb else (b, a)
            r = max(va, vb) / min(va, vb)
            if r >= 2.8: medio += f' Gana {g}: tiene el triple de cal.'
            elif r >= 1.85: medio += f' Gana {g}: tiene el doble de cal.'
            else: medio += f' Gana {g}, con un {round((r - 1) * 100)} por ciento más de cal.'
        return [(0.15, 3.7, f'¿Quién tiene más cal en el agua: {a} o {b}?'),
                (4.2, 11.1, medio), (11.45, fin, cta)]
    if tipo == 'ciudad':
        gancho = d.get('hook') or f'¿Cuánta cal tiene el agua de {d["city"]}?'
        medio = f'En {d["city"]}, el agua tiene {num(d["num"])} grados franceses: {d.get("label", "").lower()}. {d.get("sub", "")}'
        return [(0.15, 3.7, gancho), (4.2, 11.1, medio), (11.45, fin, cta)]
    if tipo == 'mito':
        r = {'A': 'Verdad.', 'B': 'Mito.', 'C': 'A medias.'}.get(d.get('respuesta'), '')
        return [(0.15, 3.9, f'¿Verdad o mentira? {d["frase"]}.'),
                (4.2, 11.1, f'{r} {d.get("explica", "")} {d.get("extra", "")}'),
                (11.45, fin, cta)]
    if tipo == 'top':
        lista = d.get('lista') or []
        medio = '. '.join(f'{c}, {num(v)}' for c, v in lista[:5]) + ' grados franceses.'
        return [(0.15, 3.9, limpia(d.get('titulo', '')) + '.'), (4.2, 11.1, medio), (11.45, fin, cta)]
    titulo = d.get('frase') or d.get('titulo') or d.get('hook') or ''
    return [(0.15, 3.9, limpia(titulo)), (11.45, fin, cta)]


def kokoro():
    try:
        from kokoro_onnx import Kokoro
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'kokoro-onnx', 'soundfile'],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        from kokoro_onnx import Kokoro
    os.makedirs(CACHE, exist_ok=True)
    for f in ('kokoro-v1.0.onnx', 'voices-v1.0.bin'):
        p = os.path.join(CACHE, f)
        if not os.path.exists(p) or os.path.getsize(p) < 1_000_000:
            urllib.request.urlretrieve(MODELO + f, p + '.tmp'); os.replace(p + '.tmp', p)
    return Kokoro(os.path.join(CACHE, 'kokoro-v1.0.onnx'), os.path.join(CACHE, 'voices-v1.0.bin'))


def lee_wav(p):
    import soundfile as sf
    x, sr = sf.read(p, always_2d=True)
    return x.mean(axis=1), sr


def remuestrea(x, de, a):
    if de == a: return x
    n = int(len(x) * a / de)
    return np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)


def grabacion(clave):
    """Audio grabado por Ismael en _marketing/video/voces/<clave>.* (mp3, m4a, ogg, wav, opus...)."""
    carpeta = os.path.join(BASE, '..', 'voces')
    if not clave or not os.path.isdir(carpeta): return None
    for f in sorted(os.listdir(carpeta)):
        if os.path.splitext(f)[0].lower() == clave.lower():
            return os.path.join(carpeta, f)
    return None


def trozos(x, sr, n):
    """Corta la grabación en n partes por los n-1 silencios más largos y quita el silencio de los bordes."""
    v = int(0.03 * sr); e = np.sqrt(np.convolve(x ** 2, np.ones(v) / v, mode='same'))
    umbral = max(np.percentile(e, 95) * 0.08, 1e-4); voz_ = e > umbral
    idx = np.flatnonzero(voz_)
    if not len(idx): return []
    x = x[idx[0]:idx[-1] + 1]; voz_ = voz_[idx[0]:idx[-1] + 1]
    huecos, i = [], 0
    while i < len(voz_):
        if not voz_[i]:
            j = i
            while j < len(voz_) and not voz_[j]: j += 1
            if (j - i) / sr >= 0.25: huecos.append((j - i, i, j))
            i = j
        else: i += 1
    cortes = sorted(sorted(huecos, reverse=True)[:n - 1], key=lambda h: h[1])
    partes, ini = [], 0
    for _, a, b in cortes: partes.append(x[ini:a]); ini = b
    partes.append(x[ini:])
    return partes


try:
    d = json.loads(os.environ.get('ITEM') or '{}')
    tramos = [(i, f, limpia(t)) for i, f, t in guion(d) if limpia(t)]
    m, sr = lee_wav(musica)
    propia = grabacion(d.get('clave'))
    k = None if propia else kokoro()
except Exception as e:  # noqa: BLE001
    falla(type(e).__name__ + ': ' + str(e)[:120])

voz = np.zeros(len(m))
activo = np.zeros(len(m))
textos = []
if propia:
    tmpw = salida + '.voz.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', propia, '-ac', '1', '-ar', str(sr), '-af',
                    'highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120,loudnorm=I=-16:TP=-1.5',
                    tmpw], check=True)
    g_, _ = lee_wav(tmpw); os.remove(tmpw)
    partes = trozos(g_, sr, len(tramos))
    if len(partes) != len(tramos) or any(len(p) < 0.3 * sr for p in partes):
        partes = [g_]; tramos = [(0.15, dur - 0.2, 'grabación completa')]
    for (ini, fin, txt), s in zip(tramos, partes):
        largo = len(s) / sr; hueco = max(0.8, fin - ini)
        if largo > hueco * 1.02:   # si no cabe, se acelera un poco sin cambiar el tono (hasta 1,25x)
            r = min(1.25, largo / hueco)
            tmpi, tmpo = salida + '.i.wav', salida + '.o.wav'
            import soundfile as sf_; sf_.write(tmpi, s, sr)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmpi, '-af', f'atempo={r:.3f}', tmpo], check=True)
            s, _ = lee_wav(tmpo); os.remove(tmpi); os.remove(tmpo)
        i = int(ini * sr); j = min(len(voz), i + len(s))
        voz[i:j] += s[:j - i]; activo[i:j] = 1
        textos.append(f'{ini:.1f}s grabación {largo:.1f}s')
    VOZ = 'grabacion:' + os.path.basename(propia)
    tramos = []
for ini, fin, txt in tramos:
    hueco = max(0.8, fin - ini)
    vel = 1.08
    for _ in range(6):
        s, sr_v = k.create(txt, voice=VOZ, speed=vel, lang='es')
        largo = len(s) / sr_v
        if largo <= hueco or vel >= 1.45: break
        vel = min(1.45, vel * largo / hueco * 1.02)
    s = remuestrea(np.asarray(s, dtype=float), sr_v, sr)
    i = int(ini * sr); j = min(len(voz), i + len(s))
    voz[i:j] += s[:j - i]
    activo[i:j] = 1
    textos.append(f'{ini:.1f}s x{vel:.2f}: {txt}')

# música más baja mientras se habla (con transiciones suaves de ~0,25 s)
ven = int(0.25 * sr)
suave = np.convolve(activo, np.ones(ven) / ven, mode='same')
ganancia = 1 - 0.68 * np.clip(suave, 0, 1)
pico_voz = np.max(np.abs(voz)) or 1
mezcla = m * ganancia + voz / pico_voz * 0.92
mezcla /= max(1.0, np.max(np.abs(mezcla)) / 0.97)
import soundfile as sf
sf.write(salida, mezcla, sr)
print('VOZ=' + VOZ)
for t in textos: print('  ' + t)
