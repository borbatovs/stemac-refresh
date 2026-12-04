/* APENAS PROTÓTIPO — script do Figma (use_figma) que coloca telas reimportadas
   no lugar das antigas, sem perder a posição nem o fluxo.

   Não rode este arquivo direto: `python3 figma.py --fluxo ...` gera
   _figma/fluxo.js, com DADOS preenchido a partir de figma-telas.json e dos
   _figma/*.links.json. Para cada tela trocada, o script:
     1. põe a tela nova na seção certa, na posição e com o nome da antiga
        (celular com 390 px; header fixo na rolagem);
     2. redireciona para a tela nova os links das outras telas que apontavam
        para a antiga;
     3. liga os links da tela nova: páginas → "Navigate to"; âncoras da
        própria página → "Scroll to";
     4. apaga a tela antiga e ajusta a altura da seção. */
const DADOS = /*DADOS*/null;

const page = await figma.getNodeByIdAsync(DADOS.pagina);
if (page?.type !== 'PAGE') return {pageNotFound: DADOS.pagina};
await figma.setCurrentPageAsync(page);
const near = (a, b, t) => Math.abs(a - b) <= t;
const isAnc = (a, n) => { for (let p = n.parent; p; p = p.parent) if (p === a) return true; return false; };
const TR = {type: 'SCROLL_ANIMATE', easing: {type: 'EASE_OUT'}, duration: 0.4};
const out = {trocadas: [], redirecionados: 0, ligados: 0, semPar: [], erros: []};

for (const t of DADOS.trocas) {
  const nova = await figma.getNodeByIdAsync(t.novo);
  const antiga = t.antigo ? await figma.getNodeByIdAsync(t.antigo) : null;
  const secao = await figma.getNodeByIdAsync(DADOS.secoes[t.chave]);
  if (nova?.type !== 'FRAME' || secao?.type !== 'SECTION') { out.erros.push('tela ou seção ausente: ' + t.novo); continue; }

  // 1. lugar, nome, largura e header fixo
  if (t.chave === 'celular' && nova.width !== 390) { nova.counterAxisSizingMode = 'FIXED'; nova.resizeWithoutConstraints(390, nova.height); }
  // mesma posição na lista de camadas (ordem do mapa do site)
  if (antiga && antiga.parent === secao) secao.insertChild(secao.children.indexOf(antiga), nova);
  else if (nova.parent !== secao) secao.appendChild(nova);
  nova.x = antiga ? antiga.x : t.x; nova.y = antiga ? antiga.y : t.y;
  nova.name = t.nomeTela;
  const corpo = nova.children.find(c => c.name === 'Body' && c.type === 'FRAME');
  let header = nova.children.find(c => c.name === 'Header') || (corpo && corpo.children.find(c => c.name === 'Header'));
  if (header && header.parent !== nova) {
    const fontes = new Map();
    for (const tx of header.findAllWithCriteria({types: ['TEXT']}))
      for (const fn of tx.getRangeAllFontNames(0, tx.characters.length)) fontes.set(fn.family + '|' + fn.style, fn);
    for (const fn of fontes.values()) await figma.loadFontAsync(fn);
    const y = header.absoluteBoundingBox.y - nova.absoluteBoundingBox.y;
    nova.appendChild(header);
    if (nova.layoutMode !== 'NONE') header.layoutPositioning = 'ABSOLUTE';
    header.x = 0; header.y = y;
  }
  if (header) nova.numberOfFixedChildren = 1;

  // 2. links das outras telas que apontavam para a antiga
  if (t.antigo) {
    for (const n of secao.findAll(n => 'reactions' in n && n.reactions.length > 0)) {
      let mudou = false;
      const rs = n.reactions.map(r => ({trigger: r.trigger, actions: (r.actions || (r.action ? [r.action] : [])).map(a => {
        if (a.type === 'NODE' && a.destinationId === t.antigo) { mudou = true; return {...a, destinationId: t.novo}; }
        return a; })}));
      if (mudou) { await n.setReactionsAsync(rs); out.redirecionados++; }
    }
  }

  // 3. links da tela nova (mesma correspondência usada na montagem inicial)
  const fb = nova.absoluteBoundingBox, hdr = header || null;
  const todos = nova.findAllWithCriteria({types: ['FRAME', 'TEXT']}).map(n => {
    const b = n.absoluteBoundingBox; return b ? {n, x: b.x - fb.x, y: b.y - fb.y, w: b.width, h: b.height} : null; }).filter(Boolean);
  const links = todos.filter(c => c.n.type === 'FRAME' && c.n.name.startsWith('Link'));
  for (const l of t.links) {
    const fit = tol => c => near(c.x, l.x, tol) && near(c.y, l.y, tol) && near(c.w, l.w, tol + 2) && near(c.h, l.h, tol + 2);
    let m = links.find(fit(3)) || todos.find(fit(3)) || todos.find(fit(6));
    if (!m) m = todos.filter(c => c.x <= l.x + 2 && c.y <= l.y + 2 && c.x + c.w >= l.x + l.w - 2 && c.y + c.h >= l.y + l.h - 2 && c.w * c.h < l.w * l.h * 4)
                     .sort((a, b) => a.w * a.h - b.w * b.h)[0];
    if (!m) { out.semPar.push(t.pagina + ' ' + l.href); continue; }
    let acao;
    if (l.destino) acao = {type: 'NODE', destinationId: l.destino, navigation: 'NAVIGATE', transition: null, preserveScrollPosition: false};
    else {
      const a = l.alvo, ok = c => c.n !== m.n && !isAnc(c.n, m.n) && (!hdr || (c.n !== hdr && !isAnc(hdr, c.n)));
      let alvo = todos.find(c => near(c.x, a.x, 3) && near(c.y, a.y, 4) && near(c.w, a.w, 6) && ok(c));
      if (!alvo) {
        const perto = todos.filter(c => near(c.x, a.x, 3) && near(c.y, a.y, 80) && ok(c));
        const titulos = perto.filter(c => c.n.type === 'TEXT' && typeof c.n.fontSize === 'number' && c.n.fontSize >= 20);
        alvo = (titulos.length ? titulos : perto).sort((p, q) => Math.abs(p.y - a.y) - Math.abs(q.y - a.y))[0];
      }
      if (!alvo) { out.semPar.push(t.pagina + ' ' + l.href + ' (destino)'); continue; }
      acao = {type: 'NODE', destinationId: alvo.n.id, navigation: 'SCROLL_TO', transition: TR, preserveScrollPosition: false};
    }
    try { await m.n.setReactionsAsync([{trigger: {type: 'ON_CLICK'}, actions: [acao]}]); out.ligados++; }
    catch (e) { out.erros.push(m.n.id + ' ' + String(e).slice(0, 120)); }
  }

  // 4. sai a antiga; a seção acompanha a tela mais alta
  if (antiga && antiga !== nova) antiga.remove();
  const maisAlta = Math.max(...secao.children.map(c => c.y + c.height));
  if (maisAlta + 120 > secao.height) secao.resizeWithoutConstraints(secao.width, maisAlta + 120);
  out.trocadas.push(t.pagina + ' ' + t.chave + ': ' + (t.antigo || '—') + ' → ' + t.novo);
}
// pontos de partida do fluxo sempre na Home
const home = DADOS.home.filter(Boolean);
page.flowStartingPoints = home.map((id, i) => ({nodeId: id, name: i ? 'Site — Celular' : 'Site — Desktop'}));
return out;
