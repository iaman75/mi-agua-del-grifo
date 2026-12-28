"""Monta la web estática a partir de fragmentos en contenido/."""
import re, sys, json, pathlib, datetime, unicodedata, hashlib, shutil
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import bloques_ciudad as bc
import plantillas as pl
from datos_municipios import REGION_CIUDAD, MUNIS
from regiones_texto import REGIONES
REG_NOMBRE = {r["slug"]: r["nombre"] for r in REGIONES}
REG_DE = dict(REGION_CIUDAD); REG_DE.update({m["slug"]: m["reg"] for m in MUNIS})

SRC = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(sys.argv[2])
SITIO = "Mi Agua del Grifo"
AQUI = pathlib.Path(__file__).resolve().parent
VERSION = hashlib.md5((AQUI / "css" / "estilo.css").read_bytes() + (AQUI / "js" / "mapa.js").read_bytes() + (AQUI / "js" / "anima.js").read_bytes()).hexdigest()[:8]
DOMINIO = "https://miaguadelgrifo.es"

LOGO = '''<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C16 3 6 14.5 6 20.5a10 10 0 0 0 20 0C26 14.5 16 3 16 3z" fill="#2aa5c9"/><path d="M11.5 21a4.5 4.5 0 0 0 4.5 4.5" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'''

# Verifica la web en Pinterest: no quitar nunca.
PINTEREST = '<meta name="p:domain_verify" content="40ab6fc828cea467e1d29232ef87cec8"/>\n'

# Páginas legales: se publican pero no aportan nada en el sitemap.
NO_SITEMAP = {"aviso-legal.html", "politica-privacidad.html", "politica-cookies.html"}

MENU = [("index.html","Inicio"),("calculadora-dureza-agua.html","Calculadora"),("articulos.html","Artículos"),("dureza-agua-por-ciudad.html","Ciudades"),("sobre-nosotros.html","Sobre nosotros")]

def pagina(meta, cuerpo):
    ruta = meta["path"]
    menu = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h==ruta else ""}>{t}</a>' for h,t in MENU)
    canon = DOMINIO + "/" + ("" if ruta=="index.html" else ruta[:-5])
    extra_head = meta.get("schema","")
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
{PINTEREST if ruta=="index.html" else ""}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta["title"]}</title>
<meta name="description" content="{meta["desc"]}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{meta["title"]}">
<meta property="og:description" content="{meta["desc"]}">
<meta property="og:type" content="{"article" if meta.get("tipo")=="articulo" else "website"}">
<meta property="og:locale" content="es_ES">
<meta property="og:image" content="{DOMINIO}/img/vaso-cocina-mediterranea.webp">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192x192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="css/estilo.css?v={VERSION}">
<meta name="google-adsense-account" content="ca-pub-3880195370765258">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-3880195370765258" crossorigin="anonymous"></script>
<script>window.googlefc=window.googlefc||{{}};window.googlefc.callbackQueue=window.googlefc.callbackQueue||[];</script>
{extra_head}
{'<script src="js/mapa.js?v=' + VERSION + '" defer></script>' if ('mapa-es' in cuerpo or 'ordenable' in cuerpo) else ''}
<script src="js/anima.js?v={VERSION}" defer></script>
</head>
<body>
<header class="cabecera"><div class="contenedor">
<a class="logo" href="index.html">{LOGO}<span>{SITIO}</span></a>
<nav class="menu" aria-label="Principal">{menu}</nav>
</div></header>
<main>
{cuerpo}
</main>
<footer class="pie"><div class="contenedor">
<div><strong>{SITIO}</strong><br>Información clara sobre el agua que sale de tu grifo en España.<br>© {datetime.date.today().year} {SITIO}</div>
<nav aria-label="Legal"><a href="sobre-nosotros.html">Sobre nosotros</a><a href="contacto.html">Contacto</a><a href="metodologia.html">Metodología</a><a href="aviso-legal.html">Aviso legal</a><a href="politica-privacidad.html">Privacidad</a><a href="politica-cookies.html">Cookies</a><a href="#" onclick="googlefc.callbackQueue.push(googlefc.showRevocationMessage);return false;">Configurar privacidad</a></nav>
</div></footer>
<script>
document.querySelectorAll('.tabla-scroll table').forEach(function(t){{var h=[].map.call(t.querySelectorAll('thead th'),function(x){{return x.textContent}});t.querySelectorAll('tbody tr').forEach(function(r){{[].forEach.call(r.children,function(td,i){{if(h[i])td.setAttribute('data-l',h[i])}})}})}});
</script>
</body>
</html>
'''

def url_de(p):
    return DOMINIO + "/" + ("" if p == "index.html" else p[:-5])

def enlaces_limpios(html):
    """Enlaces internos sin .html (Vercel usa cleanUrls y si no redirige con 308)."""
    def rep(m):
        nombre, frag = m.group(1), m.group(2) or ""
        if nombre.startswith("google"):
            return m.group(0)
        return f'href="{"/" if nombre == "index" else nombre}{frag}"'
    return re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"', rep, html)

def migas_schema(cuerpo):
    m = re.search(r'<div class="migas">(.*?)</div>', cuerpo, flags=re.S)
    if not m:
        return ""
    items = []
    for i, (href, nombre) in enumerate(re.findall(r'<a href="([^"]+)">([^<]+)</a>', m.group(1)), 1):
        items.append({"@type": "ListItem", "position": i, "name": nombre, "item": url_de(href)})
    final = re.sub(r"<[^>]+>", "", m.group(1).split("›")[-1]).strip()
    return items, final

def json_ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>"

# Ciudades: se enlazan entre sí al final de cada página de ciudad.
ciudades = []
for f in sorted(SRC.glob("c-*.html")):
    m = dict(re.findall(r"<!--(\w+):\s*(.*?)-->", f.read_text(encoding="utf-8").split("\n\n",1)[0]))
    if m["path"].startswith("dureza-agua-") and m["path"] != "dureza-agua-por-ciudad.html":
        t = re.search(r"Dureza del agua en (.+?)(?: por | y |:)", m["title"])
        nombre = t.group(1) if t else re.search(r"›\s*([^<›]+?)\s*</div>", f.read_text(encoding="utf-8")).group(1)
        ciudades.append((m["path"], nombre))
ciudades.sort(key=lambda c: unicodedata.normalize("NFD", c[1]).encode("ascii", "ignore").lower())

def bloque_ciudades(ruta):
    lis = "".join(f'<li><a href="{p}">{n}</a></li>' for p, n in ciudades if p != ruta)
    return (f'<aside class="relacionados"><h2>Dureza del agua en otras ciudades</h2><ul>{lis}'
            '<li><a href="dureza-agua-por-ciudad.html">Todas las ciudades</a></li></ul></aside>\n')

paginas = []
for f in sorted(SRC.glob("*.html")):
    txt = f.read_text(encoding="utf-8")
    meta = dict(re.findall(r"<!--(\w+):\s*(.*?)-->", txt.split("\n\n",1)[0]))
    cuerpo = re.sub(r"^(<!--\w+:.*?-->\s*)+", "", txt, flags=re.S)
    cuerpo = re.sub(r"<!--INC:(\w+)-->", lambda m: (SRC/"inc"/(m.group(1)+".html")).read_text(encoding="utf-8"), cuerpo)
    cuerpo = re.sub(r"<!--MAPA:([\w-]+)-->", lambda m: pl.DINAMICOS[m.group(1)](), cuerpo)
    schemas = []
    if any(meta["path"] == p for p, _ in ciudades):
        r = meta["path"]
        cuerpo = re.sub(r'<aside class="relacionados"><h2>Otras ciudades</h2>.*?</aside>\s*', "", cuerpo, flags=re.S)
        reg = REG_DE.get(r[len("dureza-agua-"):-5])
        if reg:
            cuerpo = re.sub(r'(<div class="migas">.*?)( › [^<›]+</div>)',
                            lambda m: m.group(1) + f' › <a href="dureza-agua-{reg}.html">{REG_NOMBRE[reg]}</a>' + m.group(2),
                            cuerpo, count=1, flags=re.S)
        faq_html, faq_schema = bc.preguntas(r)
        extra = bc.comparativa(r) + faq_html
        if reg:
            extra += (f'<p class="zona" style="margin:22px 0"><strong>¿Y el resto de {REG_NOMBRE[reg]}?</strong> '
                      f'Compara con otros municipios de la comunidad en <a href="dureza-agua-{reg}.html">la dureza del agua en {REG_NOMBRE[reg]}, municipio a municipio</a>.</p>')
        if '<div class="fuentes">' in cuerpo:
            cuerpo = cuerpo.replace('<div class="fuentes">', extra + '<div class="fuentes">', 1)
        else:
            cuerpo = cuerpo.replace("</article>", extra + "</article>", 1)
        if faq_schema:
            schemas.append(faq_schema)
        cuerpo = cuerpo.rstrip("\n") + "\n" + pl.relacionados(r, ciudades)
        cuerpo = pl.ciudad(r, cuerpo, REG_NOMBRE.get(reg))
    elif meta["path"][len("dureza-agua-"):-5] in REG_NOMBRE:
        slug_reg = meta["path"][len("dureza-agua-"):-5]
        cuerpo = pl.region(slug_reg, cuerpo, REG_NOMBRE[slug_reg])
    cuerpo = pl.barras_por_tramo(cuerpo)
    if meta.get("tipo") == "articulo":
        schemas.append({"@context": "https://schema.org", "@type": "Article",
            "headline": meta["title"].split(" | ")[0], "description": meta["desc"],
            "datePublished": meta.get("fecha", ""), "dateModified": meta.get("mod", meta.get("fecha", "")),
            "image": DOMINIO + "/img/vaso-cocina-mediterranea.webp",
            "mainEntityOfPage": url_de(meta["path"]),
            "author": {"@type": "Person", "name": "Ismael", "url": DOMINIO + "/sobre-nosotros"},
            "publisher": {"@type": "Organization", "name": SITIO, "url": DOMINIO + "/",
                          "logo": {"@type": "ImageObject", "url": DOMINIO + "/favicon-192x192.png"}},
            "inLanguage": "es-ES"})
    migas = migas_schema(cuerpo)
    if migas:
        items, final = migas
        items.append({"@type": "ListItem", "position": len(items) + 1, "name": final})
        schemas.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if meta["path"] == "index.html":
        schemas.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITIO,
                        "url": DOMINIO + "/", "inLanguage": "es-ES"})
        schemas.append({"@context": "https://schema.org", "@type": "Organization", "name": SITIO,
                        "url": DOMINIO + "/", "logo": DOMINIO + "/favicon-192x192.png"})
    meta["schema"] = "\n".join(json_ld(s) for s in schemas)
    html = enlaces_limpios(pagina(meta, cuerpo))
    (OUT / meta["path"]).write_text(html, encoding="utf-8")
    paginas.append((meta["path"], meta.get("mod", meta.get("fecha", ""))))

# Recursos estáticos: hoja de estilos, fuentes y el script del mapa.
for sub, patron in (("css", "estilo.css"), ("css/fonts", "*.woff2"), ("js", "*.js")):
    (OUT / sub).mkdir(parents=True, exist_ok=True)
    for f in (AQUI / sub).glob(patron):
        if (OUT / sub / f.name).resolve() != f.resolve():
            shutil.copyfile(f, OUT / sub / f.name)

hoy = datetime.date.today().isoformat()
urls = "".join(f"<url><loc>{url_de(p)}</loc><lastmod>{(m or hoy)}</lastmod></url>" for p, m in paginas if p not in NO_SITEMAP)
(OUT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
(OUT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
print("\n".join(p for p, _ in paginas))
