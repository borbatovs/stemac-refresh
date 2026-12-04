#!/usr/bin/env python3
"""APENAS PROTÓTIPO — prepara as telas do protótipo para o Figma.

O protótipo é a fonte da verdade; o Figma (página "Telas") é gerado a partir dele.
Para cada página e largura, este script:
  1. abre a página no Chrome headless (com o JS rodando) e guarda o DOM final
     e a posição de cada link interno (para montar o fluxo no Figma);
  2. gera um HTML autossuficiente em _figma/: CSS embutido, media queries e
     unidades vw/vh já resolvidas para a largura da tela, imagens em data URI,
     sem scripts, sem animações, sem o banner de cookies e sem o botão do
     WhatsApp.

Uso (dentro de prototipo/):
  python3 figma.py                      todas as páginas, desktop e celular
  python3 figma.py index contato        só essas páginas
  python3 figma.py --alteradas          só as páginas alteradas desde a última
                                        sincronização (figma-telas.json)
  python3 figma.py --fluxo contato:desktop=150:2 contato:celular=151:2
                                        gera _figma/fluxo.js para pôr as telas
                                        reimportadas no lugar das antigas
  python3 figma.py --registrar contato:desktop=150:2 contato:celular=151:2
                                        grava os IDs novos e o commit atual

Depois, cada _figma/<pagina>-<largura>.html é enviado ao Figma pela ferramenta
html_to_figma, e _figma/<pagina>-<largura>.links.json alimenta o fluxo.
Passo a passo completo: README.md, seção "Figma".
"""
import base64, json, mimetypes, os, re, subprocess, sys, tempfile, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '_figma')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
BOOTSTRAP = 'https://cdnjs.cloudflare.com/ajax/libs/twitter-bootstrap/3.3.7/css/bootstrap.min.css'
LARGURAS = {'desktop': 1440, 'celular': 390}
ALTURA_TELA = 900   # altura da janela (100vh)

# ordem = ordem das telas no Figma (mesma do sitemap)
PAGINAS = [
    ('index', 'Home'),
    ('grupos-geradores-a-diesel', 'Grupos geradores a diesel'),
    ('minigen-pro', 'Minigen PRO'),
    ('grupos-geradores-a-gas', 'Grupos geradores a gás'),
    ('geradores-data-centers', 'Data centers'),
    ('bess-stemac', 'BESS STEMAC'),
    ('paineis-e-monitoramento', 'Painéis e monitoramento'),
    ('servicos-e-pecas', 'Serviços e peças'),
    ('aplicacoes-e-referencias', 'Aplicações e referências'),
    ('exportacao', 'Exportação'),
    ('quem-somos', 'Quem somos'),
    ('governanca-e-sustentabilidade', 'Governança e sustentabilidade'),
    ('contato', 'Contato'),
    ('area-do-cliente', 'Área do cliente'),
    ('politica-de-privacidade', 'Política de privacidade'),
]
# arquivos que, se mudarem, afetam todas as telas
COMPARTILHADOS = ('home-refresh.css', 'interna-refresh.css', 'header-refresh.css', 'footer-refresh.css',
                  'proto.css', 'header-refresh.js', 'interna-refresh.js', 'proto.js', '_partes/')

CSS_EXTRA = """
*, *::before, *::after { animation: none !important; transition: none !important; }
html, body { width: %(w)dpx !important; min-width: %(w)dpx !important; overflow: visible !important; }
.proto-header { position: absolute !important; width: %(w)dpx !important; }
* { font-variant-numeric: normal !important; }
.hr-anchors, .hr-toc, .hr-faq-aside { position: relative !important; top: auto !important; }
.hr-cookie, .hr-whats { display: none !important; }
"""

# ---------------------------------------------------------------------------
# CSS: media queries e unidades de viewport resolvidas para uma largura fixa
# ---------------------------------------------------------------------------
def _cond_ok(cond, w, celular):
    cond = cond.strip().lower()
    if not cond:
        return True
    for parte in cond.split(','):            # vírgula = OU
        ok = True
        for termo in re.split(r'\s+and\s+', parte.strip()):
            termo = termo.strip()
            if termo in ('screen', 'all', 'only screen'):
                continue
            if termo in ('print', 'speech') or termo.startswith('not '):
                ok = False; break
            m = re.match(r'\(\s*([a-z-]+)\s*:\s*([^)]+)\)', termo)
            if not m:
                ok = False; break
            prop, val = m.group(1), m.group(2).strip()
            if prop in ('max-width', 'min-width'):
                px = float(re.match(r'[\d.]+', val).group()) * (16 if val.endswith('em') else 1)
                ok = w <= px if prop == 'max-width' else w >= px
            elif prop == 'hover':
                ok = (val == 'hover') != celular
            elif prop == 'pointer':
                ok = (val == 'fine') != celular
            elif prop == 'prefers-reduced-motion':
                ok = val == 'no-preference'
            elif prop == 'orientation':
                ok = val == ('portrait' if celular else 'landscape')
            else:
                ok = False
            if not ok:
                break
        if ok:
            return True
    return False

def _blocos(css):
    """Divide o CSS em blocos de nível superior: (prelúdio, corpo|None)."""
    out, i, n = [], 0, len(css)
    while i < n:
        j, prof, ini = i, 0, i
        while j < n:
            c = css[j]
            if c in '"\'':                         # string
                q = c; j += 1
                while j < n and css[j] != q:
                    j += 2 if css[j] == '\\' else 1
            elif css.startswith('/*', j):          # comentário
                j = css.find('*/', j + 2); j = n if j < 0 else j + 1
            elif c == ';' and prof == 0:
                out.append((css[ini:j + 1], None)); i = j + 1; break
            elif c == '{':
                if prof == 0:
                    abre = j
                prof += 1
            elif c == '}':
                prof -= 1
                if prof == 0:
                    out.append((css[ini:abre], css[abre + 1:j])); i = j + 1; break
            j += 1
        else:
            if css[ini:].strip():
                out.append((css[ini:], None))
            break
    return out

def resolver_css(css, w, celular):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res = []
    for pre, corpo in _blocos(css):
        p = pre.strip()
        if corpo is None:
            if not p.startswith('@charset'):
                res.append(p)
        elif p.lower().startswith('@media'):
            if _cond_ok(p[6:], w, celular):
                res.append(resolver_css(corpo, w, celular))
        else:
            res.append(p + '{' + corpo + '}')
    out = '\n'.join(res)
    def vp(m):
        v = float(m.group(1)) * (w if m.group(2) == 'vw' else ALTURA_TELA) / 100
        return ('%.2f' % v).rstrip('0').rstrip('.') + 'px'
    return re.sub(r'(?<![\w.#-])(\d*\.?\d+)(vw|vh)\b', vp, out)

# ---------------------------------------------------------------------------
def data_uri(caminho):
    tipo = mimetypes.guess_type(caminho)[0] or 'application/octet-stream'
    if caminho.endswith('.webp'):
        tipo = 'image/webp'
    with open(caminho, 'rb') as f:
        return 'data:%s;base64,%s' % (tipo, base64.b64encode(f.read()).decode())

def recortar(caminho, cw, ch, px, py):
    """Recorta a imagem como o navegador mostra com object-fit: cover e object-position px% py%.
    Depois do recorte a imagem tem a proporção da caixa, e o Figma (que centraliza) mostra o mesmo."""
    import io
    from PIL import Image
    im = Image.open(caminho)
    iw, ih = im.size
    esc = max(cw / iw, ch / ih)
    vw, vh = min(iw, cw / esc), min(ih, ch / esc)
    x, y = (iw - vw) * px / 100, (ih - vh) * py / 100
    im = im.crop((round(x), round(y), round(x + vw), round(y + vh)))
    if im.mode not in ('RGB', 'RGBA'):
        im = im.convert('RGBA')
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=90)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()

def bootstrap():
    cache = os.path.join(SAIDA, '.bootstrap-3.3.7.min.css')
    if not os.path.exists(cache):
        with urllib.request.urlopen(BOOTSTRAP, timeout=30) as r:
            open(cache, 'wb').write(r.read())
    return open(cache, encoding='utf-8').read()

def montserrat():
    """@font-face da Montserrat (300 a 800, latin e latin-ext) com as fontes em data URI,
    para o texto ser medido com a fonte certa e as quebras de linha baterem com o protótipo."""
    cache = os.path.join(SAIDA, '.montserrat.css')
    if not os.path.exists(cache):
        ua = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 '
                            '(KHTML, like Gecko) Chrome/120.0 Safari/537.36'}
        url = 'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&display=swap'
        css = urllib.request.urlopen(urllib.request.Request(url, headers=ua), timeout=30).read().decode()
        blocos = re.findall(r'/\* ([a-z-]+) \*/\s*(@font-face\s*\{.*?\})', css, re.S)
        out = []
        for subset, bloco in blocos:
            if subset not in ('latin', 'latin-ext'):
                continue
            fonte = re.search(r'url\((https://[^)]+)\)', bloco).group(1)
            dados = urllib.request.urlopen(urllib.request.Request(fonte, headers=ua), timeout=30).read()
            out.append(bloco.replace(fonte, 'data:font/woff2;base64,' + base64.b64encode(dados).decode()))
        open(cache, 'w', encoding='utf-8').write('\n'.join(out))
    return open(cache, encoding='utf-8').read()

def capturar(pagina, w):
    """DOM depois do JS + retângulos dos links internos, via Chrome headless."""
    alvo = 'file://' + os.path.join(AQUI, pagina + '.html')
    wrapper = """<!doctype html><html><body style="margin:0">
<iframe id="f" src="%s" style="width:%dpx;height:%dpx;border:0"></iframe>
<textarea id="dom"></textarea><textarea id="links"></textarea>
<script>
f.onload = function () { setTimeout(function () {
  var d = f.contentDocument, win = f.contentWindow, links = [];
  /* o Figma não aplica algarismos tabulares: mede o texto como ele vai aparecer */
  var st = d.createElement('style'); st.textContent = '*{font-variant-numeric:normal!important}'; d.head.appendChild(st);
  d.querySelectorAll('a[href]').forEach(function (a) {
    var h = a.getAttribute('href'); if (!/^[a-z0-9-]+\\.html(#.*)?$/.test(h) && h[0] !== '#') return;
    var r = a.getBoundingClientRect(); if (!r.width || !r.height) return;
    var vis = true, e = a; while (e && e.nodeType === 1) { var cs = win.getComputedStyle(e);
      if (cs.display === 'none' || cs.visibility === 'hidden') { vis = false; break; } e = e.parentElement; }
    if (!vis) return;
    /* fora do Figma: banner de cookies e botão do WhatsApp; respostas de FAQ fechadas */
    if (a.closest('.hr-cookie, .hr-whats')) return;
    var dt = a.closest('details'); if (dt && !dt.open && !a.closest('summary')) return;
    var item = {href: h, texto: (a.innerText || a.getAttribute('aria-label') || '').trim().replace(/\\s+/g, ' ').slice(0, 80),
      x: Math.round(r.left), y: Math.round(r.top + win.scrollY), w: Math.round(r.width), h: Math.round(r.height)};
    /* âncora na própria página: guarda onde fica o destino, para o "rolar até" no Figma */
    var pg = h.split('#'), local = pg[0] === '' || pg[0] === win.location.pathname.split('/').pop();
    var t = local && pg[1] && d.getElementById(pg[1]);
    if (t) { var rt = t.getBoundingClientRect();
      item.alvo = {x: Math.round(rt.left), y: Math.round(rt.top + win.scrollY), w: Math.round(rt.width), h: Math.round(rt.height)}; }
    links.push(item);
  });
  document.getElementById('links').textContent = JSON.stringify({altura: d.documentElement.scrollHeight, links: links});

  /* 1. contadores CSS (ex.: "0" counter(hr-step)) viram texto literal no ::before */
  var regras = [], n = 0;
  d.querySelectorAll('body *').forEach(function (el) {
    var c = win.getComputedStyle(el, '::before').content;
    if (!c || c.indexOf('counter(') < 0) return;
    var irmaos = Array.prototype.filter.call(el.parentElement.children, function (x) { return x.tagName === el.tagName; });
    var i = irmaos.indexOf(el) + 1, txt = '';
    c.replace(/"([^"]*)"|counter\\([^)]*\\)/g, function (m, s) { txt += s !== undefined ? s : String(i); });
    el.setAttribute('data-fig-cont', ++n); regras.push('[data-fig-cont="' + n + '"]::before{content:"' + txt + '"!important}');
  });
  /* 2. selects: o Figma não posiciona a seta (background-image); vira caixa com o texto e a seta à direita */
  d.querySelectorAll('select').forEach(function (s) {
    var cs = win.getComputedStyle(s), r = s.getBoundingClientRect(), div = d.createElement('div');
    ['font-family','font-size','font-weight','line-height','letter-spacing','color','background-color','border-top','border-right','border-bottom','border-left',
     'border-radius','padding-top','padding-right','padding-bottom','padding-left','margin-top','margin-bottom','box-shadow'].forEach(function (p) { div.style.setProperty(p, cs.getPropertyValue(p)); });
    div.style.width = r.width + 'px'; div.style.height = r.height + 'px'; div.style.boxSizing = 'border-box';
    div.style.display = 'flex'; div.style.alignItems = 'center'; div.style.justifyContent = 'space-between'; div.style.whiteSpace = 'nowrap';
    var op = s.options[s.selectedIndex];
    div.innerHTML = '<span>' + (op ? op.text : '') + '</span><svg width="12" height="12" viewBox="0 0 256 256" fill="currentColor" style="flex:none;margin-left:12px"><path d="M216.49,104.49l-80,80a12,12,0,0,1-17,0l-80-80a12,12,0,0,1,17-17L128,159l71.51-71.52a12,12,0,0,1,17,17Z"/></svg>';
    if (op && op.disabled) div.firstChild.style.color = win.getComputedStyle(s).color;
    s.parentNode.replaceChild(div, s);
  });
  /* 4. linhas desenhadas com linear-gradient de uma cor (ex.: sublinhado dos títulos de grupo da tabela):
        o Figma ignora tamanho e posição do fundo e pinta a caixa inteira; vira um elemento de 1 px no lugar */
  var termos = function (v, total) { var s = 0, ok = false;
    v.replace(/([+-])?\\s*([\\d.]+)(px|%%)/g, function (m, sg, n, u) { ok = true; var x = u === 'px' ? +n : total * n / 100; s += sg === '-' ? -x : x; });
    return ok ? s : null; };
  var eixo = function (v, total, tam) { v = v.trim();
    var m = v.match(/^(left|top|right|bottom|center)\\s*(.*)$/);
    if (m) { if (m[1] === 'center') return (total - tam) / 2;
      var o = termos(m[2] || '0px', total - tam) || 0; return (m[1] === 'right' || m[1] === 'bottom') ? total - tam - o : o; }
    return termos(v, total - tam) || 0; };   /* porcentagem: relativa ao espaço que sobra */
  d.querySelectorAll('body *').forEach(function (el) {
    var cs = win.getComputedStyle(el), g = cs.backgroundImage.match(/^linear-gradient\\((rgba?\\([^)]*\\)), (rgba?\\([^)]*\\))\\)$/);
    if (!g || g[1] !== g[2] || cs.backgroundRepeat.indexOf('no-repeat') < 0) return;
    var r = el.getBoundingClientRect(), tk = cs.backgroundSize.match(/calc\\([^)]*\\)|\\S+/g) || [];
    if (tk.length !== 2) return;
    var lw = termos(tk[0], r.width), lh = termos(tk[1], r.height);
    if (lw == null || lh == null || Math.min(lw, lh) > 2) return;
    var ln = d.createElement('span');
    ln.style.cssText = 'position:absolute;display:block;pointer-events:none;background:' + g[1] +
      ';left:' + eixo(cs.backgroundPositionX, r.width, lw) + 'px;top:' + eixo(cs.backgroundPositionY, r.height, lh) + 'px;width:' + lw + 'px;height:' + lh + 'px';
    el.style.backgroundImage = 'none';
    if (cs.position === 'static') el.style.position = 'relative';
    el.appendChild(ln);
  });
  /* 5. object-fit: cover: o Figma sempre centraliza a imagem (ex.: a faixa de fotos usa "center 20%%");
        guarda caixa e enquadramento para o Python recortar a imagem do jeito que o navegador mostra */
  d.querySelectorAll('img').forEach(function (im) {
    var cs = win.getComputedStyle(im), p = cs.objectPosition.split(' '), r = im.getBoundingClientRect();
    if (cs.objectFit !== 'cover' || p.length !== 2 || !/%%$/.test(p[0]) || !/%%$/.test(p[1]) || !r.width || !r.height) return;
    im.setAttribute('data-fig-fit', [r.width, r.height, parseFloat(p[0]), parseFloat(p[1])].join(','));
  });
  /* 3. o que não aparece nesta largura (display: none ou [hidden]) sai do HTML */
  var fora = [];
  d.querySelectorAll('body *').forEach(function (el) {
    if (fora.some(function (p) { return p.contains(el); })) return;
    if (win.getComputedStyle(el).display === 'none') fora.push(el);
  });
  fora.forEach(function (el) { el.remove(); });
  if (regras.length) { var s2 = d.createElement('style'); s2.textContent = regras.join('\\n'); d.head.appendChild(s2); }
  document.getElementById('dom').textContent = d.documentElement.outerHTML;
}, 600); };
</script></body></html>""" % (alvo, w, ALTURA_TELA)
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, dir=SAIDA) as t:
        t.write(wrapper)
    try:
        out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                              '--hide-scrollbars', '--virtual-time-budget=5000', '--window-size=%d,%d' % (w + 40, ALTURA_TELA),
                              '--dump-dom', 'file://' + t.name], capture_output=True, text=True, timeout=120).stdout
    finally:
        os.unlink(t.name)
    import html as H
    dom = H.unescape(re.search(r'<textarea id="dom">(.*?)</textarea>', out, re.S).group(1))
    links = json.loads(H.unescape(re.search(r'<textarea id="links">(.*?)</textarea>', out, re.S).group(1)))
    return dom, links

def montar(pagina, nome, chave, w):
    celular = chave == 'celular'
    dom, links = capturar(pagina, w)
    # scripts, JSON-LD e noscript saem
    dom = re.sub(r'<script\b.*?</script>', '', dom, flags=re.S | re.I)
    dom = re.sub(r'<noscript\b.*?</noscript>', '', dom, flags=re.S | re.I)
    # folhas de estilo → <style> resolvido
    def link_css(m):
        tag = m.group(0); href = re.search(r'href="([^"]+)"', tag).group(1)
        if 'fonts.googleapis' in href:
            return '<style>' + montserrat() + '</style>'
        css = bootstrap() if 'bootstrap' in href else open(os.path.join(AQUI, href), encoding='utf-8').read()
        return '<style>' + resolver_css(css, w, celular) + '</style>'
    dom = re.sub(r'<link\b[^>]*rel="stylesheet"[^>]*>', link_css, dom)
    dom = re.sub(r'<link\b[^>]*rel="(?:preconnect|preload|icon|canonical|alternate)"[^>]*>', '', dom)
    # <picture>: escolhe a fonte que vale para a largura e deixa só o <img>
    def picture(m):
        bloco = m.group(0); escolhido = None
        for s in re.finditer(r'<source\b([^>]*)>', bloco):
            mq = re.search(r'media="([^"]+)"', s.group(1))
            if mq is None or _cond_ok(mq.group(1), w, celular):
                escolhido = re.search(r'srcset="([^"\s,]+)', s.group(1)).group(1); break
        img = re.search(r'<img\b[^>]*>', bloco).group(0)
        if escolhido:
            img = re.sub(r'\ssrc="[^"]*"', ' src="%s"' % escolhido, img)
        return img
    dom = re.sub(r'<picture\b.*?</picture>', picture, dom, flags=re.S | re.I)
    # imagens locais em data URI; sem srcset e sem lazy
    dom = re.sub(r'\s(?:srcset|sizes)="[^"]*"', '', dom)
    dom = re.sub(r'\sloading="lazy"', '', dom)
    def img(m):
        tag = m.group(0)
        s = re.search(r'\ssrc="([^"]+)"', tag)
        if not s or s.group(1).startswith(('data:', 'http')):
            return tag
        caminho = os.path.join(AQUI, s.group(1).split('#')[0])
        fit = re.search(r'\sdata-fig-fit="([^"]+)"', tag)
        uri = recortar(caminho, *map(float, fit.group(1).split(','))) if fit else data_uri(caminho)
        return tag[:s.start()] + ' src="%s"' % uri + tag[s.end():]
    dom = re.sub(r'<img\b[^>]*>', img, dom)
    dom = dom.replace('</head>', '<style>' + CSS_EXTRA % {'w': w} + '</style></head>', 1)
    dom = re.sub(r'<title>.*?</title>', '<title>%s — %s</title>' % (nome, 'Desktop' if not celular else 'Celular'), dom, flags=re.S)
    base = os.path.join(SAIDA, '%s-%s' % (pagina, chave))
    open(base + '.html', 'w', encoding='utf-8').write('<!DOCTYPE html>\n' + dom)
    links['largura'] = w
    json.dump(links, open(base + '.links.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return base + '.html', os.path.getsize(base + '.html'), links['altura'], len(links['links'])

def alteradas():
    reg = json.load(open(os.path.join(AQUI, 'figma-telas.json'), encoding='utf-8'))
    diff = subprocess.run(['git', 'diff', '--name-only', reg['commit'], '--', '.'], cwd=AQUI,
                          capture_output=True, text=True).stdout.split()
    diff += subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '.'], cwd=AQUI,
                           capture_output=True, text=True).stdout.split()
    diff = [d.split('prototipo/', 1)[-1] for d in diff]
    if any(d.startswith(COMPARTILHADOS) or d.startswith('images/') for d in diff):
        return [p for p, _ in PAGINAS]
    return [p for p, _ in PAGINAS if p + '.html' in diff]

REGISTRO = os.path.join(AQUI, 'figma-telas.json')

def _trocas(args):
    """'pagina:chave=123:4' → [(pagina, chave, id_novo)]"""
    out = []
    for a in args:
        m = re.match(r'^([a-z0-9-]+):(desktop|celular)=(\d+:\d+)$', a)
        if not m or m.group(1) not in dict(PAGINAS):
            sys.exit('formato: pagina:desktop=123:4 ou pagina:celular=123:4 (recebido: %s)' % a)
        out.append(m.groups())
    return out

def fluxo(args):
    """Gera _figma/fluxo.js: o figma-fluxo.js com os dados das telas trocadas."""
    reg = json.load(open(REGISTRO, encoding='utf-8'))
    trocas = _trocas(args)
    ids = {(p, c): reg['telas'][p][c] for p, _ in PAGINAS for c in LARGURAS}
    for p, c, novo in trocas:
        ids[(p, c)] = novo
    slugs = [p for p, _ in PAGINAS]
    lista = []
    for p, c, novo in trocas:
        w = LARGURAS[c]
        dados = json.load(open(os.path.join(SAIDA, '%s-%s.links.json' % (p, c)), encoding='utf-8'))
        links = []
        for l in dados['links']:
            if not 0 <= l['x'] < w:
                continue   # fora da tela (ex.: cópias do letreiro do aviso)
            item = {k: l[k] for k in ('href', 'x', 'y', 'w', 'h')}
            m = re.match(r'([a-z0-9-]+)\.html', l['href'])
            if l.get('alvo'):
                item['alvo'] = l['alvo']
            elif m and m.group(1) != p and m.group(1) in slugs:
                item['destino'] = ids[(m.group(1), c)]
            else:
                continue
            links.append(item)
        i = slugs.index(p)
        lista.append({'pagina': p, 'chave': c, 'novo': novo, 'antigo': reg['telas'][p][c],
                      'nomeTela': '%02d %s — %s' % (i + 1, dict(PAGINAS)[p], 'Desktop' if c == 'desktop' else 'Celular'),
                      'x': 120 + i * (1640 if c == 'desktop' else 590), 'y': 240, 'links': links})
    modelo = open(os.path.join(AQUI, 'figma-fluxo.js'), encoding='utf-8').read()
    # sem o comentário de cabeçalho (só ocupa espaço no envio)
    modelo = modelo[modelo.index('const DADOS'):]
    def montar_js(trocas):
        dados = {'pagina': reg['pagina_figma'], 'secoes': reg['secoes'], 'trocas': trocas,
                 'home': [ids[('index', 'desktop')], ids[('index', 'celular')]]}
        return modelo.replace('/*DADOS*/null', json.dumps(dados, ensure_ascii=False, separators=(',', ':')))
    # o use_figma aceita até 50 mil caracteres por execução: divide em lotes
    lotes, atual = [], []
    for t in lista:
        if atual and len(montar_js(atual + [t])) > 45000:
            lotes.append(atual); atual = []
        atual.append(t)
    lotes.append(atual)
    for f in os.listdir(SAIDA):
        if re.match(r'fluxo(-\d+)?\.js$', f):
            os.unlink(os.path.join(SAIDA, f))
    for n, lote in enumerate(lotes, 1):
        js = montar_js(lote)
        destino = os.path.join(SAIDA, 'fluxo.js' if len(lotes) == 1 else 'fluxo-%d.js' % n)
        open(destino, 'w', encoding='utf-8').write(js)
        print('%s (%d KB): %s' % (os.path.basename(destino), len(js) // 1024,
                                  ', '.join('%s %s' % (t['pagina'], t['chave']) for t in lote)))
    if len(lotes) > 1:
        print('rode os %d arquivos no Figma, na ordem' % len(lotes))

def registrar(args):
    """Grava no figma-telas.json os IDs novos e o commit atual."""
    reg = json.load(open(REGISTRO, encoding='utf-8'))
    for p, c, novo in _trocas(args):
        reg['telas'][p][c] = novo
    reg['commit'] = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=AQUI, capture_output=True, text=True).stdout.strip()
    json.dump(reg, open(REGISTRO, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('figma-telas.json atualizado (commit %s)' % reg['commit'][:7])

if __name__ == '__main__':
    os.makedirs(SAIDA, exist_ok=True)
    args = sys.argv[1:]
    if args[:1] == ['--fluxo']:
        fluxo(args[1:]); sys.exit()
    if args[:1] == ['--registrar']:
        registrar(args[1:]); sys.exit()
    if args == ['--alteradas']:
        sel = alteradas()
        print('alteradas desde a última sincronização:', ', '.join(sel) or 'nenhuma')
    else:
        sel = args or [p for p, _ in PAGINAS]
    nomes = dict(PAGINAS)
    for p in sel:
        for chave, w in LARGURAS.items():
            arq, tam, alt, nl = montar(p, nomes[p], chave, w)
            print('%-34s %-8s %5d px de altura  %3d links  %5.1f MB' % (p, chave, alt, nl, tam / 1e6))
