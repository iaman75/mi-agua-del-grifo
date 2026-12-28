/* Mapa de la dureza del agua por provincias (Mi Agua del Grifo).
   Tooltip al pasar el ratón o con el teclado, selección con panel (portada y página de ciudades)
   y buscador de municipios. Sin dependencias. Los nombres se insertan con textContent. */
(function () {
  'use strict';
  var COLOR = ['', '#fdd0a2', '#fdae6b', '#fd8d3c', '#f16913', '#d94801', '#8c2d04'];

  function el(tag, cls, txt) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
  }
  function norm(s) {
    return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function init(root) {
    var svg = root.querySelector('svg.mapa-svg');
    if (!svg) return;
    var caja = root.querySelector('.mapa-lienzo') || root;
    var hl = svg.querySelector('.hl');
    var sel = svg.querySelector('.sel');
    var panel = root.querySelector('.mapa-panel');
    var datos = null;
    var json = root.querySelector('script.mapa-datos');
    if (json) { try { datos = JSON.parse(json.textContent); } catch (e) { datos = null; } }
    var tip = el('div', 'mapa-tip');
    tip.setAttribute('role', 'tooltip');
    tip.hidden = true;
    caja.appendChild(tip);
    var tocado = null;

    function provDe(t) {
      while (t && t !== svg) {
        if (t.classList && t.classList.contains('pv')) return t;
        t = t.parentNode;
      }
      return null;
    }
    function ruta(a) { return a.querySelector('path').getAttribute('d'); }

    function rellena(a, pista) {
      tip.textContent = '';
      var v = el('div', 'tip-v');
      var k = el('i', 'tip-k');
      k.style.background = COLOR[+a.getAttribute('data-b')] || '#ccc';
      v.appendChild(k);
      v.appendChild(el('strong', null, a.getAttribute('data-v') + ' ºf'));
      v.appendChild(el('span', null, a.getAttribute('data-t')));
      tip.appendChild(v);
      tip.appendChild(el('div', 'tip-n', a.getAttribute('data-n')));
      tip.appendChild(el('div', 'tip-c', 'Capital: ' + a.getAttribute('data-c')));
      if (pista) tip.appendChild(el('div', 'tip-p', pista));
    }
    function coloca(x, y) {
      var w = caja.clientWidth, tw = tip.offsetWidth, th = tip.offsetHeight;
      var left = x + 16, top = y + 16;
      if (left + tw > w - 4) left = Math.max(4, x - tw - 16);
      if (top + th > caja.clientHeight + 40) top = Math.max(4, y - th - 16);
      tip.style.left = left + 'px';
      tip.style.top = top + 'px';
    }
    function muestra(a, x, y, pista) {
      rellena(a, pista);
      tip.hidden = false;
      coloca(x, y);
      hl.setAttribute('d', ruta(a));
    }
    function oculta() {
      tip.hidden = true;
      hl.setAttribute('d', '');
      tocado = null;
    }
    function centro(a) {
      var b = a.querySelector('path').getBoundingClientRect(), r = caja.getBoundingClientRect();
      return [b.left - r.left + b.width / 2, b.top - r.top + b.height / 2];
    }

    svg.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      var a = provDe(e.target);
      if (!a) { oculta(); return; }
      var r = caja.getBoundingClientRect();
      muestra(a, e.clientX - r.left, e.clientY - r.top);
    });
    svg.addEventListener('pointerleave', function (e) { if (e.pointerType !== 'touch') oculta(); });
    svg.addEventListener('focusin', function (e) {
      var a = provDe(e.target);
      if (!a) return;
      var c = centro(a);
      muestra(a, c[0], c[1]);
    });
    svg.addEventListener('focusout', oculta);

    svg.addEventListener('click', function (e) {
      var a = provDe(e.target);
      if (!a) return;
      if (panel && datos) {
        e.preventDefault();
        selecciona(a.getAttribute('data-p'), true);
        return;
      }
      // Sin panel: en pantallas táctiles el primer toque enseña el dato y el segundo abre la página.
      if (e.pointerType === 'touch' || (window.matchMedia && window.matchMedia('(hover: none)').matches)) {
        if (tocado !== a) {
          e.preventDefault();
          var c = centro(a);
          muestra(a, c[0], c[1], 'Toca otra vez para abrir');
          tocado = a;
        }
      }
    });

    // ---------- panel (portada y página de ciudades)
    var defecto = panel ? panel.innerHTML : '';
    function fila(dl, t, d) { dl.appendChild(el('dt', null, t)); dl.appendChild(el('dd', null, d)); }
    function selecciona(cod, desplaza) {
      var p = datos && datos.p[cod];
      if (!p) return;
      var a = svg.querySelector('.pv[data-p="' + cod + '"]');
      if (a) sel.setAttribute('d', ruta(a));
      panel.textContent = '';
      var cab = el('div', 'mp-cab');
      cab.appendChild(el('span', 'mp-reg', p.r));
      var cierra = el('button', 'mp-cierra', '×');
      cierra.type = 'button';
      cierra.setAttribute('aria-label', 'Volver al resumen de España');
      cierra.addEventListener('click', reinicia);
      cab.appendChild(cierra);
      panel.appendChild(cab);
      panel.appendChild(el('h3', 'mp-nom', p.n));
      var res = el('div', 'mp-res');
      var n = el('div', 'mp-num', p.v);
      n.appendChild(el('small', null, ' ºf'));
      res.appendChild(n);
      var t = el('span', 'mp-tipo');
      var k = el('i');
      k.style.background = COLOR[p.b];
      t.appendChild(k);
      t.appendChild(document.createTextNode(p.t));
      res.appendChild(t);
      panel.appendChild(res);
      panel.appendChild(el('p', 'mp-cap', 'Red principal de ' + p.c + ', la capital.'));
      var dl = el('dl', 'mp-datos');
      fila(dl, 'Lavavajillas', p.dh + ' ºdH');
      fila(dl, 'Descalcificador', p.d);
      panel.appendChild(dl);
      if (p.m.length > 1) {
        panel.appendChild(el('p', 'mp-sub', 'Municipios analizados en la provincia'));
        var ul = el('ul', 'mp-lista');
        p.m.forEach(function (m) {
          var li = el('li');
          var nom = m[3] ? el('a', null, m[0]) : el('span', null, m[0]);
          if (m[3]) nom.href = m[3];
          li.appendChild(nom);
          var val = el('span', 'mp-val');
          var kk = el('i');
          kk.style.background = COLOR[m[2]];
          val.appendChild(kk);
          val.appendChild(document.createTextNode(m[1] + ' ºf'));
          li.appendChild(val);
          ul.appendChild(li);
        });
        panel.appendChild(ul);
      }
      var cta = el('a', 'boton mp-cta', p.h ? 'Ver la dureza del agua en ' + p.c + ' →' : 'Ver los municipios de ' + p.r + ' →');
      cta.href = p.h || p.rh;
      panel.appendChild(cta);
      if (p.h) {
        var otra = el('a', 'mp-mas', 'Todos los municipios de ' + p.r);
        otra.href = p.rh;
        panel.appendChild(otra);
      }
      if (desplaza && window.innerWidth < 900) panel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
    function reinicia() {
      sel.setAttribute('d', '');
      panel.innerHTML = defecto;
      enlazaEjemplos();
    }
    function enlazaEjemplos() {
      if (!panel) return;
      [].forEach.call(panel.querySelectorAll('[data-sel]'), function (b) {
        b.addEventListener('click', function (e) { e.preventDefault(); selecciona(b.getAttribute('data-sel'), true); });
      });
    }
    enlazaEjemplos();

    // ---------- buscador
    var form = root.querySelector('.mapa-busca');
    if (form && datos) {
      var input = form.querySelector('input');
      var aviso = form.querySelector('.mb-aviso');
      var busca = function (e) {
        if (e) e.preventDefault();
        var q = norm(input.value);
        if (!q) return;
        var hit = null;
        datos.b.forEach(function (m) { if (!hit && norm(m[0]) === q) hit = m; });
        if (!hit) datos.b.forEach(function (m) { if (!hit && norm(m[0]).indexOf(q) === 0) hit = m; });
        if (!hit) {
          aviso.textContent = 'Aún no tenemos ese municipio. Elige su provincia en el mapa o consulta el SINAC.';
          return;
        }
        aviso.textContent = '';
        if (hit[1]) { location.href = hit[1]; return; }
        selecciona(hit[2], true);
      };
      form.addEventListener('submit', busca);
      input.addEventListener('change', function () { if (input.value) busca(); });
    }

  }

  function ordenables() {
    [].forEach.call(document.querySelectorAll('table.ordenable'), function (tb) {
      [].forEach.call(tb.querySelectorAll('thead th[data-orden]'), function (th, i) {
        var b = el('button', null, th.textContent);
        b.type = 'button';
        th.textContent = '';
        th.appendChild(b);
        b.addEventListener('click', function () {
          var tipoOrden = th.getAttribute('data-orden');
          var asc = th.getAttribute('aria-sort') !== 'ascending';
          [].forEach.call(tb.querySelectorAll('thead th'), function (x) { x.removeAttribute('aria-sort'); });
          th.setAttribute('aria-sort', asc ? 'ascending' : 'descending');
          var col = [].indexOf.call(th.parentNode.children, th);
          var filas = [].slice.call(tb.tBodies[0].rows);
          filas.sort(function (r1, r2) {
            var a = r1.cells[col].getAttribute('data-v') || r1.cells[col].textContent;
            var c = r2.cells[col].getAttribute('data-v') || r2.cells[col].textContent;
            var res = tipoOrden === 'num' ? parseFloat(a) - parseFloat(c) : norm(a).localeCompare(norm(c), 'es');
            return asc ? res : -res;
          });
          filas.forEach(function (r) { tb.tBodies[0].appendChild(r); });
        });
      });
    });
  }

  function arranca() { [].forEach.call(document.querySelectorAll('.mapa-es'), init); ordenables(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arranca);
  else arranca();
})();
