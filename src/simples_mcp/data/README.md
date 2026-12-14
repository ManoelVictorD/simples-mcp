# Base de conhecimento — simples-mcp

`snapshot.json` é a base versionada das regras do Simples Nacional e do
MEI após as Resoluções CGSN 190, 194 e 196 de 2026.
`snapshot.meta.json` guarda versão, fontes e diff contra a versão anterior.

## Regras da base

- **Todo item tem fonte, data e versão.** Item `confirmada` exige
  `fonte_url` HTTPS e `fonte_data` — validado por `scripts/check_data.py`
  e na carga do servidor.
- **Sem confirmação, `a_verificar`.** Item `a_verificar` fica **fora**
  das respostas como fato: busca, checklists e marcos só usam itens
  confirmados. A lista de `a_verificar` só aparece, rotulada, em
  `simples_base_info`. O mesmo vale para número projetado: o total do
  DAS do MEI de 2027 sai rotulado como projeção enquanto não houver
  decreto do salário mínimo.
- **Resumo próprio, sem copiar a norma.** Os resumos são paráfrases
  curtas com citação da fonte — confira o original antes de decidir.
- **Nenhum dado de contribuinte** entra na base, nas tools ou na demo.

## Fontes desta versão (2026.12.14)

| Fonte | Data |
|---|---|
| Receita Federal (gov.br) — CGSN atualiza regras do Simples | 12/08/2026 |
| Simtax — Resolução CGSN 194/2026: novos prazos | 28/09/2026 |
| E-Auditoria — DAS MEI 2026 e LC 238/2026 | 15/11/2026 |
| Fairtax — Resolução CGSN 196/2026 e novas tabelas | 24/11/2026 |
| Brasiarte — reforma tributária no artesanato (conferido) | 25/11/2026 |
| Conta Comigo ES — MEI em 2027 | 30/11/2026 |
| Adec Contabilidade — fim do regime de caixa | 01/12/2026 |
| PBA Contabilidade — saldo a receber em 31/12/2026 | 02/12/2026 |
| Orion Contábil — CBS/IBS dentro ou fora do DAS | 03/12/2026 |
| TOTVS — NFS-e nacional NT 009 v1.02 | 03/12/2026 |
| NFE.io — NT-009 da NFS-e nacional | 05/12/2026 |
| Radar da Reforma Tributária — NT 009 em produção | 09/12/2026 |
| Allmaster — não recebidos no PGDAS-D de dezembro | 10/12/2026 |
| SB Advocacia — salário mínimo 2027 e INPC | 11/12/2026 |
| Empreenda MS — DAS do MEI 2027 projetado | 13/12/2026 |

## Atualizar

1. Edite `snapshot.json` (novo item com fonte+data, ou `a_verificar`).
2. `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`
3. `python scripts/check_data.py && python scripts/sync_demo_data.py && pytest -q`
