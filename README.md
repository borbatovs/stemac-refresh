# Refresh do site STEMAC

Refresh de www.stemac.com.br em duas frentes: **home e master page** (Frente 1) e **páginas internas** (Frente 2). A fonte de verdade de conteúdo é a apresentação institucional da STEMAC.

## Documentos

| Arquivo | Conteúdo |
|---|---|
| [problemas-site-atual.md](problemas-site-atual.md) | Diagnóstico: 67 problemas, por frente e área, com gravidade e status |
| [arquitetura-do-site.md](arquitetura-do-site.md) | Nova arquitetura (33 → 15 páginas), inventário completo e redirecionamentos 301 |
| [guia-implementacao-home.md](guia-implementacao-home.md) | Guia da Frente 1: home, header, rodapé e base técnica |
| [guia-paginas-internas.md](guia-paginas-internas.md) | Guia da Frente 2: template e ajustes de cada página interna |

## Protótipo

Pasta [prototipo/](prototipo/). Abra `prototipo/index.html` no navegador; as páginas já prototipadas se ligam pelos menus.

- **Vão para produção:** `home-refresh.css`, `interna-refresh.css`, `header-refresh.css`, `header-refresh.js`, `footer-refresh.css` e `images/home/`.
- **Só do protótipo:** `proto.css`, `proto.js`, `sincronizar.py` e `_partes/` (header e rodapé compartilhados).
- Depois de editar `_partes/header.html` ou `_partes/rodape.html`, rode `python3 sincronizar.py` dentro de `prototipo/`.

As apresentações (diagnóstico e protótipo) estão no Figma, arquivo "Atualização Site".
