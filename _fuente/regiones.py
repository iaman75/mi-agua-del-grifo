"""Genera una página por comunidad autónoma (_fuente/contenido/r-<slug>.html).
Datos: datos_ciudades.py (ciudades con página propia) y datos_municipios.py (municipios
consultados en el SINAC). Texto propio: regiones_texto.py.
Uso: python3 _fuente/regiones.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from datos_ciudades import CIUDADES
from datos_municipios import MUNIS, REGION_CIUDAD, FECHA_TXT, FECHA_ISO
from regiones_texto import REGIONES
from bloques_ciudad import num, tipo, descalc
from mapa import tramo

OUT = pathlib.Path(__file__).resolve().parent / "contenido"
PAGINAS = {p.read_text(encoding="utf-8").split("-->")[0].replace("<!--path: ", "").strip()
           for p in OUT.glob("c-*.html")}
ESC = 55


def filas_region(reg):
    """(nombre, valor ºf, texto, red/matiz, fecha, ruta o None, población red, calculada)"""
    out = []
    for c in CIUDADES:
        if REGION_CIUDAD.get(c[4]) == reg:
            out.append(dict(nombre=c[0], v=c[1], txt=c[2], red=c[3] or "red principal", fecha="",
                            ruta=f"dureza-agua-{c[4]}.html", hab=None, calc=False, prov=""))
    for m in MUNIS:
        if m["reg"] == reg:
            ruta = f"dureza-agua-{m['slug']}.html"
            out.append(dict(nombre=m["nombre"], v=m["v"], txt=m.get("txt") or num(m["v"]), red=m["red"],
                            fecha=m["fecha"], ruta=ruta if ruta in PAGINAS else None, hab=m.get("hab"),
                            calc=m.get("calc", False), prov=m.get("prov", "")))
    return sorted(out, key=lambda x: -x["v"])


def lavav(v):
    d = v * 0.56
    return "el mínimo" if d < 4 else f"{num(round(d))} ºdH"


def enlace(f):
    return f'<a href="{f["ruta"]}">{f["nombre"]}</a>' if f["ruta"] else f["nombre"]


def grafico(filas):
    lin = []
    for f in filas:
        c = f"b{tramo(f['v'])}"
        x = min(f["v"], ESC) / ESC * 100
        lin.append(f'<li><span class="lp-nom">{enlace(f)}</span><span class="lp-pista">'
                   f'<i class="lp-linea {c}" style="width:{x:.1f}%"></i><b class="lp-punto {c}" style="left:{x:.1f}%"></b></span>'
                   f'<span class="lp-val t-{c}">{f["txt"]} ºf</span></li>')
    return ('<figure class="lollipop"><ul>' + "".join(lin) + '</ul>'
            '<div class="lp-eje"><span style="left:0">0</span><span style="left:21.8%">12</span><span style="left:54.5%">30</span><span style="left:72.7%">40</span><span style="left:100%">55 ºf</span></div>'
            '<figcaption>Dureza de la red de referencia de cada municipio (la que abastece a más población), en grados franceses.</figcaption></figure>')


def tarjetas(filas):
    out = []
    for f in filas:
        t, c = tipo(f["v"])[0], f"b{tramo(f['v'])}"
        tag = "a" if f["ruta"] else "div"
        href = f' href="{f["ruta"]}"' if f["ruta"] else ""
        mas = '<span class="mt-mas">Ver la página →</span>' if f["ruta"] else f'<span class="mt-red">{f["red"]}</span>'
        out.append(f'<{tag} class="mt {c}"{href}><span class="mt-num">{f["txt"]}<small> ºf</small></span>'
                   f'<span class="mt-nom">{f["nombre"]}</span><span class="mt-tipo">{t}</span>{mas}</{tag}>')
    return '<div class="mtarjetas">' + "".join(out) + '</div>'


def tabla(filas):
    rows = []
    for f in filas:
        t, c = tipo(f["v"])[0], f"b{tramo(f['v'])}"
        fecha = f["fecha"] or "ver página"
        nota = " *" if f["calc"] else ""
        rows.append(f'<tr><td>{enlace(f)}</td><td>{f["red"]}</td><td><strong>{f["txt"]} ºf</strong>{nota}</td>'
                    f'<td><span class="pild {c}">{t}</span></td><td>{lavav(f["v"])}</td><td>{fecha}</td></tr>')
    return ('<div class="tabla-scroll"><table class="tabla-reg"><thead><tr><th>Municipio</th><th>Red de referencia</th>'
            '<th>Dureza</th><th>Tipo</th><th>Lavavajillas</th><th>Análisis</th></tr></thead><tbody>'
            + "".join(rows) + '</tbody></table></div>')


def faq(r, filas):
    dura, blanda = filas[0], filas[-1]
    qs = list(r["preguntas"])
    if len(filas) > 2 and not any("más dura" in q for q, _ in qs):
        qs.insert(0, (f"¿Qué ciudad tiene el agua más dura {r['en']}?",
                      f"De los {len(filas)} municipios que analizamos, {dura['nombre']}, con {dura['txt']} ºf en su red de referencia. "
                      f"La más blanda es {blanda['nombre']}, con {blanda['txt']} ºf."))
    html = "".join(f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs)
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}
    return (f'<h2>Preguntas frecuentes</h2><div class="faq">{html}</div>'
            f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>')


def pagina(r):
    filas = filas_region(r["slug"])
    dura, blanda = filas[0], filas[-1]
    n = len(filas)
    con_pag = sum(1 for f in filas if f["ruta"])
    duras = sum(1 for f in filas if f["v"] >= 30)
    title = f"Dureza del agua en {r['nombre']}: {n} municipios con datos oficiales (2026)"
    desc = (f"¿El agua es dura {r['en']}? Dureza del agua del grifo en {n} municipios, de {blanda['nombre']} "
            f"({blanda['txt']} ºf) a {dura['nombre']} ({dura['txt']} ºf), con los análisis del SINAC. Por qué y qué hacer.")
    calc = any(f["calc"] for f in filas)
    zonas = "".join(f'<div class="zona"><h3>{a}</h3><p>{b}</p></div>' for a, b in r["zonas"])
    otras = "".join(f'<a href="dureza-agua-{x["slug"]}.html">{x["nombre"]}</a>' for x in REGIONES if x is not r)
    cuerpo = f"""<!--path: dureza-agua-{r['slug']}.html-->
<!--title: {title}-->
<!--desc: {desc}-->
<!--tipo: articulo-->
<!--fecha: {FECHA_ISO}-->
<!--mod: 2026-12-28-->

<article class="articulo region">
<div class="migas"><a href="index.html">Inicio</a> › <a href="dureza-agua-por-ciudad.html">Dureza por ciudad</a> › {r['nombre']}</div>
<h1>Dureza del agua en {r['nombre']}, municipio a municipio</h1>
<p class="meta">Actualizado el {FECHA_TXT} · Por Ismael · Datos: SINAC, Ministerio de Sanidad</p>
<div class="reg-datos">
<div><span>Más dura</span><strong class="t-b{tramo(dura['v'])}">{num(dura['v'])} ºf</strong><em>{dura['nombre']}</em></div>
<div><span>Más blanda</span><strong class="t-b{tramo(blanda['v'])}">{num(blanda['v'])} ºf</strong><em>{blanda['nombre']}</em></div>
<div><span>Municipios</span><strong>{n}</strong><em>{duras} con agua dura</em></div>
</div>
<p class="entradilla">{r['intro']}</p>
{grafico(filas)}
<h2>¿Por qué el agua es así {r['en']}?</h2>
{r['porque']}
<h2>Municipio por municipio</h2>
<p>Cada tarjeta muestra la dureza de la red que abastece a más población del municipio.{' Las que tienen página propia llevan el detalle de todas sus redes.' if con_pag else ''}</p>
{tarjetas(filas)}
<h2>Tabla con los datos oficiales</h2>
{tabla(filas)}
<p class="nota-tabla">Fuente: SINAC, Ministerio de Sanidad (consulta del {FECHA_TXT}). Red de referencia: la que abastece a más población del municipio. Lavavajillas: dureza en grados alemanes (ºdH), 1 ºf = 0,56 ºdH.{' * Dureza calculada a partir del calcio y el magnesio del mismo análisis, porque la red no publica la dureza total.' if calc else ''} Clasificación según la escala de la OCU. Si tu municipio no está, consúltalo en el SINAC como explicamos en <a href="como-saber-la-dureza-del-agua-de-mi-casa.html">cómo saber la dureza del agua de tu casa</a>.</p>
<h2>Qué hacer según tu zona</h2>
<div class="zonas">{zonas}</div>
<p>Para pasar el dato a la unidad de tu lavavajillas o calcular si te compensa un descalcificador, usa la <a href="calculadora-dureza-agua.html">calculadora de dureza</a>. Y si quieres comparar con el resto de España, mira el <a href="ranking-dureza-agua-espana.html">ranking de ciudades</a>.</p>
{faq(r, filas)}
<div class="fuentes"><strong>Fuentes:</strong> Ministerio de Sanidad, <a href="https://sinacv2.sanidad.gob.es/SinacV2/Index.do" rel="nofollow noopener">SINAC</a> (consulta del {FECHA_TXT}); OCU, <a href="https://www.ocu.org/vivienda-y-energia/equipamiento-hogar/informe/dureza-del-agua" rel="nofollow noopener">Dureza del agua</a>. Cómo elegimos cada dato: <a href="metodologia.html">metodología</a>.</div>
</article>
<aside class="relacionados"><h2>Otras comunidades</h2><div class="chips">{otras}</div></aside>
"""
    (OUT / f"r-{r['slug']}.html").write_text(cuerpo, encoding="utf-8")
    return r["slug"], n


def indice():
    """Rejilla de comunidades para el hub y la portada (inc/comunidades.html)."""
    out = []
    for r in sorted(REGIONES, key=lambda r: r["nombre"]):
        f = filas_region(r["slug"])
        lo, hi = f[-1], f[0]
        a, b = min(lo["v"], ESC) / ESC * 100, min(hi["v"], ESC) / ESC * 100
        out.append(f'<a class="comu" href="dureza-agua-{r["slug"]}.html"><span class="comu-nom">{r["nombre"]}</span>'
                   f'<span class="comu-rango"><i style="left:{a:.1f}%;width:{max(b - a, 2):.1f}%"></i></span>'
                   f'<span class="comu-txt">{num(lo["v"])}–{num(hi["v"])} ºf · {len(f)} municipio{"s" if len(f) != 1 else ""}</span></a>')
    html = ('<div class="comus">' + "".join(out) + '</div>'
            '<p class="comus-ley"><span>0 ºf, blanda</span><span>barra: de la red más blanda a la más dura</span><span>55 ºf, muy dura</span></p>\n')
    (OUT / "inc" / "comunidades.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    for r in REGIONES:
        print(*pagina(r))
    indice()
