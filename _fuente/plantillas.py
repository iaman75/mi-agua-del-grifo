"""Diseño de las páginas de agua: cabecera con el resultado y el mapa (ciudad y comunidad),
mapa interactivo con panel (portada y página de ciudades), tabla de provincias, índice
lateral y colores de las barras según el tramo de dureza."""
import re, unicodedata

import mapa
import bloques_ciudad as bc
from bloques_ciudad import num, tipo, descalc
from datos_ciudades import CIUDADES


def _limpia(s):
    return re.sub(r"<[^>]+>", "", s).strip()


def _slug(s):
    s = unicodedata.normalize("NFD", _limpia(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]


def _saca(patron, html):
    m = re.search(patron, html, flags=re.S)
    if not m:
        return "", html
    return m.group(0), html[:m.start()] + html[m.end():]


def color(b):
    return mapa.TRAMOS[b - 1][2]


# ------------------------------------------------------------------ piezas comunes
def barras_por_tramo(html):
    """Las barras de dureza toman el color de su tramo (el mismo que en el mapa) y la leyenda
    antigua de 4 categorías se cambia por la regla de 6 tramos."""
    def rep(m):
        v = mapa.valor_de_texto(m.group(3))
        clase = f"b{mapa.tramo(v)}" if v is not None else m.group(1)
        return f'<div class="relleno {clase}" style="width:{m.group(2)}%">{m.group(3)}</div>'
    html = re.sub(r'<div class="relleno (c\d)" style="width:([\d.]+)%">([^<]+)</div>', rep, html)
    html = re.sub(r'<div class="leyenda"><span><i class="c1"></i>Blanda[^<]*</span>.*?</div>', mapa.leyenda(compacta=True), html, flags=re.S)
    return html


def indice_lateral(articulo):
    """Pone id a los h2 del artículo y devuelve (artículo, índice)."""
    vistos, items = set(), []

    def rep(m):
        attrs, texto = m.group(1) or "", m.group(2)
        ident = _slug(texto) or "seccion"
        while ident in vistos:
            ident += "-2"
        vistos.add(ident)
        items.append((ident, _limpia(texto)))
        if 'id="' in attrs:
            return m.group(0)
        return f'<h2{attrs} id="{ident}">{texto}</h2>'
    articulo = re.sub(r"<h2([^>]*)>(.*?)</h2>", rep, articulo, flags=re.S)
    if len(items) < 3:
        return articulo, ""
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return articulo, f'<nav class="toc" aria-label="En esta página"><p class="toc-t">En esta página</p><ol>{lis}</ol></nav>'


def _figura_mapa(activa=None, region=None, pin=None, caption=""):
    pin_html = ""
    if pin:
        x = (pin[0] * mapa.K - mapa.VB[0]) / mapa.VB[2] * 100
        y = (pin[1] * mapa.K - mapa.VB[1]) / mapa.VB[3] * 100
        lado = " izq" if x > 78 else ""
        pin_html = (f'<span class="mapa-pin{lado}" style="left:{x:.2f}%;top:{y:.2f}%" aria-hidden="true">'
                    f'<i></i><b>{pin[2]}</b></span>')
    return (f'<figure class="cv-mapa mapa-es"><div class="mapa-lienzo">{mapa.svg(activa=activa, region=region, enfocable=False)}{pin_html}</div>'
            f'{mapa.leyenda(compacta=True)}<figcaption>{caption}</figcaption></figure>')


# ------------------------------------------------------------------ página de ciudad
def ciudad(ruta, cuerpo, reg_nombre=None):
    """Devuelve el cuerpo de la página de ciudad con la nueva cabecera y el índice lateral."""
    c = bc.DATOS.get(ruta)
    if not c:
        return cuerpo
    nombre, v, txt, matiz, slug = c
    migas, cuerpo = _saca(r'<div class="migas">.*?</div>', cuerpo)
    h1, cuerpo = _saca(r"<h1>.*?</h1>", cuerpo)
    meta, cuerpo = _saca(r'<p class="meta">.*?</p>', cuerpo)
    t = tipo(v)[0]
    b = mapa.tramo(v)
    cod = mapa.prov_de_ciudad(slug)
    prov = mapa.PROV.get(cod, {}).get("nombre", "")
    kicker = f"Provincia de {prov}" + (f" · {reg_nombre}" if reg_nombre else "")
    detalle = matiz[0].upper() + matiz[1:] if matiz else "Red que abastece a más población"
    pin = mapa.punto_ciudad(slug)
    figura = _figura_mapa(activa=cod, pin=(pin[0], pin[1], bc.corto(nombre)) if pin else None,
                          caption='Dureza en la capital de cada provincia. Toca o pasa por encima de una provincia para ver el dato y ábrela para ver su página. '
                                  '<a href="dureza-agua-por-ciudad.html">Abrir el mapa completo</a>')
    hero = f'''<header class="cv-hero"><div class="contenedor cv-grid">
<div class="cv-intro">
{migas}
<p class="cv-kicker">{kicker}</p>
{h1}
<div class="cv-res"><div class="cv-num">{txt}<small>ºf</small></div>
<div class="cv-res-txt"><span class="cv-tipo"><i style="background:{color(b)}"></i>{t}</span><span class="cv-matiz">{detalle}</span></div></div>
{mapa.regla(v, txt, bc.corto(nombre), bc.MEDIANA)}
<dl class="cv-claves">
<div><dt><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4Z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/></svg>Ranking</dt><dd>{bc.puesto(c)}.º <small>de {bc.N}</small></dd><span>de la más dura a la más blanda</span></div>
<div><dt><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 8h16"/><circle cx="12" cy="14.5" r="3.5"/><path d="M8 5.5h.01M11 5.5h.01"/></svg>Lavavajillas</dt><dd>{bc.dh(c)} <small>ºdH</small></dd><span>ajuste recomendado</span></div>
<div><dt><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11Z"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5"/></svg>Descalcificador</dt><dd class="txt">{descalc(v)}</dd><span>según esta dureza</span></div>
</dl>
{meta}
</div>
{figura}
</div></header>
'''
    art, resto = _saca(r'<article class="articulo">.*?</article>', cuerpo)
    art = art.replace('<article class="articulo">', '<article class="articulo ciudad">', 1)
    art, toc = indice_lateral(art)
    lateral = (f'<aside class="cv-lateral">{toc}<div class="cv-otra"><p class="toc-t">¿Otra ciudad?</p>'
               f'<a class="boton sec" href="dureza-agua-por-ciudad.html">Ver el mapa de España</a></div></aside>')
    return hero + f'<div class="contenedor cv-cuerpo">{art}{lateral}</div>\n' + resto.strip() + "\n"


def relacionados(ruta, todas):
    """Ciudades con un agua parecida (lista) e índice de todas las ciudades con su dureza."""
    c = bc.DATOS.get(ruta)
    parecidas = ""
    if c:
        cerca = sorted((x for x in CIUDADES if x is not c), key=lambda x: abs(x[1] - c[1]))[:4]
        filas = "".join(
            f'<li><a href="dureza-agua-{x[4]}.html"><i style="background:{color(mapa.tramo(x[1]))}"></i>'
            f'<span class="lc-n">{x[0]}</span><span class="lc-t">{tipo(x[1])[0]}</span><span class="lc-v">{x[2]} ºf</span></a></li>'
            for x in cerca)
        parecidas = f'<section><h2>Ciudades con un agua parecida</h2><ul class="lista-ciudades">{filas}</ul></section>'
    items = []
    for p, n in todas:
        if p == ruta:
            continue
        d = bc.DATOS.get(p)
        val = (f'<b><i style="background:{color(mapa.tramo(d[1]))}"></i>{d[2]}</b>') if d else ""
        items.append(f'<li><a href="{p}"><span>{n}</span>{val}</a></li>')
    return (f'<aside class="relacionados rel2"><div class="contenedor">{parecidas}'
            f'<section><h2>Dureza del agua en otras ciudades</h2><ul class="indice-ciudades">{"".join(items)}</ul>'
            '<p class="rel-mas"><a href="dureza-agua-por-ciudad.html"><strong>Ver el mapa y la tabla de todas las provincias →</strong></a></p></section>'
            '</div></aside>\n')


# ------------------------------------------------------------------ página de comunidad
def _caja_region(reg):
    """viewBox ajustado a la comunidad, con algo de contexto alrededor."""
    cods = [c for c, p in mapa.PROV.items() if p["reg"] == reg]
    x0, y0, x1, y1 = (v * mapa.K for v in mapa._caja(cods))
    w, h = x1 - x0, y1 - y0
    pad = max(w, h) * 0.1 + 24
    W, H = w + 2 * pad, h + 2 * pad
    minimo = 480
    if max(W, H) < minimo:
        f = minimo / max(W, H)
        W, H = W * f, H * f
    if W / H < 1.15:
        W = H * 1.15
    elif W / H > 1.7:
        H = W / 1.7
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return f"{cx - W / 2:.0f} {cy - H / 2:.0f} {W:.0f} {H:.0f}"


def region(slug, cuerpo, nombre):
    migas, cuerpo = _saca(r'<div class="migas">.*?</div>', cuerpo)
    h1, cuerpo = _saca(r"<h1>.*?</h1>", cuerpo)
    meta, cuerpo = _saca(r'<p class="meta">.*?</p>', cuerpo)
    datos, cuerpo = _saca(r'<div class="reg-datos">.*?</div>\s*</div>', cuerpo)
    stats = re.findall(r"<div><span>(.*?)</span><strong[^>]*>(.*?)</strong><em>(.*?)</em></div>", datos)
    claves = "".join(f"<div><dt>{a}</dt><dd>{b2}</dd><span>{c2}</span></div>" for a, b2, c2 in stats)
    svg = mapa.svg(region=slug, enfocable=False).replace(f'viewBox="{mapa.VIEWBOX}"', f'viewBox="{_caja_region(slug)}"')
    svg = re.sub(r'<path class="marco"[^>]*/>', "", svg)
    solo = " solo-reg" if slug == "canarias" else ""
    provs = [p for p in mapa.PROV.values() if p["reg"] == slug]
    caption = ("Dureza en la capital de cada provincia. " if len(provs) > 1 else "Dureza en la capital. ") + \
              'Toca o pasa por encima de una provincia para ver el dato. <a href="dureza-agua-por-ciudad.html">Abrir el mapa de España</a>'
    figura = (f'<figure class="cv-mapa mapa-es reg-mapa{solo}"><div class="mapa-lienzo">{svg}</div>'
              f'{mapa.leyenda(compacta=True)}<figcaption>{caption}</figcaption></figure>')
    hero = f'''<header class="cv-hero reg-hero"><div class="contenedor cv-grid">
<div class="cv-intro">
{migas}
<p class="cv-kicker">Comunidad autónoma · {len(provs)} provincia{"s" if len(provs) != 1 else ""}</p>
{h1}
<dl class="cv-claves reg">{claves}</dl>
{meta}
</div>
{figura}
</div></header>
'''
    art, resto = _saca(r'<article class="articulo region">.*?</article>', cuerpo)
    art, toc = indice_lateral(art)
    lateral = (f'<aside class="cv-lateral">{toc}<div class="cv-otra"><p class="toc-t">¿Otra zona?</p>'
               f'<a class="boton sec" href="dureza-agua-por-ciudad.html">Ver el mapa de España</a></div></aside>')
    return hero + f'<div class="contenedor cv-cuerpo">{art}{lateral}</div>\n' + resto.strip() + "\n"


# ------------------------------------------------------------------ portada y hub
def mapa_app():
    """Mapa interactivo con buscador y panel lateral."""
    r = mapa.resumen_espana()
    opciones = "".join(f'<option value="{m["nombre"]}">' for m in mapa.buscador_opciones())
    busca = [[m["nombre"], ("/" + m["href"][:-5]) if m["href"] else None, m["prov"]] for m in mapa.buscador_opciones()]
    import json
    datos = '{"p":' + mapa.datos_panel() + ',"b":' + json.dumps(busca, ensure_ascii=False, separators=(",", ":")) + "}"
    ejemplos = "".join(f'<li><button type="button" data-sel="{cod}">{mapa.PROV[cod]["nombre"]}</button></li>'
                       for cod in ("28", "08", "46", "41", "48", "29"))
    dura, blanda = r["dura"], r["blanda"]
    return f'''<div class="mapa-es mapa-app">
<div class="ma-mapa">
<form class="mapa-busca" role="search"><label for="busca-mun">Busca tu ciudad o pueblo</label>
<div class="mb-fila"><input id="busca-mun" list="lista-mun" placeholder="Por ejemplo: Getafe, Reus, Lorca…" autocomplete="off"><button class="boton" type="submit">Buscar</button></div>
<datalist id="lista-mun">{opciones}</datalist><p class="mb-aviso" aria-live="polite"></p></form>
<div class="mapa-lienzo">{mapa.svg(ident="mapa-espana")}</div>
{mapa.leyenda()}
</div>
<aside class="mapa-panel" aria-live="polite">
<span class="mp-reg">España</span>
<h3 class="mp-nom">Elige una provincia</h3>
<p class="mp-intro">Cada provincia toma el color de la dureza del agua de su capital. Haz clic en el mapa para ver el dato, los municipios analizados y qué hacer con tu agua.</p>
<dl class="mp-datos">
<dt>Capital con el agua más dura</dt><dd><a href="{dura["href"]}">{bc.corto(dura["nombre"])}</a> · {dura["txt"]} ºf</dd>
<dt>Capital con el agua más blanda</dt><dd>{bc.corto(blanda["nombre"])} · {blanda["txt"]} ºf</dd>
<dt>Mediana de las 50 capitales</dt><dd>{num(r["mediana"])} ºf</dd>
<dt>Municipios analizados</dt><dd>{r["municipios"]}</dd>
</dl>
<p class="mp-sub">Empieza por</p>
<ul class="mp-ej">{ejemplos}</ul>
</aside>
<script type="application/json" class="mapa-datos">{datos}</script>
</div>'''


def tabla_provincias():
    filas = []
    for p in sorted(mapa.PROV.values(), key=lambda p: -p["cap"]["v"]):
        cap = p["cap"]
        b = mapa.tramo(cap["v"])
        nom_cap = f'<a href="{cap["href"]}">{cap["nombre"]}</a>' if cap["href"] else cap["nombre"]
        filas.append(f'<tr><td><strong>{p["nombre"]}</strong></td><td>{nom_cap}</td>'
                     f'<td data-v="{cap["v"]}"><span class="valor"><i style="background:{color(b)}"></i>{cap["txt"]} ºf</span></td>'
                     f'<td>{tipo(cap["v"])[0]}</td><td><a href="dureza-agua-{p["reg"]}.html">{p["reg_nombre"]}</a></td></tr>')
    return ('<div class="tabla-scroll"><table class="tabla-prov ordenable"><thead><tr>'
            '<th data-orden="txt">Provincia</th><th data-orden="txt">Capital</th><th data-orden="num" aria-sort="descending">Dureza</th>'
            '<th>Tipo de agua</th><th data-orden="txt">Comunidad</th></tr></thead><tbody>' + "".join(filas) + "</tbody></table></div>")


def mapa_portada():
    return _figura_mapa(caption='Cada provincia, con la dureza del agua de su capital. Toca o pasa por encima de una provincia y ábrela para ver su página. '
                                '<a href="dureza-agua-por-ciudad.html"><strong>Abrir el mapa interactivo →</strong></a>').replace(
        'class="cv-mapa mapa-es"', 'class="cv-mapa mapa-es hero-mapa"', 1)


DINAMICOS = {
    "app": mapa_app,
    "tabla-provincias": tabla_provincias,
    "portada": mapa_portada,
    "leyenda": lambda: '<div class="ley-grande">' + mapa.leyenda(compacta=True) + "</div>",
}
