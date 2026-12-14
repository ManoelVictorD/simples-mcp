# THREAT-MODEL.md — simples-mcp

> Baseline `~/workspace/seguranca-baseline-projetos.md` (A1–A69 + controles
> MCP M1–M8). Categoria: **servidor MCP (Python, dado público) + demo
> estática no Pages**. Seção 1 integral + MCP + seção 3. Seção 2 (back-end
> com dados de usuário) **não se aplica**: sem conta, banco ou dado de
> usuário — e, por desenho, **sem nenhum dado de contribuinte**.

## 1. O que é (e o que não é)

| Aspecto | Estado |
|---|---|
| Servidor MCP (stdio + SSE + Streamable HTTP) | Sim — 8 tools, só leitura da base curada + simulações com valores agregados |
| Dado de usuário / de contribuinte | **Não há** — nenhuma tool tem campo para CNPJ, CPF, nome, certificado ou senha (testado no schema MCP) |
| Autenticação / OAuth | Não há — M7 N/A (só dado público; HTTP só em localhost) |
| Banco / upload / execução de código externo / rede de saída | Não há — base JSON versionada local; servidor nunca busca URL externa |

## 2. Atores e superfícies

| Ator | Superfície | Controle |
|---|---|---|
| Cliente MCP (agente) | Argumentos arbitrários nas 8 tools | M1 Pydantic (faixas fechadas de ano/valor/alíquota); M2 rate limit 120/min/tool; M3 teto 1 MB; fuzz de argumentos (Atheris + Hypothesis) |
| Conteúdo da base + termo de busca | Texto que chega ao modelo | **M4 prompt injection:** saída marcada como DADO, nunca instrução; linhas-instrução citadas/neutralizadas; termo ecoado sanitizado |
| Item sem confirmação / projeção | Virar "fato" na resposta (DAS oficial, parcela 2029–2033) | Status `a_verificar` filtrado de busca/checklist/marcos; projeção rotulada `projecao_nao_oficial`; ano sem parcela confirmada não afirma total (testado) |
| Simulação do acerto | Alíquota inventada virar apuração oficial | Alíquota é entrada obrigatória e rotulada; aviso de apuração oficial no PGDAS-D em toda resposta |
| Usuário da demo | Pages + explorador/calculadora | CSP via meta (sem `frame-ancestors` na meta), frame-buster, sem `innerHTML` com dado, console 0 (A39), sem analytics/cookie |
| Supply-chain / CI | Dependências e Actions | pip-audit + Trivy + Socket; Actions por SHA + `actions.lock` (transitivas); zizmor; sem `pull_request_target`; `persist-credentials: false`; permissões mínimas; timeout em todo job; TruffleHog `--results=verified,unknown` (regra 38) |

## 3. Decisões de desenho

1. **Sem autenticação (M7 N/A):** só dado público; HTTP/SSE só em localhost — expor exige proxy autenticado (README/`__main__.py` recusam host externo).
2. **Base curada versionada, não fetch em tempo real:** fonte+data+versão por item; atualização assistida e validada (`update_snapshot.py` + `check_data.py`). Buscar gov.br em runtime traria SSRF e dado sem versão.
3. **Procedência dura:** `confirmada` exige URL HTTPS + data; `a_verificar` e projeção nunca são fato. Resumos são paráfrases próprias — nada aqui é consultoria tributária.
4. **Sem dado de contribuinte por construção:** o schema das tools não tem onde colocar CNPJ/CPF; a demo não coleta nada e a calculadora roda no navegador.
5. **Checklists e marcos derivados e citados:** cada item aponta o registro-fonte confirmado (validado na carga); perfil fora da lista não é inventado (enum fechado).

## 4. Baseline — evidência

- **Canary token (A49):** tripwire de detecção ainda **não plantada**: 1 tentativa de criação em 14/12/2026 (POST canarytokens.org/generate) travou sem retornar token — nenhuma URL canary foi acessada e nenhuma URL falsa foi plantada. Plantar o token (tipo URL, alerta para o e-mail de monitoramento do mantenedor) na primeira resposta do serviço.

## 5. Riscos aceitos (gatilho de revisita)

| Risco | Por quê | Revisita |
|---|---|---|
| Base curada, não tempo real | Resoluções não têm API oficial de regras; versão+fonte é o desenho honesto | Nova resolução CGSN ou decreto do salário mínimo |
| Parcelas do MEI 2029–2033 `a_verificar` | Fontes lidas não trazem a tabela ano a ano; afirmar seria inventar | Publicação da tabela oficial ano a ano |
| A49 canary | tentativa em 14/12/2026 travou sem token | Plantar na primeira resposta do serviço |

## 6. Auditoria

- Pré-publicação (14/12/2026): testes locais + E2E MCP real, console 0, CI verde no HEAD verificado por API após o push.
