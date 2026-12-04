# Refresh do site STEMAC · Frente 1: home e master page

O refresh cobre o site inteiro, em duas frentes. Este guia trata da **Frente 1**: home, header, rodapé e base técnica da master page. A **Frente 2** (páginas internas) está em [guia-paginas-internas.md](guia-paginas-internas.md).

**Referência visual e de código:** [prototipo/index.html](prototipo/index.html). Abra no navegador e use como gabarito.
**Conteúdo:** os números e textos vêm da apresentação institucional. O site atual não é fonte de dados.
**Diagnóstico do site atual:** [problemas-site-atual.md](problemas-site-atual.md).
**Estimativa:** cerca de 3 dias (home: 1 dia; header e rodapé: 0,5 dia; formulário: 0,5 dia; base técnica: 1 dia, com teste em todas as páginas). Não há plugin nem biblioteca nova.

---

## 1. O que muda

| Área | Mudança | Arquivo de produção |
|---|---|---|
| Header (global) | Barra superior nova (aviso + Loja online + Área do cliente), header fixo, menu hambúrguer, logo SVG sem o selo de 75 anos, item "Blog" removido | Master page |
| Home | Hero fixo e 6 seções no lugar dos banners e das seções atuais | Default.aspx |
| Rodapé (global) | Reconstruído | Master page |
| Base técnica (global) | Limpeza de scripts e tags, consentimento de cookies, robots.txt e metadados | Master page e servidor |

Estrutura da home: **Hero** → faixa de clientes → 1. Quem somos → 2. Soluções → 3. BESS STEMAC → 4. Aplicações → 5. Perguntas frequentes → 6. Contato.

---

## 2. Arquivos

| Origem (`prototipo/`) | Destino | Carregar em |
|---|---|---|
| `home-refresh.css` | `/css/home-refresh.css` | Default.aspx, depois do `custom.css` |
| `header-refresh.css` | `/css/header-refresh.css` | Master page, depois do `custom.css` |
| `header-refresh.js` | `/js/header-refresh.js` | Master page, logo depois do `<header>` |
| `footer-refresh.css` | `/css/footer-refresh.css` | Master page, depois do `custom.css` (inclui o banner de cookies e o botão do WhatsApp) |
| `consentimento-refresh.js` | `/js/consentimento-refresh.js` | Master page, no fim do `<body>`, depois do banner de cookies |
| `tipografia-refresh.js` | `/js/tipografia-refresh.js` | Master page, no fim do `<body>`, depois de `consentimento-refresh.js` |
| `robots.txt`, `sitemap.xml`, `llms.txt` | Raiz do site (`/`) | — (ver [seo-e-llms.md](seo-e-llms.md)) |
| `images/og/stemac-compartilhamento.jpg` | `/images/og/` | Imagem de compartilhamento (Open Graph) de todas as páginas |
| `images/home/` (inclui `clientes/`) | `/images/home/` | — |

- **Não subir** as versões antigas do hero, sem uso: `hero-terra-*.webp` e `hero-equipe-*.webp`. Também não subir os arquivos só do protótipo: `proto.css`, `proto.js`, `sincronizar.py`, `seo.py` e a pasta `_partes/` (header e rodapé compartilhados entre as páginas do protótipo).
- **Google Fonts:** acrescentar o peso 500 da Montserrat na URL que o site já carrega (`300,400,500,600,700,800`).

---

## 3. Passo a passo

### Master page (todas as páginas)
1. Incluir `header-refresh.css` e `footer-refresh.css`.
2. **Header**
   - Colar o bloco `<div class="hr-topbar">` do protótipo como primeiro filho do `<header class="c-layout-header">`.
   - Incluir `header-refresh.js` logo depois do `<header>` e acrescentar `data-hr-header` ao `<header class="c-layout-header">`. O script aplica o header compacto ao rolar e controla a pausa do aviso.
   - Tornar o header fixo e aplicar a classe `is-scrolled` ao rolar mais de 8 px (ver seção 4).
   - Menu mobile: aplicar ao botão do tema (`c-hor-nav-toggler`) o visual e o comportamento do protótipo, sem criar um segundo menu. Incluir no fim do menu "Loja online", "Área do cliente" e o botão "Solicitar orçamento".
   - **Menu com a nova arquitetura** (ver [arquitetura-do-site.md](arquitetura-do-site.md)), usando os dropdowns do tema:
     - **Produtos** (submenu em 2 colunas, cada item com uma linha de apoio): Grupos geradores a diesel · Minigen PRO · Grupos geradores a gás · Data centers · BESS STEMAC · Painéis e monitoramento.
     - **Serviços e peças** · **Aplicações e referências** · **Exportação** (links diretos).
     - **A STEMAC** (submenu): Quem somos · Fábrica e estrutura (`quem-somos.aspx#fabrica`) · Qualidade e certificações (`quem-somos.aspx#qualidade`) · Governança e sustentabilidade · Trabalhe conosco (nova aba).
     - **Contato** (link direto).
     - Submenus abrem com clique ou toque e com hover no desktop; Esc e clique fora fecham. No celular, viram grupos expansíveis dentro do menu.
   - Remover do menu principal o item "Blog" e o item "Loja" oculto (`display: none`, com `javascript:;`) e os links "Peças compre online" e "Área do cliente" da barra superior atual.
   - Trocar `images/logo-stemac.png` por `images/home/logo-stemac-azul.svg` (196 px de largura; 168 px com o header compacto; 152 px no celular). O selo de 75 anos fica só no rodapé (`logo-stemac-75-branco.svg`).
   - Correções: `tel:+08007893800` → `tel:08007893800`; `height"30"` → `height="30"`; link da loja em `https://`.
   - **URLs:** os links internos usam as URLs novas (minúsculas, com hífen; ver [arquitetura-do-site.md](arquitetura-do-site.md)), e os links para a home apontam para `/`, não para `Default.aspx`.
3. **Rodapé**
   - **Ordem de publicação:** o menu e o rodapé novos apontam para a arquitetura nova (ex.: `quem-somos.aspx#fabrica`, `contato.aspx#unidades`, `politica-de-privacidade.aspx`). Publicar junto com os redirecionamentos 301 da Frente 2. Se a Frente 1 for ao ar antes, usar temporariamente as URLs atuais nesses links.
   - Substituir o `<footer class="c-layout-footer">` pelo bloco entre `INÍCIO DO RODAPÉ` e `FIM DO RODAPÉ`. Quando o período de 75 anos terminar, trocar o logo do rodapé pela versão sem selo.
   - Trocar o ano fixo por `<%= DateTime.Now.Year %>`.
   - A faixa "Solicite gratuitamente seu estudo de viabilidade" está comentada no HTML. Exibir só nas páginas internas, porque a home já tem o formulário.
   - **Sem palavra sozinha na última linha:** incluir `tipografia-refresh.js` no fim do `<body>`, depois de `consentimento-refresh.js`. Em todo bloco de texto com 3 palavras ou mais (títulos, parágrafos, itens de lista, células, botões), o script liga as duas últimas palavras com um espaço não separável (U+00A0), então elas quebram juntas. Textos de 2 palavras, como "Ver soluções", quebram livremente. Ele ignora texto `.sr-only`, `aria-hidden`, campos de formulário e SVG, e não mexe onde o HTML já tem `&nbsp;` entre as duas últimas palavras.
4. **Base técnica** (vale para todas as páginas: testar o site inteiro depois de cada item)
   - Remover o jQuery 1.11 + migrate, que sobrescrevem o 3.6.0. Testar o Slick e os componentes do tema.
   - Remover os scripts sem uso: Revolution Slider, CubePortfolio, Fancybox e CounterUp.
   - Unificar o Bootstrap: o CSS é da versão 3 e o JS, da 5. Manter um só, compatível com o tema.
   - Criar o `robots.txt` com `Sitemap: https://www.stemac.com.br/sitemap.xml`.
   - Adicionar Open Graph, `rel="canonical"` e schema `Organization`.
   - GTM: deixar um só ID e disparar a conversão do Ads só no envio do formulário (validar com quem gerencia a mídia).
   - **Cookies (LGPD):** trocar o `#BannerCookie` atual, que só tem "Aceitar todos", e o `js/lgpd.js` pelo banner novo (bloco `data-hr-cookie` do rodapé do protótipo) e por `consentimento-refresh.js`.
     - O banner tem "Aceitar todos" e "Recusar opcionais", com o mesmo peso visual, e "Personalizar", que abre a central de preferências da política de privacidade (`politica-de-privacidade.aspx#preferencias`). Ele não bloqueia a página.
     - A escolha fica no cookie `stemac_consentimento` (365 dias, `SameSite=Lax`, `Secure`), no formato `v1|analiticos=1|marketing=0|publicidade=0`. Quem já aceitou no site atual (`lgpdCookie=Aceito`) não vê o banner de novo.
     - **Tags só depois do consentimento (Google Consent Mode v2):** no `<head>` da master page, **antes** do snippet do GTM, declarar o padrão negado:
       ```html
       <script>
         window.dataLayer = window.dataLayer || [];
         function gtag(){dataLayer.push(arguments);}
         gtag('consent', 'default', {
           ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
           analytics_storage: 'denied', personalization_storage: 'denied', wait_for_update: 500
         });
       </script>
       ```
       O `consentimento-refresh.js` envia o `gtag('consent', 'update', …)` com a escolha (analíticos → `analytics_storage`; marketing → `personalization_storage`; publicidade → `ad_storage`, `ad_user_data` e `ad_personalization`) e o evento `consentimento_atualizado` no `dataLayer`. No GTM, as tags de Analytics e Ads passam a respeitar o consentimento (configuração de consentimento de cada tag); tags de terceiros sem suporte ao Consent Mode disparam só no evento `consentimento_atualizado` com a categoria aceita.
     - A tag `gtag/js?id=AW-…` carregada direto no `<head>` hoje deve passar para dentro do GTM, para obedecer ao mesmo consentimento.
   - **Widgets:** manter só o botão flutuante do WhatsApp e remover o chat Octadesk (o script com `subDomain: 'stemac'`, que fica na master page). O botão continua com o mesmo link do site atual (`tintim.link/whatsapp/61a454f5-…`, logo depois de `<!--//btn-Whats-->`), que leva ao (51) 99290-9598 e mantém o rastreio do Tintim. Trocar o `<a>` com estilo inline pelo componente `.hr-whats` do protótipo (`_partes/rodape.html` + `footer-refresh.css`). Ele fica na master page e vale para todas as páginas: verde do WhatsApp (`#25d366`), logo oficial do WhatsApp em SVG inline (exceção à regra dos ícones Phosphor, para o visitante reconhecer o botão na hora), nome acessível e efeito de pulso, que fica desligado para quem pede menos animação (`prefers-reduced-motion`). Os blocos comentados do botão antigo (`api.whatsapp.com`, `fechaFloat`) e os estilos `.float`, `.float2` e `.floatX` podem sair.
   - Header: corrigir "Econtre" no atributo `title` e o `<a>` envolvendo `<li>`.
   - Servidor: remover os cabeçalhos `X-AspNet-Version` e `X-Powered-By` (web.config) e renovar o certificado HTTPS do blog.

### Default.aspx
1. Incluir `home-refresh.css`.
2. Remover o "Banner Desktop", o "Banner Mobile" e as seções entre `<!-- //Banner Mobile-->` e `<!--btn-Whats-->` (recomendações básicas desktop e mobile, e `section.areas-stemac`).
3. Colar no mesmo lugar o bloco entre `INÍCIO DO REFRESH DA HOME` e `FIM DO REFRESH DA HOME`. O bloco já inclui os scripts e o JSON-LD, e os caminhos estão no formato de produção.
4. Copiar o `<title>` e a `meta description` do protótipo.
5. Converter o formulário para WebForms (seção 5).
6. Testar em 1440, 1024, 768 e 390 px.

---

## 4. Pontos de atenção por componente

| Componente | Como funciona | Cuidado |
|---|---|---|
| **Header fixo** | `position: fixed` sobre o hero, com fundo branco puro (`#fff`, opaco) e igual em todas as páginas. Com `is-scrolled`, a barra superior recolhe e o header fica compacto | O conteúdo **não** recebe `padding-top`: o hero já reserva o espaço (144 px no desktop, 168 px entre 992 e 1199 px e 136 px no celular). Usar `html { scroll-padding-top: 100px }` (80 px no celular) para as âncoras |
| **Aviso da barra superior** | Rolagem infinita em CSS com dois grupos de `<li>` idênticos; pausa no hover, no foco e no botão | Ao trocar o texto, editar **os dois grupos**. No grupo-cópia, os links têm `tabindex="-1"`. Para retirar o aviso, remover o `.hr-ticker`. No celular, o aviso ocupa a barra e os links ficam no menu |
| **Hero** | Banner dos produtos (`hero-produtos-1920.webp`, 172 KB, e `-1080.webp` via `srcset`; versão de 03/12/2026, com gerador carenado, grupo aberto, painel e BESS). No desktop, o hero tem `min-height: clamp(820px, 40vw + 300px, 1080px)`: a partir de ~1600 px segue a proporção do banner (16:9); abaixo disso fica um pouco mais alto e corta só as laterais, para o topo dos produtos (52% da altura do banner) ficar abaixo dos botões. O texto fica no alto, sobre o céu. Até 1199 px, o `<picture>` troca pelo recorte `hero-produtos-mobile.webp` (1080 × 540, linha completa de produtos), exibido abaixo dos botões | Manter `fetchpriority="high"`, `alt=""` (imagem decorativa) e `object-position: center bottom`, para os produtos nunca serem cortados |
| **Faixa de clientes** | Rolagem infinita em CSS com dois grupos de logos | Os dois grupos precisam ter sempre os mesmos itens |
| **Galeria da fábrica** | JS inline: troca a cada 5 s, com indicadores e botão de pausa | Script já está no bloco da home |
| **Imagens do BESS** | Quatro imagens sem fundo: `bess-casa.webp`, `bess-conjunto.webp` (inversor e duas baterias, também no hero da página do produto), `bess-inversor.webp` e `bess-bateria.webp`, já com a marca BESS STEMAC. `@keyframes` com ciclo de 20 s (4 s em cada imagem + 1 s de deslize) e uma cópia da 1ª imagem no fim do trilho (5 posições, trilho com 500% de largura) | Para mudar a quantidade de imagens, ajustar a largura do trilho e os percentuais do `@keyframes` |
| **Carrossel de setores** | Scroll-snap nativo; JS para setas, barra de progresso e arraste com o mouse | A seção tem `overflow: hidden` para o carrossel vazar até a borda sem rolagem horizontal |
| **FAQ** | `<details name="hr-faq">`: uma pergunta aberta por vez, com script de reserva para navegadores antigos | Ao editar perguntas, **atualizar também o JSON-LD** (`FAQPage`) no fim do bloco |
| **Botões → formulário** | `data-hr-assunto` pré-seleciona o assunto do formulário | Manter o atributo nos botões |

---

## 5. Formulário de contato (WebForms)

- Não pode haver um `<form>` dentro de `<form runat="server">`. Trocar `<form class="hr-form">` por `<div class="hr-form">` e os campos por controles ASP.NET, **mantendo ids e classes**.
- Reaproveitar a rotina do `EnviarButton` de contato.aspx. Mapeamento:

  | Campo da home | Campo de contato.aspx |
  |---|---|
  | Assunto | `AssuntoSelect` |
  | Nome completo | `NomeInput` |
  | Empresa (opcional) | `EmpresaInput` |
  | E-mail | `EmailInput` |
  | Telefone | `TelefoneInput` |
  | Cidade / UF | `CidadeInput` / `EstadoInput` |
  | Mensagem | `MensagemTextArea` |
  | Opt-in | `OkCheckBox` |

- Endereço, número, complemento, bairro e CEP não existem na home. Se a rotina exigir esses campos, torná-los opcionais.
- O assunto **"BESS STEMAC"** é novo: criar a opção e definir quem recebe.
- Remover o trecho de script marcado como **"APENAS PROTÓTIPO"**. A mensagem `.hr-form__success` deve ser exibida pelo servidor. Manter a validação no servidor.

---

## 6. Convenções

- **CSS:** classes com prefixo `hr-`, medidas em **px** (o Bootstrap 3 usa `html { font-size: 10px }`), `.container` do Bootstrap. Nada do tema é sobrescrito fora dos blocos novos.
- **JS:** só scripts inline curtos, sem biblioteca e sem depender do jQuery.
- **Ícones:** [Phosphor](https://phosphoricons.com) (MIT), com o SVG colado no HTML (`viewBox="0 0 256 256"`, `fill="currentColor"`, `aria-hidden="true"`), sem web font. Pesos: **bold** para setas e chevrons, **regular** para navegação e **fill** para controles e redes sociais.
- **Quebra de linha:** nenhuma linha final fica com uma palavra sozinha, exceto em textos de 2 palavras (`tipografia-refresh.js`, seção 3). Ao limitar a largura de um título em `ch`, deixar espaço para as duas últimas palavras juntas na mesma linha, senão o bloco transborda. Exemplo: "Envie uma mensagem." pede `max-width: 13ch`, não 9ch.
- **Cores:** azul `#021d49` em títulos e botão primário; vermelho `#e30614` só como acento. Títulos ficam brancos sobre fundo escuro.
- **Acessibilidade:** todo conteúdo em movimento tem pausa e respeita `prefers-reduced-motion`; foco visível; áreas de toque com no mínimo 24 px.

---

## 7. A confirmar antes de publicar

- [ ] **Logos de clientes:** autorização de uso e arquivos oficiais em SVG. Os atuais foram recortados do PDF; o da Multiplan está serrilhado.
- [ ] **Licenças de imagem:** as 7 fotos de setores.
- [ ] **Missão, visão e valores:** textos resumidos da página institucional; a visão publicada lá tem prazo vencido ("até 2025"). Validar com o marketing.
- [ ] **Aviso da Microsoft:** quais sistemas foram afetados, se o 0800 (linha técnica) é o canal certo para contatos comerciais e a data de retirada.
- [ ] **Assunto "BESS STEMAC":** quem recebe esses contatos.
- [ ] **Rodapé:** incluir razão social e CNPJ (recomendado).
- [ ] *(Opcional)* Original maior de `fabrica-03-equipe.webp` (hoje com 757 px de largura).
