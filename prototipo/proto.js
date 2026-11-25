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
    'default.aspx': 'index.html',
    'gruposgeradoresgas.aspx': 'GruposGeradoresGas.html'
  };
  function rewrite() {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var m = a.getAttribute('href').match(/^([^#?:]+\.aspx)(#.*)?$/i);
      if (!m) return;
      var alvo = PAGINAS[m[1].toLowerCase()];
      if (alvo) a.setAttribute('href', alvo + (m[2] || ''));
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', rewrite); else rewrite();
})();

(function () {
  /* Chat Octadesk: no protótipo (fora do domínio da STEMAC) o widget real não
     desenha o botão. Se ele não aparecer em 3 s, mostra uma representação no
     mesmo lugar. Só nas páginas que carregam o Octadesk. */
  setTimeout(function () {
    if (!window.octadesk) return;   /* verificado depois do carregamento: o script do Octadesk fica no fim da página */
    var real = document.querySelector('.octadesk-octachat-app');
    if (real && real.getBoundingClientRect().width > 0) return;
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'proto-octa';
    b.setAttribute('aria-label', 'Abrir chat');
    b.title = 'Representação do chat Octadesk (no site, o próprio Octadesk desenha este botão)';
    b.innerHTML = '<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M128,24A104,104,0,0,0,36.18,176.88L24.83,210.93a16,16,0,0,0,20.24,20.24l34.05-11.35A104,104,0,1,0,128,24ZM84,140a12,12,0,1,1,12-12A12,12,0,0,1,84,140Zm44,0a12,12,0,1,1,12-12A12,12,0,0,1,128,140Zm44,0a12,12,0,1,1,12-12A12,12,0,0,1,172,140Z"/></svg>';
    document.body.appendChild(b);
  }, 3000);
})();
