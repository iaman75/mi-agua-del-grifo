"""Bloques propios de cada página de ciudad, calculados con datos_ciudades.py:
ficha rápida, comparativa con las ciudades vecinas del ranking, preguntas frecuentes
y enlaces a ciudades con un agua parecida. Así cada página tiene contenido y gráficos
que solo existen en ella."""
from datos_ciudades import CIUDADES

DATOS = {f"dureza-agua-{c[4]}.html": c for c in CIUDADES}
ORDEN = sorted(CIUDADES, key=lambda c: -c[1])
N = len(CIUDADES)
MEDIANA = sorted(c[1] for c in CIUDADES)[N // 2]
ESCALA = 55  # ºf al final de la escala


def num(x):
    return (f"{x:.0f}" if abs(x - round(x)) < 0.05 else f"{x:.1f}").replace(".", ",")


def tipo(v):
    if v < 12:
        return "Blanda", "c1"
    if v < 30:
        return "Medianamente dura", "c2"
    if v <= 40:
        return "Dura", "c3"
    return "Muy dura", "c4"


def descalc(v):
    if v < 12:
        return "No hace falta"
    if v < 20:
        return "Casi nunca compensa"
    if v < 30:
        return "Depende de tu casa"
    if v <= 40:
        return "Suele compensar"
    return "Casi siempre compensa"


def dh(c):
    txt = c[2]
    if "–" in txt:
        a, b = [float(x.replace(",", ".")) for x in txt.split("–")]
        return f"{num(a * 0.56)}–{num(b * 0.56)}"
    return num(c[1] * 0.56)


def corto(nom):
    for x in (" de Gran Canaria", " de Tenerife", " de la Plana", " de Llobregat", " de Mallorca"):
        nom = nom.replace(x, "")
    return nom


def puesto(c):
    return [x[4] for x in ORDEN].index(c[4]) + 1


def ficha(ruta):
    c = DATOS.get(ruta)
    if not c:
        return ""
    nom, v, txt = c[0], c[1], c[2]
    t, cl = tipo(v)
    pos = min(v / ESCALA * 100, 100)
    med = MEDIANA / ESCALA * 100
    return f'''<section class="ficha" aria-label="Ficha rápida del agua de {nom}">
<div class="ficha-datos">
<div class="dato"><span class="dato-et">Dureza</span><strong class="dato-num t-{cl}">{txt} <small>ºf</small></strong><span>{t}</span></div>
<div class="dato"><span class="dato-et">Ranking</span><strong class="dato-num">{puesto(c)}<small> de {N}</small></strong><span>de la más dura a la más blanda</span></div>
<div class="dato"><span class="dato-et">Lavavajillas</span><strong class="dato-num">{dh(c)} <small>ºdH</small></strong><span>ajuste recomendado</span></div>
<div class="dato"><span class="dato-et">Descalcificador</span><strong class="dato-txt">{descalc(v)}</strong><span>según esta dureza</span></div>
</div>
<div class="regla" role="img" aria-label="{nom}: {txt} ºf en una escala de 0 a {ESCALA} ºf. La mediana de las {N} ciudades es {num(MEDIANA)} ºf.">
<div class="regla-barra"><span class="regla-med" style="left:{med:.1f}%"><i>Mediana España · {num(MEDIANA)} ºf</i></span><span class="regla-punto{" der" if pos > 85 else " izq" if pos < 12 else ""}" style="left:{pos:.1f}%"><b>{corto(nom)}</b></span></div>
<div class="regla-et"><span>0 ºf · blanda</span><span>{ESCALA} ºf · muy dura</span></div>
</div>
</section>
'''


def comparativa(ruta):
    c = DATOS.get(ruta)
    if not c:
        return ""
    i = puesto(c) - 1
    ini = min(max(0, i - 2), N - 5)
    vecinas = ORDEN[ini:ini + 5]
    filas = []
    for x in vecinas:
        nombre = f"<strong>{corto(x[0])}</strong>" if x is c else f'<a href="dureza-agua-{x[4]}.html">{corto(x[0])}</a>'
        clase = " actual" if x is c else ""
        filas.append(f'<div class="barra{clase}"><span>{nombre}</span><div class="pista">'
                     f'<div class="relleno {tipo(x[1])[1]}" style="width:{max(x[1] / ESCALA * 100, 7):.1f}%">{x[2]}</div></div></div>')
    mas_blandas = sum(1 for x in CIUDADES if x[1] < c[1])
    if mas_blandas:
        frase = f"El agua de {c[0]} tiene más cal que la de {mas_blandas} de las {N} ciudades que analizamos"
    else:
        frase = f"El agua de {c[0]} es la más blanda de las {N} ciudades que analizamos"
    rel = c[1] / MEDIANA
    if rel >= 1.15:
        comp = f"unas {num(rel)} veces la mediana de España ({num(MEDIANA)} ºf)"
    elif rel <= 0.5:
        comp = f"menos de la mitad que la mediana de España ({num(MEDIANA)} ºf)"
    elif rel < 0.9:
        comp = f"por debajo de la mediana de España ({num(MEDIANA)} ºf)"
    else:
        comp = f"cerca de la mediana de España ({num(MEDIANA)} ºf)"
    return f'''<section class="comparativa">
<h2>{c[0]} frente a las ciudades más parecidas</h2>
<p>{frase}: {comp}. Estas son las ciudades que quedan justo por encima y por debajo en nuestro <a href="ranking-dureza-agua-espana.html">ranking de dureza</a>.</p>
<figure class="figura"><div class="barras">{"".join(filas)}</div>
<figcaption>Dureza de la red principal de cada ciudad en grados franceses (ºf). Fuente: SINAC, Ministerio de Sanidad (2026).</figcaption></figure>
</section>
'''


# Preguntas propias de algunas ciudades, que se añaden a las generales.
FAQ_EXTRA = {
    "dureza-agua-barcelona.html": [
        ("¿Se puede beber el agua del grifo en Barcelona?",
         "Sí. Es potable y cumple el Real Decreto 3/2023. Aigües de Barcelona hizo 5.392 análisis en su red en 2024. "
         "Si vives en un edificio anterior a 1980, conviene comprobar que no tenga tuberías de plomo."),
        ("¿Por qué sabe mal el agua de Barcelona?",
         "Por las sales del río Llobregat (sodio y cloruros, aunque por debajo del límite legal) y por el cloro que se añade para desinfectarla. "
         "No es un problema sanitario."),
        ("¿Cómo quito el sabor del agua del grifo en Barcelona?",
         "Deja el agua un par de horas en una jarra tapada en la nevera, o usa un filtro de carbón activado para el cloro. "
         "Para quitar también las sales hace falta un equipo de ósmosis inversa."),
    ],
}


def preguntas(ruta):
    c = DATOS.get(ruta)
    if not c:
        return "", None
    nom, v, txt = c[0], c[1], c[2]
    t, _ = tipo(v)
    if v < 12:
        extra = "Con esta dureza apenas se forma cal."
    elif v < 20:
        extra = "Basta con ajustar el lavavajillas y limpiar la cal de vez en cuando."
    elif v < 30:
        extra = "Compensa sobre todo si tienes termo eléctrico o calentador y te molesta la cal."
    else:
        extra = "La cal acorta la vida de termos y electrodomésticos; compensa sobre todo en vivienda en propiedad."
    qa = [
        (f"¿El agua de {nom} es dura o blanda?",
         f"Es {t.lower()}: {txt} ºf en la red que abastece a más población, según el último análisis del SINAC. "
         "En la escala de la OCU, el agua blanda tiene menos de 12 ºf y la muy dura, más de 40 ºf."),
        (f"¿Qué dureza pongo en el lavavajillas en {nom}?",
         f"Unos {dh(c)} ºdH (grados alemanes), la unidad que piden la mayoría de lavavajillas. "
         "Busca en el manual qué nivel corresponde a ese valor y mantén lleno el depósito de sal."),
        (f"¿Hace falta un descalcificador en {nom}?", f"{descalc(v)}. {extra}"),
    ] + FAQ_EXTRA.get(ruta, [])
    html = (f'<section class="faq"><h2>Preguntas frecuentes sobre el agua de {nom}</h2>'
            + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in qa)
            + "</section>\n")
    schema = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}
    return html, schema


def relacionados(ruta, todas):
    c = DATOS.get(ruta)
    parecidas = ""
    if c:
        cerca = sorted((x for x in CIUDADES if x is not c), key=lambda x: abs(x[1] - c[1]))[:4]
        parecidas = ('<h2>Ciudades con un agua parecida</h2><div class="rejilla mini">' + "".join(
            f'<a class="tarjeta" href="dureza-agua-{x[4]}.html"><span class="etiqueta">{tipo(x[1])[0]}</span>'
            f'<h3>{x[0]}</h3><p>{x[2]} ºf</p></a>' for x in cerca) + "</div>")
    chips = "".join(f'<a href="{p}">{n}</a>' for p, n in todas if p != ruta)
    return (f'<aside class="relacionados">{parecidas}<h2>Todas las ciudades</h2>'
            f'<nav class="chips" aria-label="Otras ciudades">{chips}'
            '<a href="dureza-agua-por-ciudad.html"><strong>Ver la tabla completa</strong></a></nav></aside>\n')
