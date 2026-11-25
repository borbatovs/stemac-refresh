# Arquitetura do site: de 25 para 15 páginas

Proposta para a Frente 2. Hoje o site tem 25 páginas no domínio (home + 24 internas); a proposta reduz para **15** (home + 14), sem perder conteúdo.

**Critérios**
- Unir páginas com o **mesmo público e a mesma intenção** (ex.: quem procura "estrutura" e "qualidade" quer avaliar se a STEMAC é confiável).
- Uma página só existe sozinha se tiver público próprio ou peso de busca próprio (ex.: Minigen PRO, para residências; Exportação, para o mercado externo).
- **Manter as URLs atuais** das páginas que ficam, para não perder posicionamento. As que saem recebem redirecionamento 301 para a seção correspondente.

---

## Páginas propostas

| # | Página | URL | O que reúne |
|---|---|---|---|
| 1 | Home | `Default.aspx` | Já prototipada (Frente 1) |
| 2 | Grupos geradores a diesel | `solucoes-em-geradores.aspx` | Catálogo atual + seção Duogen (se continuar) |
| 3 | Minigen PRO | `minigen-pro.aspx` | Minigen PRO + Minigen PRO Garden (duas versões na mesma página) |
| 4 | Grupos geradores a gás | `GruposGeradoresGas.aspx` | Sem mudança de escopo |
| 5 | Data centers | `geradores-data-centers.aspx` | Linha DCP (+ UPS rotativa, se continuar) |
| 6 | BESS STEMAC | `POWERBOX.aspx` | Sem mudança de escopo |
| 7 | Painéis e monitoramento | `paineis-de-controle-e-forca.aspx` | Painéis de controle e força + Supervisão remota |
| 8 | Serviços e peças | `servicos-e-pecas.aspx` | Sem mudança de escopo |
| 9 | Aplicações e referências | `aplicacoes-e-referencias.aspx` | Setores + cases (fase 2) |
| 10 | Exportação | `exportacao.aspx` | Sem mudança de escopo |
| 11 | Quem somos | `institucional.aspx` | Institucional + Estrutura (fábrica) + Gestão de qualidade |
| 12 | Governança e sustentabilidade | `governanca-corporativa.aspx` | Governança corporativa + Responsabilidade socioambiental |
| 13 | Contato e unidades | `contato.aspx` | Contato + Operações (lista de unidades) |
| 14 | Área do cliente | `financeiro.aspx` | Sem mudança de escopo |
| 15 | Política de privacidade | `politica-de-privacidade.aspx` (nova) | Conteúdo hoje em `Termos-de-uso.aspx` |

## Redirecionamentos 301

| Página que sai | Vai para |
|---|---|
| `minigen.aspx` (Minigen 25/32, órfã) | `minigen-pro.aspx` |
| `minigen-pro-garden.aspx` | `minigen-pro.aspx#garden` |
| `duogen.aspx` | `solucoes-em-geradores.aspx#duogen` |
| `GrupoGeradorDuoSoldaEnergia.aspx` (órfã) | `solucoes-em-geradores.aspx` |
| `ups-rotativa.aspx` (órfã) | `geradores-data-centers.aspx` |
| `supervisao-remota.aspx` | `paineis-de-controle-e-forca.aspx#monitoramento` |
| `estrutura.aspx` | `institucional.aspx#fabrica` |
| `gestao-de-qualidade.aspx` | `institucional.aspx#qualidade` |
| `responsabilidade-socioambiental.aspx` | `governanca-corporativa.aspx#sustentabilidade` |
| `operacoes.aspx` | `contato.aspx#unidades` |
| `Termos-de-uso.aspx` | `politica-de-privacidade.aspx` |

Tirar as URLs antigas do `sitemap.xml` e incluir a nova página de privacidade.

## Navegação proposta

- **Menu principal:** Produtos (Geradores a diesel · Minigen PRO · Geradores a gás · Data centers · BESS STEMAC · Painéis e monitoramento) · Serviços e peças · Aplicações e referências · Exportação · A STEMAC (Quem somos · Fábrica e estrutura e Qualidade e certificações, que são seções de Quem somos · Governança e sustentabilidade · Trabalhe conosco, link externo) · Contato.
- **Barra superior:** Loja online · Área do cliente (já no protótipo).
- **Rodapé:** mesma lógica do menu. "Localize a unidade mais próxima" passa a apontar para `contato.aspx#unidades`.
- **Já aplicado no protótipo:** submenus Produtos e A STEMAC e rodapé com os links novos (`prototipo/_partes/`).

---

## A validar antes de construir

- [ ] **Duogen** continua no portfólio? Se sim, vira seção da página de diesel; se não, o 301 aponta para o topo da página.
- [ ] **Supervisão remota** continua? Se sim, vira seção de "Painéis e monitoramento"; se não, a página 7 volta a ser só "Painéis de controle e força".
- [ ] **UPS rotativa** continua? Se sim, vira seção de Data centers (com catálogo atualizado); se não, só o 301.
- [ ] **Minigen PRO Garden:** confirmar que é uma versão do Minigen PRO (e não um produto à parte).
- [ ] Aprovar as fusões das páginas 11, 12 e 13.
