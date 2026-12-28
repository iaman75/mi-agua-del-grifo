/* Mi Agua del Grifo — animaciones ligeras.
   - Aparición al hacer scroll (solo lo que está fuera de la pantalla al cargar: nada parpadea).
   - Números que cuentan, barras que crecen, mapa que se pinta provincia a provincia.
   - Burbujas en las cabeceras y brillo en los botones.
   Todo se desactiva si el sistema pide reducir el movimiento. */
(function () {
  'use strict';
  if (!('IntersectionObserver' in window)) return;
  if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var doc = document.documentElement;

  function cada(sel, fn, raiz) { [].forEach.call((raiz || document).querySelectorAll(sel), fn); }
  function fuera(e) { var r = e.getBoundingClientRect(); return r.top > window.innerHeight * 0.98; }

  /* ---------- números que cuentan ---------- */
  function cuenta(e) {
    if (e.dataset.contado) return;
    e.dataset.contado = '1';
    var nodo = null;
    for (var i = 0; i < e.childNodes.length; i++) {
      if (e.childNodes[i].nodeType === 3 && /\d/.test(e.childNodes[i].nodeValue)) { nodo = e.childNodes[i]; break; }
    }
    if (!nodo) return;
    var txt = nodo.nodeValue, m = txt.match(/^(\s*)(\d+(?:[.,]\d+)?)(\D*)$/);
    if (!m) return; // rangos como "18–23": se quedan como están
    var fin = parseFloat(m[2].replace(',', '.')), dec = (m[2].split(/[.,]/)[1] || '').length;
    var sep = m[2].indexOf('.') > -1 ? '.' : ',';
    if (!(fin > 0)) return;
    var t0 = null, dur = 900 + Math.min(fin, 60) * 8;
    function paso(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), v = fin * (1 - Math.pow(1 - k, 3));
      nodo.nodeValue = m[1] + v.toFixed(dec).replace('.', sep) + m[3];
      if (k < 1) requestAnimationFrame(paso); else nodo.nodeValue = txt;
    }
    requestAnimationFrame(paso);
  }

  /* ---------- observador común ---------- */
  var io = new IntersectionObserver(function (ents) {
    ents.forEach(function (en) {
      if (!en.isIntersecting) return;
      var e = en.target;
      e.classList.add('visto');
      if (e.matches('.cuenta')) cuenta(e);
      cada('.cuenta', cuenta, e);
      io.unobserve(e);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });

  function arranca() {
    doc.classList.add('anima');

    // Aparición escalonada de bloques que aún no se ven
    var bloques = '.seccion h2, .articulo h2, .tarjeta, .grafico, .mt, .comu, .rel2 li, .lista-ciudades li, ' +
      '.indice-ciudades li, .faq details, .tabla-wrap, table, .resumen, .unidades, .reg-mapa, .cv-lateral, ' +
      '.lp-fila, .fila-barra, figure, .mapa-app, .cta, .caja';
    cada(bloques, function (e) {
      if (e.closest('.cv-hero, .mapa-hero, .hero, .mapa-panel, .rv')) return;
      if (!fuera(e)) return;
      var hermanos = e.parentNode ? [].filter.call(e.parentNode.children, function (h) { return h.tagName === e.tagName; }) : [];
      var i = Math.max(0, hermanos.indexOf(e)) % 8;
      e.style.setProperty('--rv', (i * 60) + 'ms');
      e.classList.add('rv');
      io.observe(e);
    });

    // Barras que crecen (fuera de pantalla: al verlas; dentro: al cargar)
    cada('.relleno, .gc-barra, .lp-linea, .r2-barra, .ley-barra', function (e) {
      e.classList.add('crece');
      if (fuera(e)) io.observe(e); else requestAnimationFrame(function () { requestAnimationFrame(function () { e.classList.add('visto'); }); });
    });

    // Números
    cada('.cv-num, .cv-claves dd, .mt strong, .gc-valor', function (e) {
      e.classList.add('cuenta');
      if (fuera(e)) io.observe(e); else cuenta(e);
    });

    // Mapa: las provincias se pintan de oeste a este
    cada('.mapa-svg', function (svg) {
      var pvs = svg.querySelectorAll('.pv');
      [].forEach.call(pvs, function (a) {
        var b = a.getBBox ? a.getBBox() : null;
        var d = b ? Math.round((b.x - 400) / 1600 * 700 + Math.random() * 140) : 0;
        a.style.setProperty('--d', Math.max(0, d) + 'ms');
      });
      cada('.sel', function (p) { try { p.style.setProperty('--l', Math.ceil(p.getTotalLength())); } catch (x) {} }, svg);
      var fig = svg.closest('figure, .mapa-lienzo') || svg;
      svg.classList.add('pinta');
      if (fuera(fig)) io.observe(svg); else requestAnimationFrame(function () { svg.classList.add('visto'); });
    });

    // Burbujas decorativas en las cabeceras
    cada('.cv-hero, .mapa-hero, .hero', function (h) {
      if (h.querySelector('.burbujas')) return;
      var c = document.createElement('div');
      c.className = 'burbujas';
      c.setAttribute('aria-hidden', 'true');
      for (var i = 0; i < 9; i++) {
        var s = document.createElement('i');
        var t = 6 + Math.random() * 10;
        s.style.cssText = 'left:' + (4 + Math.random() * 92).toFixed(1) + '%;width:' + t.toFixed(0) + 'px;height:' + t.toFixed(0) +
          'px;animation-delay:' + (-Math.random() * 14).toFixed(1) + 's;animation-duration:' + (10 + Math.random() * 8).toFixed(1) + 's';
        c.appendChild(s);
      }
      h.insertBefore(c, h.firstChild);
      var o = document.createElement('div');
      o.className = 'olas';
      o.setAttribute('aria-hidden', 'true');
      h.appendChild(o);
    });

    // Panel del mapa: el contenido entra con suavidad cada vez que cambia
    cada('.mapa-panel', function (p) {
      new MutationObserver(function () {
        p.classList.remove('entra');
        void p.offsetWidth;
        p.classList.add('entra');
        cada('.mp-num', function (n) { delete n.dataset.contado; cuenta(n); }, p);
      }).observe(p, { childList: true });
    });

    // Red de seguridad: lo que ya ha quedado por encima (saltos de ancla, scroll muy rápido) se muestra
    var pend = false;
    function repasa() {
      pend = false;
      cada('.rv:not(.visto), .crece:not(.visto)', function (e) {
        if (e.getBoundingClientRect().top < window.innerHeight) { e.classList.add('visto'); cada('.cuenta', cuenta, e); io.unobserve(e); }
      });
    }
    window.addEventListener('scroll', function () { if (!pend) { pend = true; setTimeout(repasa, 250); } }, { passive: true });

    // Cabecera con sombra al bajar
    var cab = document.querySelector('.cabecera');
    if (cab) {
      var marca = function () { cab.classList.toggle('bajado', window.scrollY > 8); };
      window.addEventListener('scroll', marca, { passive: true });
      marca();
    }

    // Onda al pulsar botones
    document.addEventListener('pointerdown', function (ev) {
      var b = ev.target.closest && ev.target.closest('.boton, .mb-fila button, .ejemplos button');
      if (!b) return;
      var r = b.getBoundingClientRect(), s = document.createElement('span');
      s.className = 'onda';
      s.style.left = (ev.clientX - r.left) + 'px';
      s.style.top = (ev.clientY - r.top) + 'px';
      b.appendChild(s);
      setTimeout(function () { s.remove(); }, 650);
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca);
  else arranca();
})();
