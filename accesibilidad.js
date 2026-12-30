// Ajustes de accesibilidad sobre el HTML que genera Quarto: nombres distintos para cada navegación, el papel correcto
// de los botones que pliegan las partes y fórmulas y figuras anchas que se desplazan con el teclado.
(function () {
  'use strict';
  var es = (document.documentElement.lang || 'es').slice(0, 2) !== 'en';
  var barra = document.getElementById('quarto-sidebar');
  if (barra) barra.setAttribute('aria-label', es ? 'Capítulos' : 'Chapters');
  var indice = document.getElementById('TOC');
  if (indice) indice.setAttribute('aria-label', es ? 'En esta página' : 'On this page');
  document.querySelectorAll('#quarto-sidebar a[role="navigation"]').forEach(function (a) { a.setAttribute('role', 'button'); });
  // El nombre accesible de «anterior» y «siguiente» incluye el texto que se ve, con el número de capítulo.
  document.querySelectorAll('a.pagination-link[aria-label]').forEach(function (a) {
    var previo = !!a.closest('.nav-page-previous');
    a.setAttribute('aria-label', (previo ? (es ? 'Anterior: ' : 'Previous: ') : (es ? 'Siguiente: ' : 'Next: ')) + a.textContent.replace(/\s+/g, ' ').trim());
  });
  function anchas() {
    document.querySelectorAll('.katex-display, .quarto-float-fig > div[aria-describedby]').forEach(function (f) {
      if (f.scrollWidth > f.clientWidth) f.setAttribute('tabindex', '0'); else f.removeAttribute('tabindex');
    });
  }
  window.addEventListener('load', anchas);
  window.addEventListener('resize', anchas);
})();
