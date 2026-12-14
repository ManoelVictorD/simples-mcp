# Changelog — simples-mcp

## 1.0.0 — 2026-12-14

- Lançamento: servidor MCP (Python, stdio/SSE/Streamable HTTP) das regras
  do Simples Nacional e do MEI após as Resoluções CGSN 190, 194 e 196 de
  2026.
- Base versionada `2026.12.14`: 34 itens (30 confirmados com fonte+data,
  4 `a_verificar` fora das respostas como fato — decreto do salário
  mínimo de 2027, parcelas do MEI de 2029–2033, desligamento dos
  endpoints NFS-e 1.01 e parcelamento do acerto).
- 8 ferramentas: buscar regra, DAS do MEI por atividade e ano
  (2026–2033, fato/projeção/`a_verificar` separados), prazos e marcos,
  simulação do acerto do regime de caixa (art. 144-C), checklist por
  perfil, opção pelo regime regular de CBS/IBS, mudanças da NFS-e
  (NT 009) e info da base.
- Nenhuma tool aceita dado de contribuinte (por desenho, testado).
- Proteção contra prompt injection (M4): saída marcada como dado e
  linhas-instrução neutralizadas.
- Demo no GitHub Pages (verde-petróleo + âmbar + papel) com explorador
  da base, calculadora do DAS do MEI e calendário de marcos.
- CI completo da baseline: testes com E2E MCP real, Gitleaks (A51),
  TruffleHog, pip-audit, CodeQL, Semgrep, Trivy, dependency review, SBOM,
  Zizmor, actions.lock, fuzzing de argumentos, ZAP, uptime, console A39.
