#!/usr/bin/env python3
"""APENAS PROTÓTIPO — aplica o header e o rodapé compartilhados em todas as páginas.

Uso (na pasta prototipo/):  python3 sincronizar.py

- _partes/header.html substitui o trecho entre "<!-- HEADER" e a linha do proto.js.
- _partes/rodape.html substitui o trecho entre "INÍCIO DO RODAPÉ" e "FIM DO RODAPÉ".
- Na home (index.html), a faixa de chamada do rodapé fica de fora.
Em produção nada disso é necessário: header e rodapé ficam na master page.
"""
import pathlib, re, sys

AQUI = pathlib.Path(__file__).resolve().parent
HEADER = (AQUI / "_partes" / "header.html").read_text(encoding="utf-8")
RODAPE = (AQUI / "_partes" / "rodape.html").read_text(encoding="utf-8")

RE_HEADER = re.compile(r"  <!-- HEADER.*?  <script src=\"proto\.js\"></script>\n", re.S)
RE_RODAPE = re.compile(r"  <!-- =+\n       INÍCIO DO RODAPÉ.*?<!-- =+ FIM DO RODAPÉ =+ -->", re.S)
RE_CTA = re.compile(r"    <!-- FAIXA-CTA:INÍCIO.*?<!-- FAIXA-CTA:FIM -->\n", re.S)

alteradas = []
for pagina in sorted(AQUI.glob("*.html")):
    texto = pagina.read_text(encoding="utf-8")
    if not RE_HEADER.search(texto) or not RE_RODAPE.search(texto):
        print(f"ignorada (sem marcadores): {pagina.name}")
        continue
    rodape = RODAPE
    if pagina.name == "index.html":
        rodape = RE_CTA.sub("    <!-- Faixa de chamada omitida na home: o formulário de contato fica logo acima. -->\n", rodape)
    novo = RE_HEADER.sub(lambda _: HEADER, texto, count=1)
    novo = RE_RODAPE.sub(lambda _: rodape, novo, count=1)
    if novo != texto:
        pagina.write_text(novo, encoding="utf-8")
        alteradas.append(pagina.name)

print("atualizadas:", ", ".join(alteradas) if alteradas else "nenhuma")
sys.exit(0)
