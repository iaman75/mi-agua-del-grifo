"""Genera el ranking (a7-ranking.html) y la tabla del lavavajillas (a8-lavavajillas.html)
a partir de datos_ciudades.py. Uso: python3 _fuente/ranking.py _fuente/contenido"""
import sys, pathlib
OUT = pathlib.Path(sys.argv[1])
# (ciudad, valor de referencia ºf, texto mostrado, nota de rango, slug)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from datos_ciudades import CIUDADES
C = list(CIUDADES)
C.sort(key=lambda c:-c[1])
def tipo(v):
    return ("Blanda","c1") if v<12 else ("Medianamente dura","c2") if v<30 else ("Dura","c3") if v<=40 else ("Muy dura","c4")
def desc(v):
    return "No" if v<12 else "Casi nunca" if v<20 else "Depende" if v<30 else "Suele compensar" if v<=40 else "Casi siempre"
def f(x): return f"{x:.0f}" if abs(x-round(x))<0.05 else f"{x:.1f}".replace(".",",")
n=len(C)
def corto(x): return x.replace(" de la Plana","").replace(" de Llobregat","")
top=C[:3]; bot=C[-3:][::-1]
veces=round(C[0][1]/C[-1][1])
filas=[]; barras=[]
for i,(nom,v,txt,nota,slug) in enumerate(C,1):
    t,cl=tipo(v)
    filas.append(f'<tr><td>{i}</td><td><a href="dureza-agua-{slug}.html">{nom}</a></td><td>{txt} ºf</td><td>{t}</td><td>{nota or "—"}</td></tr>')
    barras.append(f'<div class="barra"><span>{nom.replace(" de Gran Canaria","").replace(" de Tenerife","").replace(" de la Plana","").replace(" de Llobregat","").replace(" de Mallorca","")}</span><div class="pista"><div class="relleno {cl}" style="width:{max(v/55*100,4):.1f}%">{txt}</div></div></div>')
cuenta={k:sum(1 for c in C if tipo(c[1])[0]==k) for k in ["Blanda","Medianamente dura","Dura","Muy dura"]}
blandas=[c[0] for c in C if c[1]<12]
rank=f'''<!--path: ranking-dureza-agua-espana.html-->
<!--title: Ranking de dureza del agua en España: {n} ciudades ordenadas (2026)-->
<!--desc: Las {n} ciudades de España ordenadas de la más dura a la más blanda según los análisis oficiales del SINAC (2026): {', '.join(corto(c[0]) for c in top[:2])} y {corto(top[2][0])} arriba; {', '.join(c[0] for c in bot[:2])} y {bot[2][0]} abajo.-->
<!--tipo: articulo-->
<!--fecha: 2026-12-15-->\n<!--mod: 2026-12-16-->

<article class="articulo">
<div class="migas"><a href="index.html">Inicio</a> › <a href="articulos.html">Artículos</a> › Ranking de dureza del agua</div>
<h1>Ranking de dureza del agua en España: {n} ciudades ordenadas</h1>
<p class="meta">Actualizado el 16 de diciembre de 2026 · Por Ismael · Datos: SINAC, Ministerio de Sanidad · 5 min de lectura</p>

<div class="resumen"><strong>En resumen</strong>
<ul>
<li>El agua más dura de las {n} ciudades analizadas es la de <strong>{top[0][0]} ({top[0][2]} ºf)</strong>, seguida de {top[1][0]} ({top[1][2]} ºf) y {top[2][0]} ({top[2][2]} ºf).</li>
<li>La más blanda es la de <strong>{bot[0][0]} ({bot[0][2]} ºf)</strong>, seguida de {bot[1][0]} ({bot[1][2]} ºf) y {bot[2][0]} ({bot[2][2]} ºf).</li>
<li>De las {n} ciudades, {cuenta["Blanda"]} tienen agua blanda, {cuenta["Medianamente dura"]} medianamente dura, {cuenta["Dura"]} dura y {cuenta["Muy dura"]} muy dura.</li>
<li>La diferencia entre la primera y la última es de unas <strong>{veces} veces más cal</strong>.</li>
</ul></div>

<p>Hemos ordenado todas las ciudades que tienen página en Mi Agua del Grifo según la dureza de su red principal de agua. Cada valor sale del último análisis oficial publicado en el <strong>SINAC</strong> (Sistema de Información Nacional de Aguas de Consumo, del Ministerio de Sanidad) o de la empresa que gestiona el agua. Cuando una ciudad tiene varias redes con durezas distintas, damos el valor de la red que abastece a más gente y señalamos las diferencias.</p>

<h2>Las {n} ciudades, de la más dura a la más blanda</h2>
<figure class="figura">
<div class="barras">
{chr(10).join(barras)}
</div>
<div class="leyenda"><span><i class="c1"></i>Blanda (&lt;12 ºf)</span><span><i class="c2"></i>Medianamente dura (12–30)</span><span><i class="c3"></i>Dura (30–40)</span><span><i class="c4"></i>Muy dura (&gt;40)</span></div>
<figcaption>Dureza en grados franceses (ºf) de la red principal de cada ciudad. Cuando el valor cambia según la zona se muestra el rango. Fuente: SINAC (Ministerio de Sanidad), 2026.</figcaption>
</figure>

<h2>Tabla completa con los matices de cada ciudad</h2>
<div class="tabla-scroll"><table>
<thead><tr><th>Puesto</th><th>Ciudad</th><th>Dureza</th><th>Tipo</th><th>Matiz</th></tr></thead>
<tbody>
{chr(10).join(filas)}
</tbody></table></div>
<p>Pulsa en cada ciudad para ver la dureza red por red, la fecha de cada análisis y qué poner en el lavavajillas.</p>

<h2>Por qué hay tanta diferencia entre ciudades</h2>
<p>La dureza depende casi por completo de <strong>la geología del terreno por el que pasa el agua</strong> antes de llegar al grifo. El agua que atraviesa calizas y yesos disuelve calcio y magnesio; la que viene de embalses sobre granito o pizarra apenas los recoge.</p>
<ul>
<li><strong>Arriba del ranking</strong> están ciudades que se abastecen de acuíferos calizos o de ríos que recorren terrenos calizos: Torrent y Castellón (pozos en caliza), Reus y Tarragona (agua del Ebro y pozos), Valencia (Júcar y Turia) o L'Hospitalet (río Llobregat).</li>
<li><strong>Abajo</strong> están ciudades que beben de embalses de montaña sobre rocas silíceas: Vigo (embalse de Eiras), Salamanca (río Tormes), A Coruña (Cecebre), Burgos (Sierra de la Demanda), Madrid o San Sebastián (Añarbe).</li>
<li><strong>Las desaladoras y la ósmosis inversa</strong> también bajan la dureza: Las Palmas de Gran Canaria bebe sobre todo agua desalada (5,3 ºf) y Málaga trata parte de su agua con ósmosis en la planta de El Atabal (10,1 ºf).</li>
</ul>
<p>Lo explicamos con más detalle en <a href="que-es-la-dureza-del-agua.html">qué es la dureza del agua y por qué deja cal</a>.</p>

<h2>Qué significa tu puesto en el ranking</h2>
<div class="tabla-scroll"><table>
<thead><tr><th>Dureza</th><th>Ciudades del ranking</th><th>¿Descalcificador?</th></tr></thead>
<tbody>
<tr><td>Menos de 12 ºf</td><td>{cuenta["Blanda"]}</td><td>No hace falta</td></tr>
<tr><td>12 – 30 ºf</td><td>{cuenta["Medianamente dura"]}</td><td>Casi nunca por debajo de 20 ºf; depende entre 20 y 30 ºf</td></tr>
<tr><td>30 – 40 ºf</td><td>{cuenta["Dura"]}</td><td>Suele compensar</td></tr>
<tr><td>Más de 40 ºf</td><td>{cuenta["Muy dura"]}</td><td>Casi siempre</td></tr>
</tbody></table></div>
<p>Que el agua sea dura <strong>no significa que sea peor para beber</strong>: todas estas aguas cumplen la normativa. La diferencia está en la cal de grifos, mamparas, termos y electrodomésticos. Lo contamos en <a href="es-malo-beber-agua-dura.html">¿es malo beber agua dura?</a> y en <a href="descalcificador-merece-la-pena.html">¿merece la pena un descalcificador?</a></p>

<h2>Cómo hemos hecho el ranking</h2>
<ol>
<li>Tomamos el último análisis de dureza que el SINAC publica para cada red de abastecimiento de la ciudad.</li>
<li>Elegimos como valor de referencia el de la red que abastece a más población. Si la dureza varía mucho por barrios o distritos, mostramos el rango.</li>
<li>Expresamos todo en grados franceses (1 ºf = 10 mg/L de carbonato cálcico) y clasificamos con la escala de la OCU.</li>
</ol>
<p>Los análisis cambian con el tiempo, sobre todo en ciudades que mezclan agua de varios orígenes. Por eso cada página de ciudad indica la fecha de su análisis. Más detalles en <a href="metodologia.html">cómo elaboramos los datos</a>.</p>

<div class="fuentes"><strong>Fuentes:</strong> Ministerio de Sanidad, <a href="https://sinac.sanidad.gob.es/" rel="nofollow noopener">SINAC</a>, análisis de las redes de cada ciudad (2026). Escala de dureza: OCU, <a href="https://www.ocu.org/vivienda-y-energia/equipamiento-hogar/informe/dureza-del-agua" rel="nofollow noopener">Dureza del agua</a>.</div>
</article>
<aside class="relacionados"><h2>Sigue leyendo</h2><ul>
<li><a href="dureza-lavavajillas-por-ciudad.html">Qué dureza poner en el lavavajillas en tu ciudad</a></li>
<li><a href="dureza-agua-por-ciudad.html">Dureza del agua por ciudad, red por red</a></li>
<li><a href="calculadora-dureza-agua.html">Calculadora de dureza del agua</a></li>
</ul></aside>
'''
(OUT/"a7-ranking.html").write_text(rank,encoding="utf-8")

# Lavavajillas
alf=sorted(C,key=lambda c:c[0].replace("Á","A").replace("Ó","O"))
def dh(v): return v*0.56
def consejo(v):
    if v<12: return "Poca sal: revisa el depósito cada varios meses"
    if v<30: return "Sal siempre llena y abrillantador"
    return "Sal siempre llena; limpia filtros y brazos cada mes"
lfilas=[]
for nom,v,txt,nota,slug in alf:
    if "–" in txt:
        a,b=[float(x.replace(",",".")) for x in txt.split("–")]
        d=f"{f(dh(a))}–{f(dh(b))}"
    else:
        d=f(dh(v))
    lfilas.append(f'<tr><td><a href="dureza-agua-{slug}.html">{nom}</a></td><td>{txt} ºf</td><td><strong>{d} ºdH</strong></td><td>{consejo(v)}</td></tr>')
lav=f'''<!--path: dureza-lavavajillas-por-ciudad.html-->
<!--title: Qué dureza poner en el lavavajillas en tu ciudad (tabla en ºdH 2026)-->
<!--desc: Tabla con la dureza del agua en grados alemanes (ºdH) para {n} ciudades de España, lista para configurar el lavavajillas. Cómo pasar de ºf a ºdH y cuánta sal poner.-->
<!--tipo: articulo-->
<!--fecha: 2026-12-15-->\n<!--mod: 2026-12-16-->

<article class="articulo">
<div class="migas"><a href="index.html">Inicio</a> › <a href="articulos.html">Artículos</a> › Dureza para el lavavajillas</div>
<h1>Qué dureza poner en el lavavajillas en tu ciudad</h1>
<p class="meta">Actualizado el 16 de diciembre de 2026 · Por Ismael · Datos: SINAC, Ministerio de Sanidad · 4 min de lectura</p>

<div class="resumen"><strong>En resumen</strong>
<ul>
<li>Casi todos los lavavajillas piden la dureza en <strong>grados alemanes (ºdH)</strong>, pero los análisis oficiales en España se dan en grados franceses (ºf) o en mg/L.</li>
<li>Para pasar de ºf a ºdH, <strong>multiplica por 0,56</strong>. Para pasar de mg/L de CaCO₃ a ºdH, divide entre 17,8.</li>
<li>Abajo tienes la tabla ya calculada para {n} ciudades.</li>
<li>Si pones menos dureza de la real, saldrán manchas blancas en vasos y cubiertos; si pones más, gastarás sal de más.</li>
</ul></div>

<h2>Por qué hay que configurar la dureza</h2>
<p>El lavavajillas lleva dentro un pequeño descalcificador de resina. La sal del depósito sirve para regenerar esa resina y que siga quitando la cal al agua antes de lavar. Cuando le dices la dureza de tu agua, el aparato calcula cada cuánto regenerar y cuánta sal gastar.</p>
<p>Si el ajuste está por debajo de tu dureza real, la resina se satura y el agua de lavado sale con cal: vasos opacos, manchas blancas y restos en el interior. Si está muy por encima, gasta más sal de la necesaria.</p>

<h2>Tabla: dureza en ºdH por ciudad</h2>
<div class="tabla-scroll"><table>
<thead><tr><th>Ciudad</th><th>Dureza (ºf)</th><th>Ajuste del lavavajillas</th><th>Consejo</th></tr></thead>
<tbody>
{chr(10).join(lfilas)}
</tbody></table></div>
<p>Los valores son los de la red principal de cada ciudad (último análisis del SINAC, 2026). Si en tu ciudad la dureza cambia según el barrio, entra en su página para ver tu zona.</p>

<h2>Cómo calcularlo tú si tu ciudad no está</h2>
<ol>
<li>Busca la dureza de tu agua en la factura, en la web de tu compañía de agua o en el SINAC. Te explicamos cómo en <a href="como-saber-la-dureza-del-agua-de-mi-casa.html">cómo saber la dureza del agua de tu casa</a>.</li>
<li>Si viene en <strong>ºf</strong>, multiplica por 0,56. Ejemplo: 30 ºf × 0,56 = 16,8 ºdH.</li>
<li>Si viene en <strong>mg/L de CaCO₃</strong>, divide entre 17,8. Ejemplo: 300 mg/L ÷ 17,8 = 16,9 ºdH.</li>
<li>Busca en el manual de tu lavavajillas qué nivel corresponde a ese valor. Cada fabricante usa una escala de niveles distinta (por ejemplo, del 0 al 7 o del H1 al H10), así que la tabla del manual manda.</li>
</ol>
<p>También puedes usar el <a href="calculadora-dureza-agua.html">conversor de la calculadora</a>.</p>

<h2>Errores frecuentes</h2>
<ul>
<li><strong>Usar sal de cocina:</strong> lleva antiaglomerantes que pueden estropear la resina. Usa sal específica para lavavajillas.</li>
<li><strong>Confiar solo en las pastillas «todo en uno»:</strong> con agua dura o muy dura no bastan; mantén el depósito de sal lleno.</li>
<li><strong>Dejar el ajuste de fábrica:</strong> suele venir en un valor medio que no tiene por qué coincidir con el de tu ciudad.</li>
<li><strong>Olvidar cambiarlo al mudarte:</strong> entre {bot[0][0]} ({f(dh(bot[0][1]))} ºdH) y {top[0][0]} ({f(dh(top[0][1]))} ºdH) hay una diferencia enorme.</li>
</ul>

<div class="fuentes"><strong>Fuentes:</strong> Ministerio de Sanidad, <a href="https://sinac.sanidad.gob.es/" rel="nofollow noopener">SINAC</a> (2026). Conversión de unidades: 1 ºdH = 10 mg/L de CaO = 17,8 mg/L de CaCO₃; 1 ºf = 10 mg/L de CaCO₃.</div>
</article>
<aside class="relacionados"><h2>Sigue leyendo</h2><ul>
<li><a href="ranking-dureza-agua-espana.html">Ranking de dureza del agua en España</a></li>
<li><a href="como-quitar-la-cal-de-grifos-y-mamparas.html">Cómo quitar la cal de grifos y mamparas</a></li>
<li><a href="descalcificador-merece-la-pena.html">¿Merece la pena un descalcificador?</a></li>
</ul></aside>
'''
(OUT/"a8-lavavajillas.html").write_text(lav,encoding="utf-8")
print(cuenta)
