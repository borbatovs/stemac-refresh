# SEO e presença nas respostas de IA

Objetivo: melhorar o posicionamento da STEMAC no Google e no Bing e a presença nas respostas de assistentes de IA (ChatGPT, Claude, Perplexity, Gemini, Copilot). Os dois caminhos dependem das mesmas bases:
- conteúdo em texto real, com dados consistentes;
- metadados completos em cada página;
- dados estruturados que dizem com clareza quem é a empresa e o que ela vende;
- acesso liberado aos robôs.

Tudo o que está aqui já está aplicado no protótipo (`prototipo/`). As 15 páginas trazem os metadados no `<head>`, entre os comentários `SEO:INÍCIO` e `SEO:FIM`. Os arquivos da raiz do site também estão prontos.

## 1. Em cada página (`<head>`)

Copiar para o `<head>` de cada página o bloco entre `<!-- SEO:INÍCIO` e `<!-- SEO:FIM -->` do arquivo correspondente do protótipo. O bloco traz:

| Item | Para que serve |
|---|---|
| `<meta name="description">` | Texto que aparece no Google abaixo do título. Todas têm até 160 caracteres, para não serem cortadas |
| `<link rel="canonical">` | Endereço oficial da página. Evita conteúdo duplicado (ex.: `/Default.aspx` × `/`, com e sem `www`, `http` × `https`) |
| `<meta name="robots">` | Libera a indexação e o uso de trechos e imagens grandes nos resultados |
| Open Graph (`og:*`) e `twitter:card` | Título, descrição e imagem quando o link é compartilhado no WhatsApp, LinkedIn, Facebook ou X |
| Dados estruturados (JSON-LD) | Descrevem a empresa, o site, a página e o conteúdo para buscadores e IAs (ver abaixo) |

- **Título (`<title>`):** padrão "STEMAC Sua solução em energia - Nome da página" (lista completa em [guia-paginas-internas.md](guia-paginas-internas.md)).
- **Imagem de compartilhamento:** `images/og/stemac-compartilhamento.jpg` (1200 × 630 px). Publicar em `/images/og/`.
- **Idioma:** todas as páginas com `<html lang="pt-BR">`.

### Dados estruturados (schema.org)

Cada página tem um único bloco JSON-LD com um `@graph`:

| Tipo | Onde | O que informa |
|---|---|---|
| `Organization` | Todas | Nome, razão social, fundação (1951), sede e fábrica, telefones de vendas, assistência 24 h, SAC e WhatsApp, redes sociais (`sameAs`), áreas de atuação (`knowsAbout`) |
| `WebSite` | Todas | O site e o idioma |
| `WebPage`, `AboutPage`, `ContactPage`, `CollectionPage` | Todas | Título, descrição, endereço e data de atualização da página |
| `BreadcrumbList` | Internas | Trilha de navegação, com os mesmos nomes do breadcrumb visível |
| `Product` | Diesel, Minigen PRO, gás, data centers, BESS e painéis | Nome, descrição, marca, fabricante e imagem do produto |
| `Service` | Serviços e peças | Serviço, área atendida e canal de atendimento |
| `FAQPage` | Páginas com perguntas frequentes | Perguntas e respostas, iguais às da página |

- O `Organization` usa o mesmo `@id` em todas as páginas (`https://www.stemac.com.br/#organizacao`). É isso que faz buscadores e IAs reconhecerem a STEMAC como uma única entidade.
- **Validar depois de publicar:** [Teste de resultados aprimorados do Google](https://search.google.com/test/rich-results) e [Validador do Schema.org](https://validator.schema.org/).

## 2. Arquivos na raiz do site

| Arquivo (`prototipo/`) | Publicar em | Para que serve |
|---|---|---|
| `robots.txt` | `https://www.stemac.com.br/robots.txt` | Hoje dá erro 404. Libera o site para buscadores e assistentes de IA, bloqueia `/portal/` (área de clientes) e aponta o sitemap |
| `sitemap.xml` | `https://www.stemac.com.br/sitemap.xml` | Lista as 15 URLs novas. Substitui o sitemap atual, que tem URLs antigas e páginas órfãs |
| `llms.txt` | `https://www.stemac.com.br/llms.txt` | Resumo da empresa, dos dados principais e das páginas, em texto simples, para assistentes de IA |

- **Robôs de IA (decisão da STEMAC):** o `robots.txt` libera também os robôs que coletam conteúdo para treinar modelos (`GPTBot`, `Google-Extended`, `Applebot-Extended`). Isso aumenta a chance de a STEMAC aparecer nas respostas. Para impedir o treinamento e manter só a busca, apagar essas três linhas e deixar os robôs de busca (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot` e os de consulta `ChatGPT-User`, `Claude-User`, `Perplexity-User`).
- **Manter atualizados:** o `lastmod` do sitemap e os dados do `llms.txt` (números, faixas de potência e telefones) devem acompanhar o site. No protótipo, o script `seo.py` gera tudo de novo.

## 3. No servidor e nas ferramentas

- [ ] Publicar os redirecionamentos 301 de [arquitetura-do-site.md](arquitetura-do-site.md), cada um direto para o destino final, inclusive `/Default.aspx` → `/`.
- [ ] Forçar uma única versão do domínio: `https://www.stemac.com.br` (redirecionar `http://` e o domínio sem `www`).
- [ ] Cadastrar o site e enviar o sitemap no **Google Search Console** e no **Bing Webmaster Tools**. O Bing também alimenta a busca do ChatGPT e do Copilot.
- [ ] Conferir no Search Console, depois de 2 a 4 semanas, se as URLs novas foram indexadas e as antigas saíram.
- [ ] Manter o Perfil da Empresa no Google (sede e fábrica) com os mesmos dados de nome, endereço e telefone do site.

## 4. Conteúdo que as IAs entendem melhor

Já aplicado no protótipo; vale para qualquer página nova:
- **Texto real, nunca imagem:** tabelas, diferenciais, números e listas em HTML. IAs e buscadores não leem texto dentro de imagens.
- **Os mesmos números em todo lugar:** +150 mil geradores comercializados; +52 pontos de atendimento e 213 parceiros credenciados; faixas de potência (diesel 25 a 6.250 kVA, gás 80 a 1.400 kVA, data centers 2.250 a 6.250 kVA). Dados divergentes reduzem a confiança das IAs.
- **Respostas diretas:** as perguntas frequentes respondem na primeira frase ("De 25 a 6.250 kVA…"), o formato que as IAs costumam citar.
- **Nomes completos:** "grupos geradores a diesel", "BESS STEMAC", "motores Baudouin", em vez de siglas ou termos internos.
- **Um título principal por página** e subtítulos em ordem; descrições de imagem que dizem o que a imagem mostra.
