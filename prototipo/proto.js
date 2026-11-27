/* ==========================================================================
   APENAS PROTÓTIPO — não vai para produção.
   1) Menu hambúrguer da representação do header (em produção, aplicar o mesmo
      comportamento ao botão do tema, c-hor-nav-toggler).
   2) Navegação local: os links do protótipo usam as URLs de produção (.aspx).
      Este script troca, só aqui, os links das páginas que já existem no
      protótipo pelo arquivo .html correspondente.
   ========================================================================== */
(function () {
  var header = document.querySelector('[data-proto-header]');
  var btn = header && header.querySelector('[data-proto-burger]');
  if (!btn) return;
  function set(open) {
    header.classList.toggle('is-open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  }
  btn.addEventListener('click', function () { set(!header.classList.contains('is-open')); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && header.classList.contains('is-open')) { set(false); btn.focus(); } });
  header.querySelectorAll('.proto-nav a').forEach(function (a) { a.addEventListener('click', function () { set(false); closeSubs(); }); });
  window.addEventListener('resize', function () { if (window.innerWidth > 991) set(false); });

  /* Submenus (Produtos, A STEMAC): clique/toque abre e fecha; no desktop o
     hover também abre (CSS). Esc ou clique fora fecham. */
  var subs = header.querySelectorAll('.proto-nav__item--sub');
  function closeSubs(except) {
    subs.forEach(function (li) { if (li === except) return; li.classList.remove('is-open'); li.querySelector('.proto-nav__toggle').setAttribute('aria-expanded', 'false'); });
  }
  subs.forEach(function (li) {
    var t = li.querySelector('.proto-nav__toggle');
    t.addEventListener('click', function () {
      var open = !li.classList.contains('is-open');
      closeSubs(li);
      li.classList.toggle('is-open', open);
      t.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    li.addEventListener('mouseleave', function () { if (window.innerWidth > 991) closeSubs(); });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.proto-nav__item--sub')) closeSubs(); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var open = header.querySelector('.proto-nav__item--sub.is-open');
    if (open) { closeSubs(); open.querySelector('.proto-nav__toggle').focus(); }
  });
})();

(function () {
  /* URL de produção → arquivo do protótipo. Acrescentar cada página interna
     aqui à medida que ela for prototipada. */
  var PAGINAS = {
    'grupos-geradores-a-diesel.aspx': 'grupos-geradores-a-diesel.html',
    'minigen-pro.aspx': 'minigen-pro.html',
    'grupos-geradores-a-gas.aspx': 'grupos-geradores-a-gas.html',
    'geradores-data-centers.aspx': 'geradores-data-centers.html',
    'bess-stemac.aspx': 'bess-stemac.html',
    'paineis-e-monitoramento.aspx': 'paineis-e-monitoramento.html',
    'servicos-e-pecas.aspx': 'servicos-e-pecas.html',
    'aplicacoes-e-referencias.aspx': 'aplicacoes-e-referencias.html',
    'exportacao.aspx': 'exportacao.html',
    'quem-somos.aspx': 'quem-somos.html',
    'governanca-e-sustentabilidade.aspx': 'governanca-e-sustentabilidade.html',
    'contato.aspx': 'contato.html',
    'area-do-cliente.aspx': 'area-do-cliente.html',
    'politica-de-privacidade.aspx': 'politica-de-privacidade.html'
  };
  function rewrite() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var href = a.getAttribute('href');
      var raiz = href.match(/^\/(#.*)?$/);   /* home na raiz do site ("/") */
      if (raiz) { a.setAttribute('href', 'index.html' + (raiz[1] || '')); return; }
      var m = href.match(/^([^#?:]+\.aspx)(#.*)?$/i);
      if (!m) return;
      var alvo = PAGINAS[m[1].toLowerCase()];
      if (alvo) a.setAttribute('href', alvo + (m[2] || ''));
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', rewrite); else rewrite();
})();
