# Refresh do site STEMAC · Frente 2: páginas internas

O refresh cobre o site inteiro, em duas frentes. Este guia trata da **Frente 2**: conteúdo e template das páginas internas, página a página. A **Frente 1** (home, header, rodapé e base técnica da master page) está em [guia-implementacao-home.md](guia-implementacao-home.md); o diagnóstico completo, em [problemas-site-atual.md](problemas-site-atual.md).

Os dados seguem a apresentação institucional, que é a fonte de verdade do projeto. Header, rodapé, logo e CSS globais chegam pela master page (Frente 1); as páginas internas herdam esses elementos sem trabalho extra.

**Arquitetura:** a proposta reduz o site de 33 para 15 páginas (o inventário completo das 33 está no documento), com redirecionamentos 301 para as que saem. Ver [arquitetura-do-site.md](arquitetura-do-site.md). As seções abaixo descrevem o conteúdo de cada página atual; ao fundir páginas, o conteúdo vai para a seção correspondente da página de destino.

## Template das páginas internas

Referência: [prototipo/grupos-geradores-a-gas.html](prototipo/grupos-geradores-a-gas.html), a primeira página interna prototipada.

- **CSS:** `home-refresh.css` (tokens e componentes compartilhados) + `interna-refresh.css` (componentes das internas), nesta ordem. Header e rodapé chegam pela master page.
- **Componentes:** hero interno claro com breadcrumb real, H1, números-chave e botões; faixa de foto (`hr-photoband`, só nas páginas de produto, logo abaixo do hero); âncoras (para páginas longas ou que reúnem conteúdos); diferenciais em lista com régua; lista numerada; tabela técnica em HTML com rolagem lateral no celular; downloads; cases; FAQ; "Veja também".
- **Componentes do Lote 1:** abas (`hr-tabs`, para 60/50 Hz); barra do catálogo com filtros por potência e motor (`hr-catalog`); faixas por fabricante ou linha (`hr-families`); versões do produto com imagem (`hr-versions`); bloco texto + imagem para subprodutos e seções de páginas fundidas (`hr-split`); lista com traço vermelho (`hr-bullets`).
- **Componentes do Lote 2:** foto de ambiente no hero e nos blocos texto + imagem (`hr-page-hero__media--photo`, sem o efeito de mesclagem das fotos de produto); painéis de aba com conteúdo editorial (`hr-tab-panel`); linha do tempo (`hr-timeline`, com a variante compacta para prêmios); subtítulo (`hr-subtitle`); números editoriais da home (`hr-figures`) também nas internas.
- **Componentes do Lote 3:** aviso fixo (`hr-notice`, no lugar de modais, com o texto completo num `<details>`); canais de atendimento (`hr-channels`); unidades (`hr-units`); texto jurídico com índice fixo (`hr-legal`, `hr-toc`, `hr-prose`); central de preferências de cookies (`hr-consent`, com chaves `hr-switch`).
- **Linha do tempo com fotos (`hr-tl`, em Quem somos):** linha central que se preenche em azul-marinho conforme a rolagem, com um ponto que acompanha o meio da tela, e marcos alternados (texto de um lado, foto do outro) que aparecem ao entrar na tela. No celular, a linha vai para a esquerda e os marcos ficam empilhados. Sem JS ou com "reduzir movimento", tudo aparece sem animação.
  - [ ] Marketing: fotos originais das décadas em alta resolução (pelo menos 800 px de largura). As atuais são as miniaturas da página institucional (300 px).
- **JS:** `interna-refresh.js` (puro, sem dependências) cuida das abas, com teclado (setas, Home e End), dos filtros do catálogo e da linha do tempo. Carregar só nas páginas que usam abas ou catálogo. Um link com a âncora de um painel (ex.: `#hospitais`) abre a aba correspondente. Sem JS, todas as abas aparecem abertas e a tabela inteira fica visível.
- **Rodapé:** nas internas, a faixa "Solicite gratuitamente seu estudo de viabilidade" fica ativa.
- **No protótipo:** header e rodapé ficam em `prototipo/_partes/`; depois de editá-los, rodar `python3 sincronizar.py` na pasta `prototipo/` para aplicar em todas as páginas. As 15 páginas da nova arquitetura já estão no mapa `PAGINAS` do `proto.js`, para a navegação local funcionar. O selo tracejado "A validar" (`.proto-validar`, em `proto.css`) marca as seções que dependem de validação; ele existe só no protótipo.
- **Tabelas técnicas (padrão de alinhamento):** primeira coluna (identificação da linha, ex.: Modelo) à esquerda; **todas as demais colunas, números e textos, centralizadas** (título e valor); títulos de grupo (ex.: Standby, Prime, COP) centralizados sobre o bloco; espaçamento igual dos dois lados (12 px) em todas as células, sem exceções por coluna. Notas como "*" ficam fora do alinhamento (`<span class="hr-spec__ref">*</span>`). Variante zebrada: `hr-spec--zebra`, começando pela linha mais escura.
- **Tabelas técnicas (padrão de conteúdo, igual em todas as páginas):**
  - **Nome da seção:** "Tabela técnica." (âncora `#tabela`, link "Tabela técnica" nas âncoras e "Ver tabela técnica" no hero) em todas as páginas; a linha a que a tabela se refere vai no texto ao lado do título. Única exceção: o diesel usa "Catálogo de modelos." (`#catalogo`, destino de 301), porque reúne 82 modelos com filtros e a tabela é só um resumo; os dados completos estão nas fichas em PDF.
  - **Componente:** sempre `hr-spec hr-spec--zebra` (mais `hr-spec--wide` quando passa de ~9 colunas), seguido do aviso `hr-spec__hint` ("Deslize a tabela…", só aparece no celular). Em seção de fundo cinza (`hr-section--soft`), a faixa da zebra fica branca automaticamente.
  - **Ordem das colunas:** Modelo › Standby › Prime › COP › Motor › Consumo › dimensões (Aberto, Carenado) › Ficha técnica. Só entram as colunas que a linha tem.
  - **1ª coluna:** o modelo. Sem código de modelo, a potência principal da linha: Standby no catálogo diesel, DCP / PRP em data centers (nesse caso o grupo e o subtítulo da coluna levam `hr-spec__lead`, para ficarem à esquerda). Nunca uma numeração ("Nº").
  - **Potências:** grupo por regime (Standby, Prime, COP, DCP / PRP, DCR / ESP) com as unidades como subtítulo (kVA, kWe, CV).
  - **Motor:** só o modelo, com o título "Motor". Quando há mais dados, vira grupo "Motor" com Marca, Modelo e Cil. A marca só vira coluna quando varia (catálogo diesel); se for sempre a mesma, vai para a legenda ("motores Baudouin").
  - **Unidades:** sempre no cabeçalho, como subtítulo do grupo ou entre parênteses na linha de baixo ("Consumo<br>(l/h)"). Dimensões em uma coluna "C × L × A (mm)" e massa em "Massa (kg)".
  - **Legenda (`<caption>`, abaixo da tabela):** frequência e motor › definições dos termos › notas (*) › "— : não disponível". Termos com maiúscula: Standby, Prime, COP.
  - **Abas de frequência:** a frequência principal do público vem primeiro (60 Hz no Brasil; 50 Hz na exportação).
- **Faixa de foto (páginas de produto):** composição visual, não ilustração do produto. Ocupa a largura total da tela, com altura controlada (de 280 a 440 px no desktop, 220 px no celular) e a foto em `object-fit: cover`; o enquadramento se ajusta em `object-position`. Overlay preto puro (`#000`, 60% de opacidade). Usar foto real do ambiente de operação, com pelo menos 2.400 px de largura, em WebP. Nada de banco de imagens nem render. Na página de gás, a foto é **provisória** (geradores na fábrica).
- [ ] Fotos reais em operação para cada página de produto: diesel, Minigen PRO, gás, data centers, BESS STEMAC e painéis (marketing).
- **Seção azul-marinho (regra):** toda página interna tem pelo menos uma seção com fundo azul-marinho (`hr-section--navy`), normalmente a das informações principais da página (diferenciais, números, canais). Não usar o fundo escuro em seções com tabela técnica ou com foto de produto de fundo branco, nem na seção logo abaixo da barra de âncoras (que é branca), para não criar contraste com ela; isso vale para todas as páginas com âncoras. Também não deixar duas seções escuras seguidas, nem a seção escura colada na faixa azul-marinho do rodapé. As variantes escuras de diferenciais, números, faixas, listas, canais e links já estão em `interna-refresh.css`.

  | Página | Seção azul-marinho |
  |---|---|
  | Gás | Projetos |
  | Diesel | Cinco fabricantes de motores |
  | Minigen PRO | Vantagens |
  | Data centers | Projetos |
  | BESS STEMAC | Diferenciais e "indicado para" |
  | Painéis e monitoramento | Transferência e paralelismo |
  | Serviços e peças | Centro de distribuição de peças |
  | Aplicações e referências | Projetos especiais |
  | Exportação | Projetos internacionais |
  | Quem somos | Fábrica e estrutura |
  | Governança e sustentabilidade | Sustentabilidade |
  | Contato e unidades | Formulário |
  | Área do cliente | Serviços online |
  | Política de privacidade | Seus dados, seus direitos (resumo com o contato do encarregado) |
- **Botões e links com seta:** o texto escondido para leitores de tela (ex.: `<span class="sr-only"> (abre em nova aba)</span>`) vai **depois** da seta, nunca entre o texto e a seta. No meio, ele conta como mais um item do espaçamento e dobra a distância até a seta (24 px no lugar de 12 px nos botões; 10 px é o padrão dos links).
- **Regras:** nada de conteúdo em imagem (tabelas, diferenciais e indicadores sempre em HTML); `<title>` próprio no padrão "STEMAC Sua solução em energia - Nome da página" (lista em "Todas as páginas internas"); texto alternativo descritivo em toda imagem.
- **Pendências da página de gás:** a tabela técnica usa os dados do site atual (7 modelos, de 80 a 1.400 kVA, 60 Hz), com o motor identificado como Baudouin, marca de motores do grupo Weichai. A faixa de potência é **80 a 1.400 kVA** (dado atualizado depois da apresentação, que cita 75 kVA). Falta o catálogo em PDF; confirmar os recursos de controle do motor para a linha Baudouin; autorização para citar TBG, Centro Empresarial Nações Unidas e ULBRA.

## Protótipo das páginas internas

As 15 páginas da nova arquitetura estão prototipadas (home + 14 internas, em 3 lotes). Cada arquivo do protótipo tem o nome da URL nova de produção (`grupos-geradores-a-diesel.html` → `grupos-geradores-a-diesel.aspx`). As URLs seguem as boas práticas (minúsculas, hífen e nome que descreve a página); as que mudam recebem 301 da URL antiga, conforme [arquitetura-do-site.md](arquitetura-do-site.md). As seções que recebem os redirecionamentos 301 têm a âncora indicada em [arquitetura-do-site.md](arquitetura-do-site.md).

| Lote | Página | Arquivo | Situação |
|---|---|---|---|
| — | Grupos geradores a gás | `grupos-geradores-a-gas.html` | Pronta (template) |
| 1 | Grupos geradores a diesel | `grupos-geradores-a-diesel.html` | Pronta |
| 1 | Minigen PRO | `minigen-pro.html` | Pronta |
| 1 | Data centers | `geradores-data-centers.html` | Pronta |
| 1 | BESS STEMAC | `bess-stemac.html` | Pronta |
| 1 | Painéis e monitoramento | `paineis-e-monitoramento.html` | Pronta |
| 2 | Serviços e peças | `servicos-e-pecas.html` | Pronta |
| 2 | Aplicações e referências | `aplicacoes-e-referencias.html` | Pronta |
| 2 | Exportação | `exportacao.html` | Pronta |
| 2 | Quem somos | `quem-somos.html` | Pronta |
| 2 | Governança e sustentabilidade | `governanca-e-sustentabilidade.html` | Pronta |
| 3 | Contato e unidades | `contato.html` | Pronta |
| 3 | Área do cliente | `area-do-cliente.html` | Pronta |
| 3 | Política de privacidade | `politica-de-privacidade.html` | Pronta |

**Lote 1 · o que mudou e o que falta**
- **Diesel:** o catálogo usa os mesmos 82 modelos do catálogo atual (65 em 60 Hz e 17 em 50 Hz), agora numa tabela HTML com abas de frequência e filtros por potência e motor. As fichas em PDF continuam com os mesmos links; os modelos sem ficha têm o botão "Consultar" no WhatsApp, como hoje. As faixas por fabricante vêm da apresentação (p. 17). A seção `#duogen` está marcada como **a validar**.
- **Minigen PRO:** a página reúne o Minigen PRO e o PRO Garden. A apresentação (p. 18) mostra a Garden como uma das três versões (aberta, carenada silenciada e Garden), por isso ela não tem selo. A tabela técnica (dimensões das versões aberta e carenada) também vem da apresentação.
- **Data centers:** os diferenciais de produto são a lista principal, e os de serviço viraram uma frase. A tabela é a do site atual (13 modelos, 2.250 a 6.250 kVA). A seção `#ups` (UPS rotativa) está marcada como **a validar**; a apresentação cita um case com UPS rotativa (Morumbi Shopping).
- **BESS STEMAC:** diferenciais, "como funciona" e tabela agora em HTML. A tabela está marcada como **a validar com a engenharia**: as potências e tensões vêm da tabela atual, feita para baterias de 11,5 kWh, e a coluna "Marca" (WEG) saiu. O material comercial em PDF aguarda a versão "BESS STEMAC".
- **Painéis e monitoramento:** reúne Painéis de controle e força e Supervisão remota (`#monitoramento`, **a validar**). A isolação da média tensão segue a apresentação (**até 36 kV**); o site atual diz 24 kV.
  - [ ] Engenharia: confirmar a classe de isolação da média tensão.
**Lote 2 · o que mudou e o que falta**
- **Serviços e peças:** os números da apresentação (p. 9 a 12) em HTML. Os pacotes de revisão elétrica e mecânica saíram, e ficaram Revisão Programada e Manutenção Corretiva. Os documentos são os mesmos do site atual.
  - [ ] Confirmar se a política de garantia, que é de 2016, continua válida.
  - [ ] Marketing: manter ou não os logos de marcas do bloco "Peças originais" (ficaram de fora).
- **Aplicações e referências:** os modos de operação (emergência, ponta, cogeração e contínua), os seis segmentos em abas (ver [arquitetura-do-site.md](arquitetura-do-site.md)) e os 12 projetos especiais da apresentação (p. 25 a 30). As listas "Quem já usa" são as do site atual. Os folders em PDF aparecem como "a atualizar" até chegarem os novos.
  - [ ] Autorização para citar os nomes dos projetos especiais e dos clientes.
- **Exportação:** o posicionamento novo e as tabelas de 50 Hz (18 modelos) e 60 Hz (30 modelos) do site atual em abas, com os casos de Cuba da apresentação. As dimensões das carenagens SL e SSL ficaram só no catálogo em PDF.
  - [ ] Confirmar se o catálogo de exportação em PDF está atualizado.
- **Quem somos:** reúne Institucional, Estrutura (`#fabrica`) e Gestão de qualidade (`#qualidade`), com o selo de fusão **a validar**. Missão, visão e valores são os da home. A história resume as décadas do texto atual. A parte do Grupo Weichai traz os números da apresentação (p. 14).
- **Governança e sustentabilidade:** reúne Governança corporativa e Responsabilidade socioambiental (`#sustentabilidade`, **a validar**). Os documentos (balanço, transparência salarial e recuperação judicial) são os mesmos do site atual. O balanço social de 2016 saiu.
  - A marca STEMAC S/A Participações não é mais usada: a página fala só da STEMAC, sem o logo e sem o organograma da holding.
**Lote 3 · o que mudou e o que falta**
- **Contato e unidades:** os 8 canais de atendimento, antes em imagens, agora em HTML com ícones Phosphor. O formulário é o mesmo da home, com 6 campos obrigatórios (antes eram 15), e mais assuntos (fornecedores, imprensa, gestão ambiental e SAC). O aviso de fraudes ficou fixo no topo. A seção `#unidades` (antes Operações) mostra a sede, a fábrica e o mapa de cobertura.
  - [ ] Comercial: enviar a lista dos +52 pontos de atendimento (cidade, endereço e telefone) para publicar em HTML.
  - [ ] Aprovar a fusão com Operações.
- **Área do cliente:** os três acessos (segunda via de boleto, documentos e manuais técnicos) levam aos mesmos sistemas de hoje (cobrança Nexx e Portal de Documentos). O aviso em imagem virou texto, e o modal virou aviso fixo.
  - [ ] Financeiro: o comunicado de fraudes traz (51) 2131-3838 e WhatsApp (51) 99187-1893; a Área do cliente traz (51) 2131-3848 e WhatsApp (51) 99290-9598. Confirmar os números certos.
- **Política de privacidade:** o texto é o mesmo do site atual, palavra por palavra (2.925 palavras, conferido), organizado em 13 seções com índice fixo. A central de preferências de cookies (`#preferencias`) é o destino do link "Preferências de cookies" do rodapé; em produção, ela usa o mesmo gerenciador de consentimento do banner, com a opção de recusar.
  - [ ] Jurídico: revisar o texto (ex.: "Lei de Geral de Proteção de Dados", erro do original) e o nome do encarregado (DPO).
- **Fotos provisórias nas faixas:** diesel e data centers usam fotos da apresentação; Minigen PRO, BESS e painéis usam imagens da home. Todas estão marcadas no HTML.

**Regra para todas as páginas:** usar a mesma formulação dos números. Rede de atendimento: **"+52 pontos de atendimento e 213 parceiros credenciados"**, não "52 operações em 24 estados", porque a apresentação não cita a quantidade de estados.

---

## Estrutura
[estrutura.aspx](https://www.stemac.com.br/estrutura.aspx)

Os indicadores estão num **infográfico em imagem**. Recriar em HTML (texto real, editável e indexável), com os números abaixo.

| Hoje (infográfico) | Novo |
|---|---|
| Mais de 50 operações em 24 estados | +52 pontos de atendimento e 213 parceiros credenciados |
| 62.000 m² de área construída | 65 mil m² de área construída |
| Mais de 120.000 grupos geradores comercializados | +150 mil grupos geradores comercializados |
| Mais de 80 engenheiros e projetistas | +30 engenheiros e projetistas |
| Mais de 3.800 grupos geradores com contrato de Revisão Programada | +4 mil equipamentos sob contrato de manutenção preventiva |
| Centro de peças com mais de 8 mil itens | 25 mil SKUs e +130 mil itens em estoque |
| "Parceria com fornecedores mundialmente reconhecidos" | "Atuação nacional e internacional" |
| Capacidade de 1.500 grupos geradores/mês (texto da página) | +1 mil grupos geradores/mês |

## Serviços e peças
[servicos-e-pecas.aspx](https://www.stemac.com.br/servicos-e-pecas.aspx)

| Hoje | Novo |
|---|---|
| "…em suas mais de 50 operações distribuídas em 24 estados do país" | "…em seus +52 pontos de atendimento e 213 parceiros credenciados" |
| Pacotes "Revisão Elétrica e Mecânica Básica", "Revisão Elétrica Avançada" e "Revisão Mecânica Avançada" | Revisão Programada (planos personalizados de manutenção preventiva) e Manutenção Corretiva |

- [ ] Manter ou remover os logos de marcas no bloco "Peças originais"?

## Grupos geradores a gás
[GruposGeradoresGas.aspx](https://www.stemac.com.br/GruposGeradoresGas.aspx)

| Hoje | Novo |
|---|---|
| Motores identificados como "Weichai" | "Baudouin", a marca de motores do grupo Weichai, como na apresentação |

- **Diferenciais:** o site lista recursos do motor (ignição eletrônica, mistura ar/combustível, sensor de detonação, controle do turbo); a apresentação lista aplicações (geração elétrica, geração térmica e cogeração). As duas listas se completam: usar as **aplicações** como destaque e manter os recursos do motor como detalhe técnico.
- [ ] Engenharia: confirmar se os recursos do motor valem para a linha Baudouin e enviar a tabela técnica atualizada.

## Data centers
[geradores-data-centers.aspx](https://www.stemac.com.br/geradores-data-centers.aspx)

- **Potência:** manter **2.250 a 6.250 kVA**, como no site atual (dado atualizado depois da apresentação, que cita 1.250 a 5.625 kVA).
- **Diferenciais:** o site fala de serviço (projeto sob medida, comissionamento, pós-venda nacional); a apresentação fala do produto (motores Baudouin, carenagem acústica de alta resistência, pintura para ambientes agressivos, confiabilidade contínua, versões abertas e silenciadas, silenciosos hospitalares). Usar os **diferenciais de produto** como lista principal e resumir os de serviço em uma frase.
- [ ] Comercial: validar a lista final de diferenciais.

## BESS STEMAC (antigo Powerbox)
[POWERBOX.aspx](https://www.stemac.com.br/POWERBOX.aspx)

| Hoje | Novo |
|---|---|
| "Powerbox, o BESS da STEMAC by WEG" (título e texto) | BESS STEMAC (texto da página, menu, `<title>` e description) |
| 2 a 8 baterias (tabela) | 1 a 8 baterias de 10 kWh (10 a 80 kWh) |
| "Diferenciais POWERBOX": ruído zero, fácil instalação, autonomia à sua escolha, dimensões reduzidas | "Diferenciais": instalação simplificada, autonomia energética segura, sem ruído ou fumaça, sem exigir painéis solares |

- Os diferenciais (`images/powerbox-icones.jpg`) e a tabela técnica (`images/powerbox-tabela.png`) são **imagens**. Recriar os dois em HTML: diferenciais com ícones Phosphor e texto, e a tabela como `<table>` (potência, tensão, baterias de 10 kWh e marca).
- As 3 imagens da página usam `alt="Duogen"` e `title="Duogen"`. Corrigir: texto alternativo descritivo nas imagens que ficarem e `title` removido.
- O material para download ainda é `SGG_Material comercial_Powerbox_V04.pdf`. Pedir ao marketing a versão "BESS STEMAC" e trocar o botão-imagem por um link de texto.
- A URL passa a ser `bess-stemac.aspx`, com redirecionamento 301 de `POWERBOX.aspx`.

## Demais produtos
[minigen.aspx](https://www.stemac.com.br/minigen.aspx) · [minigen-pro.aspx](https://www.stemac.com.br/minigen-pro.aspx) · [minigen-pro-garden.aspx](https://www.stemac.com.br/minigen-pro-garden.aspx) · [duogen.aspx](https://www.stemac.com.br/duogen.aspx) · [GrupoGeradorDuoSoldaEnergia.aspx](https://www.stemac.com.br/GrupoGeradorDuoSoldaEnergia.aspx) · [paineis-de-controle-e-forca.aspx](https://www.stemac.com.br/paineis-de-controle-e-forca.aspx) · [supervisao-remota.aspx](https://www.stemac.com.br/supervisao-remota.aspx) · [ups-rotativa.aspx](https://www.stemac.com.br/ups-rotativa.aspx)

- **Páginas órfãs:** Minigen 25/32 kVA, Duo Solda/Energia e UPS rotativa já saíram do menu e do rodapé (os links estão comentados no HTML), mas as páginas continuam no ar. Minigen e UPS ainda estão no `sitemap.xml`, e a Duo Solda exibe uma cópia da home antiga. Redirecionar cada uma (301) para a página da família mais próxima (ex.: Minigen → Minigen PRO) e tirá-las do sitemap. As duas páginas antigas de diesel, `GruposGeradoresDiesel.aspx` e `grupos-geradores-diesel-330-3438-kva.aspx` (linhas Sprint e GL), também saem, com 301 para a página de diesel; hoje o bloco "Outras soluções" do Minigen PRO, da Garden e do Duogen aponta para elas.
- [ ] **Comercial: validar o portfólio do menu.** A apresentação traz diesel (com o Minigen PRO de 25, 32 e 42 kVA), data centers, painéis de controle e força, gás e BESS. Duogen e Supervisão remota estão no menu, mas não aparecem nela.
- **Minigen PRO e PRO Garden:** mesmo H1 ("25, 32 e 42 kVA") e o mesmo texto. A Garden diz "MINIGEN PRO disponível para operar" e usa `alt="Minigen PRO"`. Escrever o que diferencia a Garden ou unificar as duas numa página com as duas versões.
- **UPS rotativa:** se o produto continuar, atualizar o catálogo do Rotabloc (parceria IEM), que é de julho de 2015, e voltar a página ao menu; se não, aplicar o 301 acima.
- **Textos alternativos:** "Icone tensão" se repete nos 8 ícones da UPS; nos Painéis, "Painel baixa pressãoc" e "Painel média pressãoc" devem ser "Painel de baixa tensão" e "Painel de média tensão"; no Duogen, o ícone de motor está como "Icone premiação".
- **Supervisão remota:** "smarphone" → "smartphone".
- **Boa referência:** a página de geradores a diesel já tem título próprio e um catálogo em HTML com fichas técnicas atualizadas até 11/2026. Usar como modelo das demais.

## Exportação, Operações e Gestão de qualidade
[exportacao.aspx](https://www.stemac.com.br/exportacao.aspx) · [operacoes.aspx](https://www.stemac.com.br/operacoes.aspx) · [gestao-de-qualidade.aspx](https://www.stemac.com.br/gestao-de-qualidade.aspx)

- **Exportação:** trocar "Líder na fabricação e comercialização de grupos geradores no mercado brasileiro" pelo posicionamento da apresentação ("uma das maiores empresas de engenharia do segmento"; "a maior fábrica de grupos geradores da América Latina").
- **Operações:** a página tem só 7 palavras; o mapa, as unidades e o bloco "Fale conosco" são imagens. Publicar a lista de unidades em HTML (cidade, endereço, telefone), coerente com os +52 pontos de atendimento, e manter o mapa como apoio visual.
- **Gestão de qualidade:** prêmios e reconhecimentos estão numa imagem única; publicar como lista em HTML. Os certificados ISO 9001 (INMETRO e UKAS) estão válidos até 13/09/2027; não precisam de troca agora.

## Área do cliente e Política de privacidade
[financeiro.aspx](https://www.stemac.com.br/financeiro.aspx) · [Termos-de-uso.aspx](https://www.stemac.com.br/Termos-de-uso.aspx)

- **Área do cliente:** abre o mesmo modal sobre fraudes do contato; trocar por aviso fixo. Os ícones de boleto e documentos usam `alt="Mapa unidades"`.
- **Política de privacidade:** o conteúdo existe, mas está em `Termos-de-uso.aspx`. Publicar em `politica-de-privacidade.aspx` (com 301 da URL antiga) e criar uma página de termos de uso, se houver. O link "Preferências" do rodapé precisa abrir a central de cookies, não uma seção da política.

## Institucional
[institucional.aspx](https://www.stemac.com.br/institucional.aspx)

- Visão com prazo vencido ("…até o ano de 2025"). Usar a versão da home: "Liderar o mercado brasileiro e ser referência mundial em soluções energéticas, unindo tradição e inovação."
- [ ] Marketing: validar missão, visão e valores (os mesmos textos da home).

## Aplicações e referências
[aplicacoes-e-referencias.aspx](https://www.stemac.com.br/aplicacoes-e-referencias.aspx)

- Os PDFs dos segmentos estão desatualizados.
- [ ] Marketing: enviar os PDFs novos. Até lá, remover os links quebrados ou desatualizados.

## Contato
[contato.aspx](https://www.stemac.com.br/contato.aspx)

- Trocar os ícones dos canais de atendimento pelos do [Phosphor](https://phosphoricons.com), o padrão do refresh (SVG inline, peso regular). Sugestão: `handshake` (vendas), `package` (pedido), `wrench` (atendimento técnico), `gear` (peças com assessoria), `shopping-cart` (loja), `buildings` (administração), `headset` (SAC), `megaphone` (ouvidoria).
- Reduzir o formulário a nome, e-mail, telefone, cidade/UF, assunto e mensagem (endereço, complemento e CEP saem ou ficam opcionais).
- Trocar o modal sobre fraudes em boletos, que abre a cada visita, por um aviso fixo na página.
- [ ] Os "ícones aprovados" citados no levantamento são um conjunto próprio da marca? Se forem, eles substituem a sugestão acima.

## Governança corporativa e Responsabilidade socioambiental
[governanca-corporativa.aspx](https://www.stemac.com.br/governanca-corporativa.aspx) · [responsabilidade-socioambiental.aspx](https://www.stemac.com.br/responsabilidade-socioambiental.aspx)

- Responsabilidade socioambiental está parada no tempo: o último balanço social publicado é de 2016, e os selos citados são de 2011.
- Governança: a página atual descreve a STEMAC S/A Participações como a holding que reúne a STEMAC S/A Grupos Geradores e a STEMAC Energia S/A. **Essa marca não é mais usada** (decisão de 27/11/2026): sai o logo, sai o organograma e a página passa a falar só da STEMAC.
- [ ] O conteúdo atual das duas páginas continua válido? Há projetos, relatórios ou balanços novos para incluir?

## Todas as páginas internas

- Breadcrumb "NOVO SITE > HOME > EXPORTAÇÃO": está no HTML de 30 páginas internas (invisível no banner azul). Corrigir no template, com o caminho real de cada página.
- `<title>` único por página. Hoje 31 das 32 páginas internas usam "STEMAC GRUPOS GERADORES". Padrão: prefixo "STEMAC Sua solução em energia", hífen e o nome da página. A home usa só o prefixo.

  | Página | URL | `<title>` |
  |---|---|---|
  | Home | `/` | STEMAC Sua solução em energia |
  | Grupos geradores a diesel | `grupos-geradores-a-diesel.aspx` | STEMAC Sua solução em energia - Grupos geradores diesel |
  | Minigen PRO | `minigen-pro.aspx` | STEMAC Sua solução em energia - Minigen PRO |
  | Grupos geradores a gás | `grupos-geradores-a-gas.aspx` | STEMAC Sua solução em energia - Grupos geradores a gás |
  | Data centers | `geradores-data-centers.aspx` | STEMAC Sua solução em energia - Data centers |
  | BESS STEMAC | `bess-stemac.aspx` | STEMAC Sua solução em energia - BESS STEMAC |
  | Painéis e monitoramento | `paineis-e-monitoramento.aspx` | STEMAC Sua solução em energia - Painéis e monitoramento |
  | Serviços e peças | `servicos-e-pecas.aspx` | STEMAC Sua solução em energia - Serviços e peças |
  | Aplicações e referências | `aplicacoes-e-referencias.aspx` | STEMAC Sua solução em energia - Aplicações e referências |
  | Exportação | `exportacao.aspx` | STEMAC Sua solução em energia - Exportação |
  | Quem somos | `quem-somos.aspx` | STEMAC Sua solução em energia - Quem somos |
  | Governança e sustentabilidade | `governanca-e-sustentabilidade.aspx` | STEMAC Sua solução em energia - Governança e sustentabilidade |
  | Contato e unidades | `contato.aspx` | STEMAC Sua solução em energia - Contato e unidades |
  | Área do cliente | `area-do-cliente.aspx` | STEMAC Sua solução em energia - Área do cliente |
  | Política de privacidade | `politica-de-privacidade.aspx` | STEMAC Sua solução em energia - Política de privacidade |
- Atributos `title` trocados no menu de produtos (Minigen PRO, Powerbox, Data Centers).
