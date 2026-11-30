# Problemas do site atual (www.stemac.com.br)

Legenda: 🔴 crítico · 🟡 importante · 🟢 menor · **Status:** ✅ resolvido no protótipo · ⏳ a resolver
Apresentação com as evidências: Figma, página "Apresentação". Proposta de arquitetura (33 → 15 páginas, com o inventário completo): [arquitetura-do-site.md](arquitetura-do-site.md).

O refresh cobre o site inteiro, em duas frentes:

| Frente | Áreas | Problemas | ✅ | ⏳ | Guia |
|---|---|---|---|---|---|
| **1 · Home e master page** | Home, header, rodapé e base técnica | 33 | 26 | 7 | [guia-implementacao-home.md](guia-implementacao-home.md) |
| **2 · Páginas internas** | Dados desatualizados e páginas internas | 34 | 28 | 6 | [guia-paginas-internas.md](guia-paginas-internas.md) |
| **Total** | | **67** | **54** | **13** | |

---

# Frente 1 · Home e master page

## Home

| | Problema | Status |
|---|---|---|
| 🔴 | Nenhum produto aparece na home | ✅ Seção Soluções (diesel, gás, data centers) |
| 🔴 | Todo o conteúdo abaixo do banner é imagem com texto embutido: não é indexado, não é acessível e não é editável | ✅ Conteúdo em HTML |
| 🔴 | Sem H1 no desktop | ✅ H1 no hero |
| 🔴 | Nenhum CTA entre o banner e o rodapé | ✅ CTAs por seção + formulário na home |
| 🔴 | BESS escondido no 1º slide do carrossel, sem texto e com alt vazio | ✅ Seção BESS STEMAC |
| 🔴 | Nenhuma prova social (clientes, números) | ✅ Faixa de clientes + números |
| 🔴 | ~2,5 MB de imagens só nas seções abaixo do banner | ✅ WebP com carregamento tardio |
| 🔴 | No celular, ~6.000 px de texto em imagem, ilegível sem zoom | ✅ |
| 🟡 | Carrossel de banners com alt vazio ou errado, links diferentes entre desktop e mobile, autoplay sem pausa e peça de "70 anos / 2021" | ✅ Substituído pelo hero |
| 🟡 | Os 9 cartões "INFO" descrevem o organograma interno, não o benefício para o cliente | ✅ |
| 🟡 | Animações de entrada em todos os blocos | ✅ Removidas |
| 🟡 | Dois widgets flutuantes (WhatsApp e Octadesk) disputando o mesmo canto | ✅ Só o botão flutuante do WhatsApp, com efeito de pulso; o chat Octadesk sai |
| 🟢 | Meta description cita "UPS diesel" e não menciona BESS | ✅ Nova description |
| 🟢 | Typos: "assitência", "sobredimensionado", alt "voce" e "credito" | ✅ Saem com o conteúdo antigo |

## Header

| | Problema | Status |
|---|---|---|
| 🟡 | Logo em PNG de 260×55 px, borrado em telas retina | ✅ Logo em SVG |
| 🟡 | Item "Blog" aponta para um domínio sem HTTPS válido | ✅ Removido do menu |
| 🟢 | Item "Loja" oculto no menu (`display: none`), com `javascript:;`: código que sobrou e não aparece para o visitante. Os links visíveis da loja funcionam | ✅ Removido no guia |
| 🟢 | `tel:+08007893800` (o "+" quebra a ligação), `height"30"` sem "=", link da loja em `http://` (abre, via redirecionamento para `https`) | ✅ Corrigido no guia |
| 🟢 | "Econtre" no `title`; `<a>` envolvendo `<li>` (HTML inválido) | ⏳ |

## Rodapé

| | Problema | Status |
|---|---|---|
| 🔴 | Telefones de vendas e da assistência 24h não aparecem | ✅ |
| 🟡 | Mapa do site incompleto (sem Data Centers, Trabalhe Conosco, Área do Cliente) e com grafias inconsistentes | ✅ |
| 🟡 | Títulos de coluna misturados com links | ✅ |
| 🟡 | "Política de Privacidade" abre `Termos-de-uso.aspx` (a política existe, mas numa URL de termos, e não há página de termos); "Preferências" só leva a uma seção da política, sem central de cookies | ✅ |
| 🟢 | Redes sociais sem nome acessível, copyright sem ano, imagens sem `alt` | ✅ |

## Base técnica, SEO e LGPD

Tudo aqui fica na master page e vale para o site inteiro.

| | Problema | Status |
|---|---|---|
| 🔴 | Dois jQuery: o 1.11 + migrate sobrescrevem o 3.6.0 (risco de bugs e CVEs) | ⏳ |
| 🟡 | CSS do Bootstrap 3 com JS do Bootstrap 5 | ⏳ |
| 🟡 | Scripts carregados sem uso (Revolution Slider, CubePortfolio, Fancybox, CounterUp) | ⏳ |
| 🟡 | robots.txt retorna 404 | ✅ `robots.txt` pronto, com o sitemap novo e os robôs de IA liberados (publicar na raiz) |
| 🟡 | Sem Open Graph, canonical e schema `Organization` | ✅ Canônico, Open Graph e dados estruturados (empresa, página, trilha, produto e FAQ) nas 15 páginas, mais `sitemap.xml` e `llms.txt` |
| 🟡 | Dois IDs de GTM; o evento de conversão do Ads dispara em toda visita | ⏳ Validar com a mídia |
| 🟡 | Banner de cookies sem opção de recusar; GTM dispara antes do consentimento | ✅ Banner com "Recusar opcionais" e central de preferências; tags com Google Consent Mode (padrão negado), conforme o guia |
| 🟡 | Blog sem certificado HTTPS válido | ⏳ |
| 🟢 | Cabeçalhos `X-AspNet-Version` e `X-Powered-By` expõem versões | ⏳ |

---

# Frente 2 · Páginas internas

## Dados desatualizados

A home e as páginas internas já prototipadas usam os dados da apresentação institucional. Com os Lotes 1 e 2, todos os dados da tabela abaixo estão corrigidos no protótipo.

| Dado | Site atual | Correto | Status |
|---|---|---|---|
| Geradores comercializados | +120 mil | +150 mil | ✅ Quem somos e Aplicações |
| Tempo de empresa | 70 anos | 75 anos | ✅ Quem somos |
| Rede de atendimento | 50 operações em 24 estados (Estrutura, Serviços) | +52 pontos + 213 parceiros credenciados | ✅ Serviços e peças |
| Engenheiros e projetistas | +80 (Estrutura) | +30 | ✅ Quem somos |
| Contratos de manutenção | +3.800 grupos geradores (Estrutura) | +4 mil equipamentos sob contrato | ✅ Serviços e peças e Quem somos |
| Solução remota | 51% | +60% dos incidentes, sem custo | ✅ Serviços e peças |
| Peças | +8 mil itens | 25 mil SKUs, +130 mil itens, envio a capitais em 24h | ✅ Serviços e peças |
| Fábrica | 62.000 m²; 1.500/mês (Estrutura) | 65 mil m²; +1 mil/mês | ✅ Quem somos (#fabrica) |
| Data centers (DCP) | 2.250 a 6.250 kVA | O site está certo: manter 2.250 a 6.250 kVA (dado confirmado depois da apresentação, que cita 1.250 a 5.625 kVA) | ✅ Data centers |
| Gás | Motores identificados como Weichai | Marca Baudouin (do grupo Weichai), como na apresentação. A potência segue 80 a 1.400 kVA (dado confirmado depois da apresentação, que cita 75 kVA) | ✅ Página de gás |
| BESS | 2 a 8 baterias | 1 a 8 baterias de 10 kWh | ✅ BESS STEMAC |
| Nome do produto | "Powerbox, o BESS da STEMAC by WEG" | BESS STEMAC (página, menu e title; URL nova `bess-stemac.aspx`, com 301 de `POWERBOX.aspx`) | ✅ BESS STEMAC |
| Visão institucional | "…até o ano de 2025" | Prazo vencido: reescrever | ✅ Quem somos (texto da home) |
| Posicionamento | "Líder na fabricação e comercialização de grupos geradores no mercado brasileiro" (Exportação) | "Uma das maiores empresas de engenharia do segmento" e "a maior fábrica de grupos geradores da América Latina" | ✅ Exportação |

## Páginas internas

| | Problema | Status |
|---|---|---|
| 🟡 | contato.aspx tem 15 campos; endereço, complemento e CEP são obrigatórios | ✅ Formulário enxuto, igual ao da home (nome, e-mail, telefone, cidade/UF, assunto e mensagem) |
| 🟡 | contato.aspx e a Área do cliente (`financeiro.aspx`) abrem o comunicado sobre fraudes em boletos num modal por cima do conteúdo, a cada visita | ✅ Aviso fixo no topo das duas páginas, com o comunicado completo expansível |
| 🟡 | 31 das 32 páginas internas usam o mesmo `<title>` ("STEMAC GRUPOS GERADORES"); só a de geradores a diesel tem título próprio | ✅ Título único nas 15 páginas, no padrão "STEMAC Sua solução em energia - Nome da página" |
| 🟡 | Breadcrumb "NOVO SITE > HOME > EXPORTAÇÃO" em 30 páginas internas (invisível no banner azul, mas lido por buscadores e leitores de tela) | ✅ Breadcrumb com o caminho real em todas as internas |
| 🟡 | Estrutura: indicadores num infográfico em imagem, desatualizados e com "Parceria com fornecedores mundialmente reconhecidos" | ✅ Indicadores em HTML, com os números da apresentação (Quem somos, `#fabrica`) |
| 🟡 | BESS: diferenciais e tabela técnica publicados como imagens, com `alt="Duogen"` (nome de outro produto) nas 3 imagens da página | ✅ Diferenciais e tabela em HTML, com os dados da apresentação |
| 🟡 | Serviços e peças: pacotes "Revisão Elétrica e Mecânica Básica/Avançada" | ✅ Revisão Programada e Manutenção Corretiva |
| 🟡 | Gás: diferenciais falam só do motor; faltam as aplicações (geração elétrica, térmica e cogeração) | ✅ Aplicações em destaque e recursos do motor como detalhe |
| 🟡 | Data Centers: diferenciais falam só de serviço; faltam os de produto (Baudouin, carenagem acústica, silenciosos hospitalares) | ✅ Diferenciais de produto, com o serviço numa frase |
| 🟡 | Aplicações e referências: PDFs dos segmentos desatualizados | ⏳ Aguardar PDFs novos do marketing |
| 🟡 | Responsabilidade socioambiental: conteúdo parado (último balanço social de 2016) | ⏳ Validar com o institucional |
| 🟢 | Atributos `title` trocados no menu de produtos (Minigen PRO, Powerbox, Data Centers) | ✅ Menu novo sem `title` |
| 🟡 | Páginas antigas ainda no ar: Minigen 25/32 kVA, Duo Solda/Energia e UPS rotativa saíram do menu e do rodapé (links comentados no HTML), mas continuam acessíveis. Minigen e UPS ainda estão no sitemap, e a Duo Solda exibe uma cópia da home antiga. Duas páginas antigas de diesel (`GruposGeradoresDiesel.aspx` e a das linhas Sprint e GL) seguem no ar, com faixas e textos desatualizados, e o Minigen PRO, a Garden e o Duogen ainda apontam para elas | ⏳ Redirecionar (301) para a página da família mais próxima e tirar do sitemap |
| 🟡 | Duogen e Supervisão remota estão no menu Produtos, mas não constam do portfólio da apresentação | ⏳ Comercial valida se continuam |
| 🟡 | Minigen PRO e Minigen PRO Garden: mesmo título, mesmo texto e alt trocado (a Garden diz "MINIGEN PRO disponível para operar") | ✅ Uma página, com a Garden como versão (`#garden`), como na apresentação |
| 🟡 | Operações: só 7 palavras de texto; mapa, unidades e contatos são imagens | ⏳ Canais e contatos já em HTML (Contato e unidades); falta a lista dos +52 pontos, a receber do comercial |
| 🟡 | UPS rotativa (página órfã, ainda no sitemap): catálogo técnico do Rotabloc (IEM) de julho de 2015 | ⏳ Se o produto continuar, atualizar o catálogo e voltar ao menu |
| 🟢 | Textos alternativos copiados: "Mapa unidades" nos ícones da Área do cliente, "Icone tensão" 8 vezes na UPS, "Painel baixa pressãoc" nos Painéis, "Icone premiação" no motor do Duogen | ✅ Textos alternativos descritivos em todas as imagens das páginas novas |
| 🟢 | Gestão de qualidade: prêmios e reconhecimentos numa imagem única | ✅ Lista em HTML, com os certificados ISO (válidos até 09/2027) |
| 🟢 | Erros de digitação: "smarphone" (Supervisão remota) | ✅ Texto novo em Painéis e monitoramento |
