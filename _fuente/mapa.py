"""Mapa de España por provincias, coloreado según la dureza del agua de cada capital.

Genera el SVG en línea (con un enlace por provincia, que Google puede seguir), los datos
del panel lateral y piezas comunes del diseño de las páginas de agua: la escala de
colores, la leyenda y la regla de dureza.

Colores: rampa secuencial de un solo tono (naranja, ColorBrewer «Oranges»), de agua blanda
(clara) a muy dura (oscura). Los 6 tramos encajan con la clasificación de la OCU que usa toda
la web: blanda (<12 ºf) = tramos 1-2, medianamente dura (12-30) = 3-4, dura (30-40) = 5 y
muy dura (>40) = 6.

Geometría: geo/mapa-es.json (provincias ya proyectadas, Canarias en recuadro).
"""
import json, math, re, pathlib, statistics

from datos_ciudades import CIUDADES
from datos_municipios import MUNIS
from regiones_texto import REGIONES
from bloques_ciudad import num, tipo, descalc

AQUI = pathlib.Path(__file__).resolve().parent
GEO = json.loads((AQUI / "geo" / "mapa-es.json").read_text(encoding="utf-8"))
ESCALA = 55  # ºf al final de las reglas

# ---------------------------------------------------------------- tramos y colores
TRAMOS = [  # (límite superior, etiqueta, color)
    (6, "0–6", "#fdd0a2"),
    (12, "6–12", "#fdae6b"),
    (20, "12–20", "#fd8d3c"),
    (30, "20–30", "#f16913"),
    (40, "30–40", "#d94801"),
    (999, "más de 40", "#8c2d04"),
]


def tramo(v):
    """Número de tramo (1-6). El 5 incluye el 40, igual que la clasificación «dura»."""
    if v < 6:
        return 1
    if v < 12:
        return 2
    if v < 20:
        return 3
    if v < 30:
        return 4
    if v <= 40:
        return 5
    return 6


def valor_de_texto(txt):
    """Primer número de un texto tipo «12,3 ºf», «15–21» o «0–5» (para el tramo usamos el máximo)."""
    nums = [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:,\d+)?", txt)]
    if not nums:
        return None
    return max(nums[:2])


# ---------------------------------------------------------------- provincias
REG_NOMBRE = {r["slug"]: r["nombre"] for r in REGIONES}
PROV_REG = {
    "01": "pais-vasco", "20": "pais-vasco", "48": "pais-vasco",
    "02": "castilla-la-mancha", "13": "castilla-la-mancha", "16": "castilla-la-mancha", "19": "castilla-la-mancha", "45": "castilla-la-mancha",
    "03": "comunitat-valenciana", "12": "comunitat-valenciana", "46": "comunitat-valenciana",
    "04": "andalucia", "11": "andalucia", "14": "andalucia", "18": "andalucia", "21": "andalucia", "23": "andalucia", "29": "andalucia", "41": "andalucia",
    "05": "castilla-y-leon", "09": "castilla-y-leon", "24": "castilla-y-leon", "34": "castilla-y-leon", "37": "castilla-y-leon",
    "40": "castilla-y-leon", "42": "castilla-y-leon", "47": "castilla-y-leon", "49": "castilla-y-leon",
    "06": "extremadura", "10": "extremadura", "07": "illes-balears",
    "08": "cataluna", "17": "cataluna", "25": "cataluna", "43": "cataluna",
    "15": "galicia", "27": "galicia", "32": "galicia", "36": "galicia",
    "22": "aragon", "44": "aragon", "50": "aragon", "26": "la-rioja", "28": "comunidad-de-madrid",
    "30": "region-de-murcia", "31": "navarra", "33": "asturias", "35": "canarias", "38": "canarias", "39": "cantabria",
}
CAPITAL = {  # código -> slug de la capital (en datos_ciudades o datos_municipios)
    "01": "vitoria-gasteiz", "02": "albacete", "03": "alicante", "04": "almeria", "05": "avila", "06": "badajoz",
    "07": "palma-de-mallorca", "08": "barcelona", "09": "burgos", "10": "caceres", "11": "cadiz", "12": "castellon",
    "13": "ciudad-real", "14": "cordoba", "15": "a-coruna", "16": "cuenca", "17": "girona", "18": "granada",
    "19": "guadalajara", "20": "san-sebastian", "21": "huelva", "22": "huesca", "23": "jaen", "24": "leon",
    "25": "lleida", "26": "logrono", "27": "lugo", "28": "madrid", "29": "malaga", "30": "murcia", "31": "pamplona",
    "32": "ourense", "33": "oviedo", "34": "palencia", "35": "las-palmas-de-gran-canaria", "36": "pontevedra",
    "37": "salamanca", "38": "santa-cruz-de-tenerife", "39": "santander", "40": "segovia", "41": "sevilla",
    "42": "soria", "43": "tarragona", "44": "teruel", "45": "toledo", "46": "valencia", "47": "valladolid",
    "48": "bilbao", "49": "zamora", "50": "zaragoza",
}
# Provincia de cada ciudad con página propia (datos_ciudades.py)
CIUDAD_PROV = {
    "castellon": "12", "valencia": "46", "hospitalet-de-llobregat": "08", "elche": "03", "murcia": "30", "albacete": "02",
    "barcelona": "08", "alcoy": "03", "palma-de-mallorca": "07", "benidorm": "03", "santander": "39", "oviedo": "33",
    "zaragoza": "50", "alicante": "03", "almeria": "04", "santa-cruz-de-tenerife": "38", "pamplona": "31", "cartagena": "30",
    "sevilla": "41", "granada": "18", "gijon": "33", "malaga": "29", "valladolid": "47", "bilbao": "48", "cordoba": "14",
    "san-sebastian": "20", "las-palmas-de-gran-canaria": "35", "madrid": "28", "burgos": "09", "a-coruna": "15", "vigo": "36",
    "torrent": "46", "reus": "43", "tarragona": "43", "jaen": "23", "sabadell": "08", "terrassa": "08",
    "jerez-de-la-frontera": "11", "girona": "17", "lleida": "25", "vitoria-gasteiz": "01", "logrono": "26", "badalona": "08",
    "leon": "24", "mostoles": "28", "alcala-de-henares": "28", "huelva": "21", "badajoz": "06", "salamanca": "37",
}
# Coordenadas en el mapa (sistema del JSON, 1000 de ancho) de las ciudades que no trae el JSON.
# Calculadas con una cónica conforme ajustada a las 31 ciudades que sí trae (error medio ~2 px).
_LL = {
    "torrent": (39.4371, -0.4655), "reus": (41.1561, 1.1069), "tarragona": (41.1189, 1.2445), "jaen": (37.7796, -3.7849),
    "sabadell": (41.5433, 2.1094), "terrassa": (41.5632, 2.0089), "jerez-de-la-frontera": (36.6850, -6.1261),
    "girona": (41.9794, 2.8214), "lleida": (41.6176, 0.6200), "vitoria-gasteiz": (42.8467, -2.6716), "logrono": (42.4627, -2.4450),
    "badalona": (41.4500, 2.2474), "leon": (42.5987, -5.5671), "mostoles": (40.3223, -3.8649),
    "alcala-de-henares": (40.4819, -3.3635), "huelva": (37.2614, -6.9447), "badajoz": (38.8794, -6.9707),
    "salamanca": (40.9701, -5.6635),
}
_JSON_CIUDAD = {  # slug -> nombre en geo["cities"]
    "madrid": "Madrid", "barcelona": "Barcelona", "valencia": "Valencia", "sevilla": "Sevilla", "zaragoza": "Zaragoza",
    "malaga": "Málaga", "murcia": "Murcia", "palma-de-mallorca": "Palma", "las-palmas-de-gran-canaria": "Las Palmas",
    "bilbao": "Bilbao", "alicante": "Alicante", "cordoba": "Córdoba", "valladolid": "Valladolid", "vigo": "Vigo",
    "gijon": "Gijón", "hospitalet-de-llobregat": "L'Hospitalet", "a-coruna": "A Coruña", "granada": "Granada",
    "elche": "Elche", "oviedo": "Oviedo", "cartagena": "Cartagena", "santa-cruz-de-tenerife": "Santa Cruz de Tenerife",
    "pamplona": "Pamplona", "almeria": "Almería", "san-sebastian": "San Sebastián", "santander": "Santander",
    "burgos": "Burgos", "castellon": "Castellón", "albacete": "Albacete", "benidorm": "Benidorm", "alcoy": "Alcoy",
}


def _lcc(lat, lon, lat1=40.0, lat2=50.0, lon0=0.0, lat0=40.0):
    f1, f2, f0 = map(math.radians, (lat1, lat2, lat0))
    f, l, l0 = math.radians(lat), math.radians(lon), math.radians(lon0)
    n = math.log(math.cos(f1) / math.cos(f2)) / math.log(math.tan(math.pi / 4 + f2 / 2) / math.tan(math.pi / 4 + f1 / 2))
    F = math.cos(f1) * math.tan(math.pi / 4 + f1 / 2) ** n / n
    rho, rho0 = F / math.tan(math.pi / 4 + f / 2) ** n, F / math.tan(math.pi / 4 + f0 / 2) ** n
    return rho * math.sin(n * (l - l0)), rho0 - rho * math.cos(n * (l - l0))


_AJUSTE_LL = {  # lat/lon de las ciudades del JSON (para ajustar la proyección)
    "Madrid": (40.4168, -3.7038), "Barcelona": (41.3874, 2.1686), "Valencia": (39.4699, -0.3763), "Sevilla": (37.3891, -5.9845),
    "Zaragoza": (41.6488, -0.8891), "Málaga": (36.7213, -4.4214), "Murcia": (37.9922, -1.1307), "Palma": (39.5696, 2.6502),
    "Bilbao": (43.2630, -2.9350), "Alicante": (38.3452, -0.4810), "Córdoba": (37.8882, -4.7794), "Valladolid": (41.6523, -4.7245),
    "Vigo": (42.2406, -8.7207), "Gijón": (43.5322, -5.6611), "L'Hospitalet": (41.3596, 2.0997), "A Coruña": (43.3623, -8.4115),
    "Granada": (37.1773, -3.5986), "Elche": (38.2669, -0.6983), "Oviedo": (43.3619, -5.8494), "Cartagena": (37.6257, -0.9966),
    "Pamplona": (42.8125, -1.6458), "Almería": (36.8340, -2.4637), "San Sebastián": (43.3183, -1.9812),
    "Santander": (43.4623, -3.8100), "Burgos": (42.3439, -3.6969), "Castellón": (39.9864, -0.0513),
    "Albacete": (38.9943, -1.8585), "Benidorm": (38.5411, -0.1225), "Alcoy": (38.6985, -0.4741),
}


def _ajusta():
    """Mínimos cuadrados (afín) de la cónica a las coordenadas del JSON. Sin numpy."""
    filas = [(*_lcc(*ll), 1.0) for ll in _AJUSTE_LL.values()]
    dest = [GEO["cities"][k] for k in _AJUSTE_LL]
    # normal equations 3x3 para x e y
    ata = [[sum(f[i] * f[j] for f in filas) for j in range(3)] for i in range(3)]

    def resuelve(b):
        m = [row[:] + [bb] for row, bb in zip(ata, b)]
        for c in range(3):
            p = max(range(c, 3), key=lambda r: abs(m[r][c]))
            m[c], m[p] = m[p], m[c]
            for r in range(3):
                if r != c:
                    k = m[r][c] / m[c][c]
                    m[r] = [a - k * bb for a, bb in zip(m[r], m[c])]
        return [m[i][3] / m[i][i] for i in range(3)]

    cx = resuelve([sum(f[i] * d[0] for f, d in zip(filas, dest)) for i in range(3)])
    cy = resuelve([sum(f[i] * d[1] for f, d in zip(filas, dest)) for i in range(3)])
    return cx, cy


_CX, _CY = _ajusta()


def punto_ciudad(slug):
    """(x, y) de la ciudad en el sistema del JSON."""
    if slug in _JSON_CIUDAD:
        x, y = GEO["cities"][_JSON_CIUDAD[slug]]
        dx, dy = TRASLADO.get(CIUDAD_PROV.get(slug), (0.0, 0.0))
        return (x + dx, y + dy)
    if slug in _LL:
        u, v = _lcc(*_LL[slug])
        return (_CX[0] * u + _CX[1] * v + _CX[2], _CY[0] * u + _CY[1] * v + _CY[2])
    return None


# ---------------------------------------------------------------- datos por provincia
_PAGINAS = {p.read_text(encoding="utf-8").split("-->")[0].replace("<!--path: ", "").strip()
            for p in (AQUI / "contenido").glob("c-*.html")}
_COD = {p["n"]: p["id"] for p in GEO["prov"]}


def _municipios():
    """slug -> dict(nombre, v, txt, prov, href). Las ciudades con página mandan sobre MUNIS."""
    out = {}
    for m in MUNIS:
        cod = _COD.get(m["prov"])
        assert cod, f"Provincia desconocida en datos_municipios: {m['prov']}"
        ruta = f"dureza-agua-{m['slug']}.html"
        out[m["slug"]] = dict(nombre=m["nombre"], v=m["v"], txt=m.get("txt") or num(m["v"]), prov=cod,
                              href=ruta if ruta in _PAGINAS else None)
    for c in CIUDADES:
        ruta = f"dureza-agua-{c[4]}.html"
        out[c[4]] = dict(nombre=c[0], v=c[1], txt=c[2], prov=CIUDAD_PROV[c[4]], href=ruta if ruta in _PAGINAS else None)
    return out


MUNI = _municipios()


def _provincias():
    out = {}
    for p in GEO["prov"]:
        cod = p["id"]
        if cod not in CAPITAL:
            continue
        cap = MUNI[CAPITAL[cod]]
        reg = PROV_REG[cod]
        lista = sorted((m for m in MUNI.values() if m["prov"] == cod), key=lambda m: -m["v"])
        out[cod] = dict(cod=cod, nombre=p["n"], reg=reg, reg_nombre=REG_NOMBRE[reg], cap=cap, lista=lista,
                        href=cap["href"] or f"dureza-agua-{reg}.html")
    return out


PROV = _provincias()


def prov_de_ciudad(slug):
    return CIUDAD_PROV.get(slug) or (MUNI.get(slug) or {}).get("prov")


def resumen_espana():
    caps = [p["cap"] for p in PROV.values()]
    dura = max(caps, key=lambda c: c["v"])
    blanda = min(caps, key=lambda c: c["v"])
    return dict(n=len(caps), mediana=statistics.median(c["v"] for c in caps), dura=dura, blanda=blanda,
                municipios=len(MUNI))


# ---------------------------------------------------------------- geometría
def _anillos(d):
    out, cur = [], []
    for cmd, x, y in re.findall(r"([MLZ])\s*(?:(-?[\d.]+),(-?[\d.]+))?", d):
        if cmd == "M":
            if cur:
                out.append(cur)
            cur = [(float(x), float(y))]
        elif cmd == "L":
            cur.append((float(x), float(y)))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def _area(r):
    return abs(sum(r[i][0] * r[(i + 1) % len(r)][1] - r[(i + 1) % len(r)][0] * r[i][1] for i in range(len(r)))) / 2


def _rdp(pts, eps):
    if len(pts) < 3:
        return pts
    (ax, ay), (bx, by) = pts[0], pts[-1]
    dx, dy = bx - ax, by - ay
    L = math.hypot(dx, dy)
    dmax, idx = -1, 0
    for i in range(1, len(pts) - 1):
        px, py = pts[i]
        dd = abs(dy * px - dx * py + bx * ay - by * ax) / L if L else math.hypot(px - ax, py - ay)
        if dd > dmax:
            dmax, idx = dd, i
    if dmax > eps:
        return _rdp(pts[:idx + 1], eps)[:-1] + _rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


K = 2  # coordenadas enteras al doble de escala
# Canarias se acerca a la península (el recuadro original dejaba mucho mar vacío).
TRASLADO = {"35": (240.0, 0.0), "38": (240.0, 0.0)}


def anillos_prov(cod):
    dx, dy = TRASLADO.get(cod, (0.0, 0.0))
    d = next(p["d"] for p in GEO["prov"] if p["id"] == cod)
    return [[(x + dx, y + dy) for x, y in r] for r in _anillos(d)]


def _ruta(cod, eps=0.9, amin=1.0):
    out = []
    for r in anillos_prov(cod):
        if _area(r) < amin:
            continue
        i = max(range(len(r)), key=lambda k: (r[k][0] - r[0][0]) ** 2 + (r[k][1] - r[0][1]) ** 2)
        s = _rdp(r[:i + 1], eps)[:-1] + _rdp(r[i:] + [r[0]], eps)[:-1]
        if len(s) < 3:
            continue
        pts = [(round(x * K), round(y * K)) for x, y in s]
        px, py = pts[0]
        seg = []
        for x, y in pts[1:]:
            if (x, y) != (px, py):
                seg.append(f"{x - px} {y - py}")
                px, py = x, y
        out.append(f"M{pts[0][0]} {pts[0][1]}l" + " ".join(seg).replace(" -", "-") + "z")
    return "".join(out)


RUTAS = {p["id"]: _ruta(p["id"]) for p in GEO["prov"] if p["id"] != "54"}  # sin Gibraltar


def _caja(cods):
    xs, ys = [], []
    for c in cods:
        for r in anillos_prov(c):
            xs += [x for x, _ in r]
            ys += [y for _, y in r]
    return min(xs), min(ys), max(xs), max(ys)


VIEWBOX = "408 136 1600 1448"  # toda España (con el recuadro de Canarias)
VB = tuple(int(x) for x in VIEWBOX.split())


# ---------------------------------------------------------------- piezas HTML
def _attr(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")


def svg(activa=None, region=None, pin=None, enfocable=True, ident="mapa"):
    """SVG del mapa. activa: código de provincia resaltada; region: slug de la comunidad que se
    destaca (el resto se atenúa); pin: (x, y, etiqueta) en coordenadas del JSON."""
    tab = "" if enfocable else ' tabindex="-1"'
    pvs = []
    for cod, d in RUTAS.items():
        p = PROV.get(cod)
        if not p:
            pvs.append(f'<path class="sd" d="{d}"><title>{_attr(next(x["n"] for x in GEO["prov"] if x["id"] == cod))}: sin datos</title></path>')
            continue
        cap = p["cap"]
        t = tipo(cap["v"])[0]
        cl = f"pv b{tramo(cap['v'])}"
        if cod == activa:
            cl += " on"
        if region and p["reg"] != region:
            cl += " fuera"
        etiqueta = f"{p['nombre']}: {cap['txt']} ºf en {cap['nombre']}, {t.lower()}"
        pvs.append(f'<a href="{p["href"]}" class="{cl}" data-p="{cod}" data-n="{_attr(p["nombre"])}" data-c="{_attr(cap["nombre"])}" '
                   f'data-v="{_attr(cap["txt"])}" data-t="{t}" data-b="{tramo(cap["v"])}" aria-label="{_attr(etiqueta)}"{tab}><path d="{d}"/></a>')
    extra = ""
    if pin:
        x, y = pin[0] * K, pin[1] * K
        etq = _attr(pin[2])
        izq = pin[0] > 820
        tx = -18 if izq else 18
        anchor = "end" if izq else "start"
        extra = (f'<g class="pin" transform="translate({x:.0f} {y:.0f})" aria-hidden="true"><circle r="26" class="pin-halo"/>'
                 f'<circle r="11" class="pin-punto"/><text x="{tx}" y="-16" text-anchor="{anchor}">{etq}</text></g>')
    return (f'<svg class="mapa-svg" viewBox="{VIEWBOX}" role="group" aria-label="Mapa de España por provincias, coloreado según la dureza del agua de cada capital" id="{ident}">'
            f'<g class="pvs">{"".join(pvs)}</g>'
            f'<path class="marco" d="M420 1296H1207V1584"/>'
            f'<path class="hl" d=""/><path class="sel" d="{RUTAS[activa] if activa in RUTAS else ""}"/>{extra}</svg>')


def leyenda(compacta=False):
    """Leyenda en forma de regla: 6 tramos con su color y los 4 nombres de la OCU debajo."""
    anchos = []
    prev = 0
    for lim, _, _ in TRAMOS:
        fin = min(lim, ESCALA)
        anchos.append((fin - prev) / ESCALA * 100)
        prev = fin
    seg = "".join(f'<i class="b{i}" style="width:{w:.2f}%"></i>' for i, w in enumerate(anchos, 1))
    marcas = "".join(f'<span style="left:{min(lim, ESCALA) / ESCALA * 100:.2f}%">{lim}</span>' for lim, _, _ in TRAMOS[:-1])
    grupos = ('<span style="width:21.82%">Blanda</span><span style="width:32.73%">Medianamente dura</span>'
              '<span style="width:18.18%">Dura</span><span style="width:27.27%">Muy dura</span>')
    titulo = "" if compacta else '<p class="ley-t">Dureza del agua (ºf) en la red principal de cada capital</p>'
    return (f'<div class="ley-dureza">{titulo}<div class="ley-barra">{seg}</div><div class="ley-num"><span style="left:0">0</span>{marcas}'
            f'<span style="left:100%">ºf</span></div><div class="ley-grupos">{grupos}</div></div>')


def regla(v, txt, nombre, mediana):
    """Regla de 0 a 55 ºf con el valor de la ciudad y la mediana de España."""
    pos = min(v / ESCALA * 100, 100)
    med = mediana / ESCALA * 100
    anchos, prev = [], 0
    for lim, _, _ in TRAMOS:
        fin = min(lim, ESCALA)
        anchos.append((fin - prev) / ESCALA * 100)
        prev = fin
    seg = "".join(f'<i class="b{i}" style="width:{w:.2f}%"></i>' for i, w in enumerate(anchos, 1))
    lado = " der" if pos > 82 else (" izq" if pos < 14 else "")
    return (f'<div class="regla2" role="img" aria-label="{_attr(nombre)}: {txt} ºf en una escala de 0 a {ESCALA} ºf; la mediana de las ciudades analizadas es {num(mediana)} ºf.">'
            f'<div class="r2-barra">{seg}<span class="r2-med" style="left:{med:.1f}%"><em>Mediana · {num(mediana)} ºf</em></span>'
            f'<span class="r2-punto{lado}" style="left:{pos:.1f}%"><b>{_attr(nombre)} · {txt} ºf</b></span></div>'
            f'<div class="r2-et"><span>0 ºf · blanda</span><span>{ESCALA} ºf · muy dura</span></div></div>')


def datos_panel():
    """JSON con lo que necesita el panel del mapa (portada y hub)."""
    out = {}
    for cod, p in PROV.items():
        cap = p["cap"]
        out[cod] = dict(n=p["nombre"], r=p["reg_nombre"], rh=f"/dureza-agua-{p['reg']}", c=cap["nombre"], v=cap["txt"],
                        b=tramo(cap["v"]), t=tipo(cap["v"])[0], dh=num(cap["v"] * 0.56), d=descalc(cap["v"]),
                        h="/" + p["href"][:-5] if p["href"] else None,
                        m=[[m["nombre"], m["txt"], tramo(m["v"]), "/" + m["href"][:-5] if m["href"] else None] for m in p["lista"]])
    return json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def buscador_opciones():
    """Municipios para el buscador (los que tienen página primero)."""
    vistos = set()
    out = []
    for m in sorted(MUNI.values(), key=lambda m: (m["href"] is None, m["nombre"])):
        if m["nombre"] in vistos:
            continue
        vistos.add(m["nombre"])
        out.append(m)
    return out
