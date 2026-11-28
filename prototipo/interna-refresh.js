/* ==========================================================================
   STEMAC — Páginas internas: abas, filtro do catálogo e linha do tempo (JS puro, sem dependências).
   Carregar só nas páginas que usam .hr-tabs, [data-hr-catalog] ou [data-hr-timeline].
   ========================================================================== */
(function () {
  /* Abas acessíveis: clique, setas esquerda/direita, Home e End.
     Sem JS, todos os painéis ficam visíveis (o atributo hidden só é aplicado aqui). */
  Array.prototype.forEach.call(document.querySelectorAll('.hr-tabs'), function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var p = document.getElementById(t.getAttribute('aria-controls'));
        if (p) p.hidden = !on;
      });
      if (focus) tab.focus();
      box.dispatchEvent(new CustomEvent('hr-tab', { bubbles: true }));
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var n = null;
        if (e.key === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (e.key === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === 'Home') n = tabs[0];
        if (e.key === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
    select(tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]);
    /* Link direto para um painel (ex.: aplicacoes-e-referencias.aspx#hospitais, destino de 301): abre a aba certa */
    function porHash() {
      var id = location.hash.slice(1); if (!id) return;
      var tab = tabs.filter(function (t) { return t.getAttribute('aria-controls') === id; })[0];
      if (tab) { select(tab); document.getElementById(id).scrollIntoView(); }
    }
    porHash();
    window.addEventListener('hashchange', porHash);
  });

  /* Catálogo: filtra as linhas por potência (data-kva) e marca do motor (data-marca)
     e atualiza a contagem da aba visível. */
  Array.prototype.forEach.call(document.querySelectorAll('[data-hr-catalog]'), function (cat) {
    var filtros = Array.prototype.slice.call(cat.querySelectorAll('[data-hr-catalog-filter]'));
    var count = cat.querySelector('[data-hr-catalog-count]');
    function passa(tr) {
      return filtros.every(function (f) {
        var v = f.value; if (!v) return true;
        if (f.getAttribute('data-hr-catalog-filter') === 'kva') {
          var faixa = v.split('-'), kva = +tr.getAttribute('data-kva');
          return kva >= +faixa[0] && kva <= +faixa[1];
        }
        return tr.getAttribute('data-' + f.getAttribute('data-hr-catalog-filter')) === v;
      });
    }
    function apply() {
      var visiveis = 0;
      Array.prototype.forEach.call(cat.querySelectorAll('[role="tabpanel"]'), function (p) {
        var n = 0;
        Array.prototype.forEach.call(p.querySelectorAll('tbody tr'), function (tr) {
          var ok = passa(tr); tr.hidden = !ok; if (ok) n++;
        });
        if (!p.hidden) visiveis = n;
        var vazio = p.querySelector('[data-hr-catalog-empty]');
        if (vazio) vazio.hidden = n > 0;
        var tabela = p.querySelector('.hr-spec');
        if (tabela) tabela.hidden = n === 0;
      });
      if (count) count.textContent = visiveis + (visiveis === 1 ? ' modelo' : ' modelos');
    }
    filtros.forEach(function (f) { f.addEventListener('change', apply); });
    cat.addEventListener('hr-tab', apply);
    apply();
  });

  /* Linha do tempo: preenche a linha conforme a rolagem e mostra os marcos ao entrarem na tela.
     Com "reduzir movimento", a linha aparece cheia e os marcos sem animação. */
  Array.prototype.forEach.call(document.querySelectorAll('[data-hr-timeline]'), function (tl) {
    var reduz = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduz) { tl.style.setProperty('--hr-tl-p', '1'); return; }
    var itens = tl.querySelectorAll('.hr-tl__item');
    if ('IntersectionObserver' in window) {
      tl.classList.add('hr-tl--anim');
      var io = new IntersectionObserver(function (entradas) {
        entradas.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-visivel'); io.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -15% 0px' });
      Array.prototype.forEach.call(itens, function (i) { io.observe(i); });
    }
    var pendente = false;
    function atualizar() {
      pendente = false;
      var r = tl.getBoundingClientRect();
      var p = (window.innerHeight * 0.5 - r.top) / r.height;   /* o ponto acompanha o meio da tela */
      tl.style.setProperty('--hr-tl-p', Math.max(0, Math.min(1, p)).toFixed(4));
    }
    function agendar() { if (!pendente) { pendente = true; window.requestAnimationFrame(atualizar); } }
    window.addEventListener('scroll', agendar, { passive: true });
    window.addEventListener('resize', agendar);
    atualizar();
  });
})();
