#!/usr/bin/env python3
"""APENAS PROTÓTIPO — gera os metadados de SEO de todas as páginas.

Uso (na pasta prototipo/):  python3 seo.py

Para cada página, escreve no <head> o bloco entre "<!-- SEO:INÍCIO" e "<!-- SEO:FIM -->":
- descrição (meta description), endereço canônico e instrução para robôs;
- Open Graph e cartão do X/Twitter (compartilhamento em redes e aplicativos);
- dados estruturados (JSON-LD, schema.org): empresa, site, página, trilha de navegação
  e, conforme a página, produto, serviço ou perguntas frequentes.
Também gera robots.txt, sitemap.xml e llms.txt.

Rodar de novo sempre que mudar título, descrição, perguntas frequentes ou páginas.
Em produção, o mesmo bloco vai para o <head> de cada página (ver seo-e-llms.md).
"""
import html, json, pathlib, re

AQUI = pathlib.Path(__file__).resolve().parent
SITE = 'https://www.stemac.com.br'
DATA = '2026-11-30'          # data da última revisão do conteúdo (lastmod do sitemap)
IMAGEM_COMPARTILHAMENTO = SITE + '/images/og/stemac-compartilhamento.jpg'

ORG_ID, SITE_ID = SITE + '/#organizacao', SITE + '/#site'

ORGANIZACAO = {
    '@type': 'Organization',
    '@id': ORG_ID,
    'name': 'STEMAC',
    'legalName': 'STEMAC S/A Grupos Geradores',
    'alternateName': 'STEMAC Grupos Geradores',
    'slogan': 'Sua solução em energia',
    'url': SITE + '/',
    'logo': {'@type': 'ImageObject', 'url': SITE + '/images/home/logo-stemac-azul.svg'},
    'image': IMAGEM_COMPARTILHAMENTO,
    'description': ('Uma das maiores empresas de engenharia do segmento de energia no Brasil, fundada em 1951. '
                    'Projeta, fabrica, integra e mantém grupos geradores a diesel e a gás, soluções para data centers, '
                    'painéis de controle e força e o BESS STEMAC, com a maior fábrica de grupos geradores da América Latina, '
                    'em Itumbiara (GO).'),
    'foundingDate': '1951-12-28',
    'numberOfEmployees': {'@type': 'QuantitativeValue', 'minValue': 700},
    'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. Severo Dullius, 1395', 'addressLocality': 'Porto Alegre',
                'addressRegion': 'RS', 'postalCode': '90200-310', 'addressCountry': 'BR'},
    'location': [
        {'@type': 'Place', 'name': 'Sede administrativa', 'address': {'@type': 'PostalAddress', 'streetAddress': 'Av. Severo Dullius, 1395',
            'addressLocality': 'Porto Alegre', 'addressRegion': 'RS', 'addressCountry': 'BR'}},
        {'@type': 'Place', 'name': 'Unidade fabril', 'address': {'@type': 'PostalAddress', 'streetAddress': 'BR-153, km 692, 7015, Distrito Agroindustrial II',
            'addressLocality': 'Itumbiara', 'addressRegion': 'GO', 'addressCountry': 'BR'}},
    ],
    'areaServed': [{'@type': 'Country', 'name': 'Brasil'}, 'América Latina'],
    'contactPoint': [
        {'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+55-800-723-3800', 'areaServed': 'BR', 'availableLanguage': 'Portuguese'},
        {'@type': 'ContactPoint', 'contactType': 'technical support', 'telephone': '+55-800-789-3800', 'areaServed': 'BR', 'availableLanguage': 'Portuguese',
         'hoursAvailable': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
                            'opens': '00:00', 'closes': '23:59'}},
        {'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': '+55-800-702-3800', 'areaServed': 'BR', 'availableLanguage': 'Portuguese'},
        {'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+55-51-99290-9598', 'contactOption': 'WhatsApp', 'availableLanguage': 'Portuguese'},
    ],
    'sameAs': ['https://www.facebook.com/stemacgruposgeradores/', 'https://www.instagram.com/stemacoficial/',
               'https://www.linkedin.com/company/stemac/', 'https://www.youtube.com/user/STEMACGeradores'],
    'knowsAbout': ['Grupos geradores a diesel', 'Grupos geradores a gás', 'Cogeração', 'Energia para data centers',
                   'Armazenamento de energia em baterias (BESS)', 'Painéis de controle e força', 'Manutenção de grupos geradores'],
}
WEBSITE = {'@type': 'WebSite', '@id': SITE_ID, 'name': 'STEMAC', 'url': SITE + '/', 'inLanguage': 'pt-BR', 'publisher': {'@id': ORG_ID}}

# arquivo → (URL de produção, tipo da página, dados extras)
PAGINAS = {
    'index.html': ('/', 'WebPage', {}),
    'grupos-geradores-a-diesel.html': ('/grupos-geradores-a-diesel.aspx', 'WebPage', {'produto': 'Grupos geradores a diesel'}),
    'minigen-pro.html': ('/minigen-pro.aspx', 'WebPage', {'produto': 'Minigen PRO'}),
    'grupos-geradores-a-gas.html': ('/grupos-geradores-a-gas.aspx', 'WebPage', {'produto': 'Grupos geradores a gás'}),
    'geradores-data-centers.html': ('/geradores-data-centers.aspx', 'WebPage', {'produto': 'Grupos geradores para data centers (linha DCP)'}),
    'bess-stemac.html': ('/bess-stemac.aspx', 'WebPage', {'produto': 'BESS STEMAC'}),
    'paineis-e-monitoramento.html': ('/paineis-e-monitoramento.aspx', 'WebPage', {'produto': 'Painéis de controle e força'}),
    'servicos-e-pecas.html': ('/servicos-e-pecas.aspx', 'WebPage', {'servico': 'Manutenção de grupos geradores e venda de peças originais'}),
    'aplicacoes-e-referencias.html': ('/aplicacoes-e-referencias.aspx', 'CollectionPage', {}),
    'exportacao.html': ('/exportacao.aspx', 'WebPage', {}),
    'quem-somos.html': ('/quem-somos.aspx', 'AboutPage', {}),
    'governanca-e-sustentabilidade.html': ('/governanca-e-sustentabilidade.aspx', 'WebPage', {}),
    'contato.html': ('/contato.aspx', 'ContactPage', {}),
    'area-do-cliente.html': ('/area-do-cliente.aspx', 'WebPage', {}),
    'politica-de-privacidade.html': ('/politica-de-privacidade.aspx', 'WebPage', {}),
}

# Descrições com até 155 caracteres (o Google corta por volta de 160)
DESCRICOES = {
    'index.html': None,   # mantém a da home
    'grupos-geradores-a-diesel.html': 'Grupos geradores a diesel STEMAC de 25 a 6.250 kVA, com motores Baudouin, Volvo Penta, Perkins, Scania e FPT. Catálogo com fichas técnicas.',
    'minigen-pro.html': 'Minigen PRO: grupos geradores a diesel de 25, 32 e 42 kVA para residências e pequenos negócios, nas versões aberta, carenada e Garden.',
    'bess-stemac.html': 'BESS STEMAC: armazenamento de energia em baterias de 10 a 80 kWh, com inversor de 15 a 30 kW, para residências, clínicas e pequenos negócios.',
    'paineis-e-monitoramento.html': 'Painéis de controle e força STEMAC em baixa e média tensão, transferência em rampa, paralelismo com a rede e monitoramento remoto.',
    'servicos-e-pecas.html': 'Serviços e peças STEMAC: +52 pontos de atendimento, 213 parceiros, suporte técnico 24 horas, revisão programada e peças originais.',
    'aplicacoes-e-referencias.html': 'Aplicações dos grupos geradores STEMAC: emergência, horário de ponta, cogeração e operação contínua, por segmento, e projetos especiais.',
    'quem-somos.html': 'Fundada em 1951, a STEMAC é uma das maiores empresas de engenharia em energia, com a maior fábrica de grupos geradores da América Latina.',
    'politica-de-privacidade.html': 'Política de privacidade da STEMAC: como tratamos os dados pessoais, direitos do titular, cookies e contato do encarregado, conforme a LGPD.',
}

def texto(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def faq(corpo):
    perguntas = []
    for d in re.findall(r'<details name="hr-faq">(.*?)</details>', corpo, re.S):
        q = re.search(r'<summary>(.*?)</summary>', d, re.S); a = re.search(r'</summary>\s*(.*)', d, re.S)
        if q and a:
            perguntas.append({'@type': 'Question', 'name': texto(q.group(1)),
                              'acceptedAnswer': {'@type': 'Answer', 'text': texto(a.group(1))}})
    return perguntas

def montar(arquivo, s):
    caminho, tipo, extra = PAGINAS[arquivo]
    url = SITE + caminho
    titulo = texto(re.search(r'<title>(.*?)</title>', s, re.S).group(1))
    desc = DESCRICOES.get(arquivo) or texto(re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    assert len(desc) <= 160, (arquivo, len(desc))
    nome = re.search(r'<span aria-current="page">(.*?)</span>', s, re.S) or re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    nome = texto(nome.group(1)) if nome else titulo   # mesmo nome do breadcrumb visível

    grafo = [ORGANIZACAO, WEBSITE]
    pagina = {'@type': tipo, '@id': url + '#pagina', 'url': url, 'name': titulo, 'description': desc, 'inLanguage': 'pt-BR',
              'isPartOf': {'@id': SITE_ID}, 'about': {'@id': ORG_ID}, 'dateModified': DATA,
              'primaryImageOfPage': {'@type': 'ImageObject', 'url': IMAGEM_COMPARTILHAMENTO}}
    if caminho != '/':
        pagina['breadcrumb'] = {'@id': url + '#trilha'}
        grafo.append({'@type': 'BreadcrumbList', '@id': url + '#trilha', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Início', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': nome, 'item': url}]})
    grafo.append(pagina)

    if 'produto' in extra:
        img = re.search(r'class="hr-page-hero__media[^"]*">\s*<img src="([^"]+)"', s)
        prod = {'@type': 'Product', '@id': url + '#produto', 'name': extra['produto'], 'description': desc,
                'brand': {'@type': 'Brand', 'name': 'STEMAC'}, 'manufacturer': {'@id': ORG_ID}, 'category': 'Geração e armazenamento de energia',
                'url': url, 'mainEntityOfPage': {'@id': url + '#pagina'}}
        if img: prod['image'] = SITE + '/' + img.group(1)
        grafo.append(prod)
    if 'servico' in extra:
        grafo.append({'@type': 'Service', '@id': url + '#servico', 'name': extra['servico'], 'description': desc,
                      'provider': {'@id': ORG_ID}, 'areaServed': {'@type': 'Country', 'name': 'Brasil'},
                      'availableChannel': {'@type': 'ServiceChannel', 'servicePhone': {'@type': 'ContactPoint', 'telephone': '+55-800-789-3800'}}})
    perguntas = faq(s)
    if perguntas and arquivo != 'index.html':   # a home já traz o próprio FAQPage
        grafo.append({'@type': 'FAQPage', '@id': url + '#perguntas', 'mainEntity': perguntas})

    ld = json.dumps({'@context': 'https://schema.org', '@graph': grafo}, ensure_ascii=False, indent=2)
    a = html.escape
    bloco = f'''<!-- SEO:INÍCIO — gerado por seo.py (descrição, canônico, robôs, compartilhamento e dados estruturados) -->
  <meta name="description" content="{a(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="STEMAC">
  <meta property="og:title" content="{a(titulo)}">
  <meta property="og:description" content="{a(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{IMAGEM_COMPARTILHAMENTO}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Grupos geradores STEMAC e equipamentos do BESS STEMAC">
  <meta name="twitter:card" content="summary_large_image">
  <script type="application/ld+json">
{ld}
  </script>
  <!-- SEO:FIM -->'''
    return bloco, url, titulo, desc

def aplicar():
    urls = []
    for arquivo in PAGINAS:
        p = AQUI / arquivo
        s = p.read_text(encoding='utf-8')
        bloco, url, titulo, desc = montar(arquivo, s)
        if '<!-- SEO:INÍCIO' in s:
            s = re.sub(r'<!-- SEO:INÍCIO.*?<!-- SEO:FIM -->', lambda _: bloco, s, count=1, flags=re.S)
        else:
            s = re.sub(r'<meta name="description" content="[^"]*">', lambda _: bloco, s, count=1)
        p.write_text(s, encoding='utf-8')
        urls.append((url, titulo, desc, arquivo))
    return urls

def arquivos_raiz(urls):
    (AQUI / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join(f'  <url><loc>{u}</loc><lastmod>{DATA}</lastmod></url>\n' for u, *_ in urls) + '</urlset>\n', encoding='utf-8')

    (AQUI / 'robots.txt').write_text(f'''# robots.txt — STEMAC
# Conteúdo público liberado para buscadores e assistentes de IA (presença nas buscas e nas respostas das LLMs).
# O Portal de Documentos (/portal/) é área de clientes e fica fora da indexação.

User-agent: *
Allow: /
Disallow: /portal/

# Assistentes e buscadores de IA (liberados de forma explícita)
User-agent: GPTBot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: ClaudeBot
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: Bingbot
Allow: /
Disallow: /portal/

Sitemap: {SITE}/sitemap.xml
''', encoding='utf-8')

    paginas = {a: (u, t, d) for u, t, d, a in urls}
    def item(a):
        u, t, d = paginas[a]; nome = t.replace('STEMAC Sua solução em energia - ', '') if ' - ' in t else 'Home'
        return f'- [{nome}]({u}): {d}'
    grupos = [('Produtos', ['grupos-geradores-a-diesel.html', 'minigen-pro.html', 'grupos-geradores-a-gas.html', 'geradores-data-centers.html',
                            'bess-stemac.html', 'paineis-e-monitoramento.html']),
              ('Serviços e aplicações', ['servicos-e-pecas.html', 'aplicacoes-e-referencias.html', 'exportacao.html']),
              ('A empresa', ['quem-somos.html', 'governanca-e-sustentabilidade.html']),
              ('Atendimento', ['contato.html', 'area-do-cliente.html', 'politica-de-privacidade.html'])]
    corpo = '\n\n'.join(f'## {g}\n\n' + '\n'.join(item(a) for a in lista) for g, lista in grupos)
    (AQUI / 'llms.txt').write_text(f'''# STEMAC

> STEMAC S/A Grupos Geradores é uma das maiores empresas de engenharia do segmento de energia no Brasil. Fundada em 1951, projeta, fabrica, integra e mantém grupos geradores a diesel (25 a 6.250 kVA) e a gás (80 a 1.400 kVA), soluções para data centers (linha DCP, 2.250 a 6.250 kVA), painéis de controle e força e o BESS STEMAC, de armazenamento de energia em baterias. Tem a maior fábrica de grupos geradores da América Latina, em Itumbiara (GO), e sede em Porto Alegre (RS).

Dados principais:
- +150 mil grupos geradores comercializados.
- +52 pontos de atendimento e 213 parceiros credenciados em todo o Brasil; +150 técnicos próprios.
- Atendimento técnico 24 horas, 365 dias por ano: 0800 789 3800. Vendas: 0800 723 3800. WhatsApp: (51) 99290-9598.
- Fábrica com 65 mil m² construídos e capacidade para mais de mil grupos geradores por mês.
- Parceria estratégica com o Grupo Weichai (motores Baudouin).
- Certificação ISO 9001; primeira empresa brasileira do setor a obtê-la, em 1998.

Site oficial: {SITE}/

{corpo}
''', encoding='utf-8')

if __name__ == '__main__':
    urls = aplicar()
    arquivos_raiz(urls)
    print('páginas:', len(urls), '| arquivos: robots.txt, sitemap.xml, llms.txt')
