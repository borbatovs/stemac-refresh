/* ==========================================================================
   STEMAC — Tipografia global (master page). Carregar em TODAS as páginas,
   no fim do <body>.
   Regra: a última linha de um texto nunca fica com uma palavra sozinha.
   Em todo bloco de texto com 3 palavras ou mais, as duas últimas palavras
   são ligadas por um espaço não separável (U+00A0), então quebram juntas.
   Textos de 2 palavras (ex.: botões "Ver soluções") ficam livres para quebrar.
   - Bloco de texto: o elemento não inline mais próximo de cada trecho de
     texto (p, li, h1–h6, td, botões, rótulos…), incluindo o texto dos
     elementos inline dentro dele (a, strong, span…).
   - Ignora texto só para leitor de tela (.sr-only) e escondido (aria-hidden),
     além de script, style, svg e campos de formulário.
   - Se as duas últimas palavras já estão ligadas (&nbsp; no HTML), não mexe.
   Sem dependências (não usa jQuery).
   ========================================================================== */
(function () {
  var QUEBRA = /[ \t\n\r\f]/;           /* espaços que permitem quebra (sem o U+00A0) */
  var PALAVRAS = /[ \t\n\r\f ]+/;  /* para contar palavras */
  var PULAR = 'script,style,noscript,template,svg,textarea,select,option,input,.sr-only,[aria-hidden="true"]';

  function ligarFinal(nos) {
    var total = '';
    for (var i = 0; i < nos.length; i++) total += nos[i].nodeValue;
    if (total.trim().split(PALAVRAS).length < 3) return;
    /* do fim para o começo: pula o espaço final, atravessa a última palavra e
       troca o primeiro espaço de quebra encontrado (o que vem antes dela) */
    var naPalavra = false;
    for (var k = nos.length - 1; k >= 0; k--) {
      var v = nos[k].nodeValue;
      for (var j = v.length - 1; j >= 0; j--) {
        var c = v.charAt(j);
        if (QUEBRA.test(c)) {
          if (!naPalavra) continue;
          var ini = j;                                   /* junta a sequência de espaços */
          while (ini > 0 && QUEBRA.test(v.charAt(ini - 1))) ini--;
          nos[k].nodeValue = v.slice(0, ini) + ' ' + v.slice(j + 1);
          return;
        }
        if (c === ' ' && naPalavra) return;        /* já ligadas no HTML */
        naPalavra = true;
      }
    }
  }

  function blocoDe(el) {
    while (el && el !== document.body && window.getComputedStyle(el).display === 'inline') el = el.parentElement;
    return el;
  }

  /* agrupa os trechos de texto pelo bloco a que pertencem; um bloco dentro de
     outro (ex.: <li><p>…</p></li>, inline-block no meio do texto) é um grupo à parte */
  var grupos = new Map(), w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), n;
  while ((n = w.nextNode())) {
    if (!n.parentElement || n.parentElement.closest(PULAR)) continue;
    var b = blocoDe(n.parentElement);
    if (!b) continue;
    if (!grupos.has(b)) grupos.set(b, []);
    grupos.get(b).push(n);
  }
  grupos.forEach(ligarFinal);
})();
