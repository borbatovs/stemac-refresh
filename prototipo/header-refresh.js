/* ==========================================================================
   STEMAC — Header global (master page). Carregar em TODAS as páginas,
   logo depois do <header>.
   - Header compacto ao rolar: aplica .is-scrolled no elemento [data-hr-header]
     (em produção, acrescentar data-hr-header ao <header class="c-layout-header">).
     A barra superior (.hr-topbar) recolhe junto, via header-refresh.css.
   - Aviso da barra superior: botão pausar/retomar; começa pausado com
     "reduzir movimento".
   Sem dependências (não usa jQuery).
   ========================================================================== */
(function () {
  var header = document.querySelector('[data-hr-header]');
  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  var ticker = document.querySelector('[data-hr-ticker]');
  if (ticker) {
    var btn = ticker.querySelector('[data-hr-ticker-toggle]');
    var setPaused = function (paused) {
      ticker.classList.toggle('is-paused', paused);
      btn.setAttribute('aria-label', paused ? 'Retomar aviso em movimento' : 'Pausar aviso em movimento');
    };
    btn.addEventListener('click', function () { setPaused(!ticker.classList.contains('is-paused')); });
    if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) setPaused(true);
  }
})();
