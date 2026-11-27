# Arquitetura do site: de 25 para 15 páginas

Proposta para a Frente 2. Hoje o site tem 25 páginas no domínio (home + 24 internas); a proposta reduz para **15** (home + 14), sem perder conteúdo.

**Critérios**
- Unir páginas com o **mesmo público e a mesma intenção** (ex.: quem procura "estrutura" e "qualidade" quer avaliar se a STEMAC é confiável).
- Uma página só existe sozinha se tiver público próprio ou peso de busca próprio (ex.: Minigen PRO, para residências; Exportação, para o mercado externo).
- **URLs com boas práticas** (como no slide 14 do diagnóstico): minúsculas, hífen entre as palavras e um nome que diz o que é a página. A URL atual que já segue o padrão fica como está, para não perder posicionamento. A que não segue (maiúsculas, palavras juntas ou nome que não descreve a página) ganha uma URL nova, com redirecionamento 301 da antiga.
- As páginas que saem recebem 301 para a seção correspondente.
- A home fica na raiz do site (`/`). Os links internos apontam para `/`, não para `Default.aspx`, e `/Default.aspx` redireciona (301) para `/`.

---

## Páginas propostas

| # | Página | URL | O que reúne |
|---|---|---|---|
| 1 | Home | `/` (raiz) | Já prototipada (Frente 1) |
| 2 | Grupos geradores a diesel | `grupos-geradores-a-diesel.aspx` (nova) | Catálogo atual + seção Duogen (se continuar) |
| 3 | Minigen PRO | `minigen-pro.aspx` | Minigen PRO + Minigen PRO Garden (duas versões na mesma página) |
| 4 | Grupos geradores a gás | `grupos-geradores-a-gas.aspx` (nova) | Sem mudança de escopo |
| 5 | Data centers | `geradores-data-centers.aspx` | Linha DCP (+ UPS rotativa, se continuar) |
| 6 | BESS STEMAC | `bess-stemac.aspx` (nova) | Sem mudança de escopo |
| 7 | Painéis e monitoramento | `paineis-e-monitoramento.aspx` (nova) | Painéis de controle e força + Supervisão remota |
| 8 | Serviços e peças | `servicos-e-pecas.aspx` | Sem mudança de escopo |
| 9 | Aplicações e referências | `aplicacoes-e-referencias.aspx` | Setores + cases (fase 2) |
| 10 | Exportação | `exportacao.aspx` | Sem mudança de escopo |
| 11 | Quem somos | `quem-somos.aspx` (nova) | Institucional + Estrutura (fábrica) + Gestão de qualidade |
| 12 | Governança e sustentabilidade | `governanca-e-sustentabilidade.aspx` (nova) | Governança corporativa + Responsabilidade socioambiental |
| 13 | Contato e unidades | `contato.aspx` | Contato + Operações (lista de unidades) |
| 14 | Área do cliente | `area-do-cliente.aspx` (nova) | Sem mudança de escopo |
| 15 | Política de privacidade | `politica-de-privacidade.aspx` (nova) | Conteúdo hoje em `Termos-de-uso.aspx` |

## Redirecionamentos 301

**Páginas que ficam, com URL nova**

| URL atual | URL nova |
|---|---|
| `Default.aspx` | `/` |
| `solucoes-em-geradores.aspx` | `grupos-geradores-a-diesel.aspx` |
| `GruposGeradoresGas.aspx` | `grupos-geradores-a-gas.aspx` |
| `POWERBOX.aspx` | `bess-stemac.aspx` |
| `paineis-de-controle-e-forca.aspx` | `paineis-e-monitoramento.aspx` |
| `institucional.aspx` | `quem-somos.aspx` |
| `governanca-corporativa.aspx` | `governanca-e-sustentabilidade.aspx` |
| `financeiro.aspx` | `area-do-cliente.aspx` |

`minigen-pro.aspx`, `geradores-data-centers.aspx`, `servicos-e-pecas.aspx`, `aplicacoes-e-referencias.aspx`, `exportacao.aspx` e `contato.aspx` já seguem o padrão e ficam como estão.

**Páginas que saem**

| Página que sai | Vai para |
|---|---|
| `minigen.aspx` (Minigen 25/32, órfã) | `minigen-pro.aspx` |
| `minigen-pro-garden.aspx` | `minigen-pro.aspx#garden` |
| `duogen.aspx` | `grupos-geradores-a-diesel.aspx#duogen` |
| `GrupoGeradorDuoSoldaEnergia.aspx` (órfã) | `grupos-geradores-a-diesel.aspx` |
| `ups-rotativa.aspx` (órfã) | `geradores-data-centers.aspx#ups` |
| `supervisao-remota.aspx` | `paineis-e-monitoramento.aspx#monitoramento` |
| `estrutura.aspx` | `quem-somos.aspx#fabrica` |
| `gestao-de-qualidade.aspx` | `quem-somos.aspx#qualidade` |
| `responsabilidade-socioambiental.aspx` | `governanca-e-sustentabilidade.aspx#sustentabilidade` |
| `operacoes.aspx` | `contato.aspx#unidades` |
| `Termos-de-uso.aspx` | `politica-de-privacidade.aspx` |

Cada redirecionamento vai direto para o destino final, sem passar por outra URL antiga. O `sitemap.xml` passa a listar só as 15 URLs novas.

**Como implementar (IIS):** regras de redirecionamento permanente no `web.config` (módulo URL Rewrite) ou rotas do ASP.NET. Para manter as URLs novas sem renomear os arquivos `.aspx` de uma vez, dá para usar regras de *rewrite* (a URL nova serve o arquivo antigo) junto com o 301 da URL antiga para a nova.

## Navegação proposta

- **Menu principal:** Produtos (Geradores a diesel · Minigen PRO · Geradores a gás · Data centers · BESS STEMAC · Painéis e monitoramento) · Serviços e peças · Aplicações e referências · Exportação · A STEMAC (Quem somos · Fábrica e estrutura e Qualidade e certificações, que são seções de Quem somos · Governança e sustentabilidade · Trabalhe conosco, link externo) · Contato.
- **Barra superior:** Loja online · Área do cliente (já no protótipo).
- **Rodapé:** mesma lógica do menu. "Localize a unidade mais próxima" passa a apontar para `contato.aspx#unidades`.
- **Já aplicado no protótipo:** submenus Produtos e A STEMAC e rodapé com os links novos (`prototipo/_partes/`). Todos os links usam as URLs novas, e a home é `/`.

---

## A validar antes de construir

- [ ] **Duogen** continua no portfólio? Se sim, vira seção da página de diesel; se não, o 301 aponta para o topo da página.
- [ ] **Supervisão remota** continua? Se sim, vira seção de "Painéis e monitoramento"; se não, a página 7 volta a ser só "Painéis de controle e força".
- [ ] **UPS rotativa** continua? Se sim, vira seção de Data centers (com catálogo atualizado); se não, só o 301.
- [x] **Minigen PRO Garden:** é uma versão do Minigen PRO, como mostra a apresentação institucional (p. 18: aberta, carenada silenciada e Garden).
- [ ] Aprovar as fusões das páginas 11, 12 e 13.
