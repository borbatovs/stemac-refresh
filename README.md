# Refresh do site STEMAC

Refresh de www.stemac.com.br em duas frentes: **home e master page** (Frente 1) e **páginas internas** (Frente 2). A fonte de verdade de conteúdo é a apresentação institucional da STEMAC.

## Documentos

| Arquivo | Conteúdo |
|---|---|
| [problemas-site-atual.md](problemas-site-atual.md) | Diagnóstico: 67 problemas, por frente e área, com gravidade e status |
| [arquitetura-do-site.md](arquitetura-do-site.md) | Nova arquitetura (33 → 15 páginas), inventário completo e redirecionamentos 301 |
| [guia-implementacao-home.md](guia-implementacao-home.md) | Guia da Frente 1: home, header, rodapé e base técnica |
| [guia-paginas-internas.md](guia-paginas-internas.md) | Guia da Frente 2: template e ajustes de cada página interna |
| [seo-e-llms.md](seo-e-llms.md) | SEO e presença nas respostas de IA: metadados, dados estruturados, `robots.txt`, `sitemap.xml` e `llms.txt` |

## Protótipo

Pasta [prototipo/](prototipo/). Abra `prototipo/index.html` no navegador; as 15 páginas se ligam pelos menus.

- **Vão para produção:** `home-refresh.css`, `interna-refresh.css`, `interna-refresh.js`, `header-refresh.css`, `header-refresh.js`, `footer-refresh.css`, `consentimento-refresh.js`, `tipografia-refresh.js`, as pastas `images/home/`, `images/internas/` e `images/og/`, e os arquivos da raiz `robots.txt`, `sitemap.xml` e `llms.txt`.
- **Só do protótipo:** `proto.css`, `proto.js`, `sincronizar.py`, `seo.py`, `figma.py`, `figma-fluxo.js`, `figma-telas.json` e `_partes/` (header e rodapé compartilhados).
- Depois de mudar título, descrição ou perguntas frequentes de uma página, rode `python3 seo.py` dentro de `prototipo/` para atualizar os metadados, o sitemap e o `llms.txt`.
- Depois de editar `_partes/header.html` ou `_partes/rodape.html`, rode `python3 sincronizar.py` dentro de `prototipo/`.

## Figma

As apresentações (diagnóstico e protótipo) estão no Figma, no arquivo "Atualização Site". A página **Telas** traz as 15 páginas em duas seções, Desktop (1440 px) e Celular (390 px), com o fluxo de navegação montado:

- os links levam às outras telas ("Navigate to");
- as âncoras da própria página rolam até a seção ("Scroll to");
- o header fica fixo na rolagem;
- o fluxo começa na Home ("Site — Desktop" e "Site — Celular").

**O protótipo é a fonte da verdade.** As telas do Figma são geradas a partir dele e não devem ser editadas à mão: toda mudança no protótipo precisa ser levada ao Figma. Os comandos rodam dentro de `prototipo/`.

1. `python3 figma.py --alteradas` lista as páginas que mudaram desde a última sincronização e gera `_figma/<página>-desktop.html` e `_figma/<página>-celular.html`. Se a mudança for num arquivo compartilhado (CSS, JS, `_partes/`, `images/`), entram todas as páginas.
2. Cada HTML gerado vai para o Figma pela ferramenta `html_to_figma` do MCP do Figma, que devolve o ID da tela nova.
3. `python3 figma.py --fluxo contato:desktop=150:2 contato:celular=151:2` (com os IDs novos) gera `_figma/fluxo.js`. Com muitas telas, o script é dividido em `fluxo-1.js`, `fluxo-2.js`… (limite de tamanho por execução); nesse caso, rode os arquivos na ordem. Rodado no Figma (`use_figma`), o script:
   - põe as telas novas no lugar das antigas, com a mesma posição e o mesmo nome;
   - redireciona os links das outras telas;
   - liga os links das telas novas;
   - apaga as antigas.
4. `python3 figma.py --registrar contato:desktop=150:2 contato:celular=151:2` grava os IDs novos e o commit atual em `figma-telas.json`, a referência para o próximo `--alteradas`.

Limites conhecidos:

- cada tela mostra o estado inicial da página: abas na primeira opção, FAQ fechado, menus recolhidos;
- o menu do celular, os submenus do desktop, o banner de cookies e o botão do WhatsApp ainda não estão no Figma.
