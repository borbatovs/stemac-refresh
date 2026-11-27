/* ==========================================================================
   STEMAC — Consentimento de cookies (LGPD). Carregar em TODAS as páginas
   (master page), no fim do <body>, depois do banner [data-hr-cookie].
   JS puro, sem dependências.

   - Guarda a escolha no cookie "stemac_consentimento" (365 dias), legível
     também pelo servidor. Formato: v1|analiticos=1|marketing=0|publicidade=0
   - Quem já aceitou no site atual (cookie lgpdCookie=Aceito) não vê o banner
     de novo: a escolha antiga é convertida para "aceitar todos".
   - Integra com o Google Consent Mode v2: o <head> da master page declara o
     padrão "negado" antes do GTM (ver guia); aqui só enviamos a atualização.
   - Também controla a central de preferências da política de privacidade
     ([data-hr-consent]), que lê e grava o mesmo cookie.
   ========================================================================== */
(function () {
  var NOME = 'stemac_consentimento';
  var CATEGORIAS = ['analiticos', 'marketing', 'publicidade'];

  function lerCookie(nome) {
    var m = document.cookie.match(new RegExp('(?:^|; )' + nome + '=([^;]*)'));
    return m ? decodeURIComponent(m[1]) : null;
  }
  function gravarCookie(nome, valor, dias) {
    var d = new Date(); d.setTime(d.getTime() + dias * 864e5);
    document.cookie = nome + '=' + encodeURIComponent(valor) + '; expires=' + d.toUTCString() + '; path=/; SameSite=Lax' + (location.protocol === 'https:' ? '; Secure' : '');
  }

  /* Cópia no localStorage: reserva para quando o cookie não pode ser gravado
     (ex.: protótipo aberto direto do disco, em file://). Em produção vale o cookie. */
  function lerReserva() { try { return window.localStorage.getItem(NOME); } catch (e) { return null; } }
  function gravarReserva(v) { try { window.localStorage.setItem(NOME, v); } catch (e) { /* armazenamento bloqueado */ } }

  /* Escolha salva, ou null se o visitante ainda não escolheu */
  function ler() {
    var v = lerCookie(NOME) || lerReserva();
    if (v && v.indexOf('v1|') === 0) {
      var p = {};
      v.split('|').slice(1).forEach(function (par) { var kv = par.split('='); p[kv[0]] = kv[1] === '1'; });
      return p;
    }
    if (lerCookie('lgpdCookie') === 'Aceito') return { analiticos: true, marketing: true, publicidade: true };
    return null;
  }

  /* Google Consent Mode v2: mapeia as categorias da política para os sinais do Google */
  function avisarGoogle(p) {
    window.dataLayer = window.dataLayer || [];
    var gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    gtag('consent', 'update', {
      analytics_storage: p.analiticos ? 'granted' : 'denied',
      personalization_storage: p.marketing ? 'granted' : 'denied',
      ad_storage: p.publicidade ? 'granted' : 'denied',
      ad_user_data: p.publicidade ? 'granted' : 'denied',
      ad_personalization: p.publicidade ? 'granted' : 'denied'
    });
    window.dataLayer.push({ event: 'consentimento_atualizado', consentimento: p });
  }

  function salvar(p) {
    var valor = 'v1|' + CATEGORIAS.map(function (c) { return c + '=' + (p[c] ? 1 : 0); }).join('|');
    gravarCookie(NOME, valor, 365);
    gravarReserva(valor);
    avisarGoogle(p);
    fecharBanner();
  }

  window.hrConsentimento = { ler: ler, salvar: salvar };

  /* ---------- Banner ---------- */
  var banner = document.querySelector('[data-hr-cookie]');
  function ajustarAltura() {
    if (!banner || banner.hidden) { document.documentElement.style.removeProperty('--hr-cookie-h'); return; }
    document.documentElement.style.setProperty('--hr-cookie-h', banner.offsetHeight + 'px');
  }
  function fecharBanner() {
    if (!banner) return;
    banner.hidden = true;
    document.documentElement.classList.remove('hr-cookie-aberto');
    ajustarAltura();
  }
  if (banner) {
    var salvo = ler();
    if (salvo) { avisarGoogle(salvo); }
    else {
      banner.hidden = false;
      document.documentElement.classList.add('hr-cookie-aberto');
      ajustarAltura();
      window.addEventListener('resize', ajustarAltura);
    }
    banner.querySelector('[data-hr-cookie-aceitar]').addEventListener('click', function () {
      salvar({ analiticos: true, marketing: true, publicidade: true });
    });
    banner.querySelector('[data-hr-cookie-recusar]').addEventListener('click', function () {
      salvar({ analiticos: false, marketing: false, publicidade: false });
    });
  }

  /* ---------- Central de preferências (política de privacidade) ---------- */
  var central = document.querySelector('[data-hr-consent]');
  if (central) {
    var status = central.querySelector('.hr-consent__status');
    var atual = ler() || {};
    CATEGORIAS.forEach(function (c) { var i = central.querySelector('input[name="' + c + '"]'); if (i) i.checked = !!atual[c]; });
    function confirmar(p) { salvar(p); if (status) status.hidden = false; }
    central.addEventListener('submit', function (e) {
      e.preventDefault();
      var p = {}; CATEGORIAS.forEach(function (c) { var i = central.querySelector('input[name="' + c + '"]'); p[c] = !!(i && i.checked); });
      confirmar(p);
    });
    var recusar = central.querySelector('[data-hr-consent-recusar]');
    if (recusar) recusar.addEventListener('click', function () {
      CATEGORIAS.forEach(function (c) { var i = central.querySelector('input[name="' + c + '"]'); if (i) i.checked = false; });
      confirmar({ analiticos: false, marketing: false, publicidade: false });
    });
  }
})();
