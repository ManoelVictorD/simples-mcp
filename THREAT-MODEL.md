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

## Cobertura por catálogo (A57–A64) — auditoria quíntupla 14/12/2026

Catálogo canônico de 40 ameaças (`catalogo-ameacas-prevencoes.md`): OWASP
Top10 2025/ASVS 5/API 2023/LLM 2026/Agentic 2026, MITRE ATT&CK/ATLAS, CWE
Top25, SSDF, SLSA, KEV. Cobertura declarada por catálogo e superfície,
nunca absoluta. ASVS por risco (A58); LLM/MCP onde houver IA (A59);
KEV∩inventário diário (A60 — 14/12/2026: KEV 2026.12.11 × alertas = 0);
SLSA sem release binária = N/A registrado (A61); humano com callback em
número conhecido e dupla aprovação, voz/vídeo não autenticam (A63);
resposta exercitada com tabletop registrado (A64, ver INCIDENT-RESPONSE).
Toda vulnerabilidade, ainda que improvável, entra na matriz ou é N/A por
superfície inexistente — probabilidade baixa nunca exclui ameaça.

| # | Ameaça (catálogo) | Aplicação | Prevenção/detecção/teste/evidência ou motivo do N/A |
|---|---|---|
| 1 | Broken Access Control/IDOR/BOLA | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 2 | Misconfiguration/headers/CSP | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 3 | Supply chain/pacote malicioso | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 4 | Injection | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 5 | XSS | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 6 | SSRF | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 7 | Auth quebrada/credential stuffing | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 8 | Phishing/deepfake IA (humano) | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 9 | Segredo vazado | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 10 | Crypto fraca/JWT | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 11 | Desserialização/upload/path traversal | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 12 | XXE/zip-slip | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 13 | Rate limit/custo/DoS | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 14 | Prompt injection | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 15 | Excessive agency/tool misuse MCP | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 16 | Tool poisoning/memória/RAG | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 17 | Vazamento prompt/PII em LLM | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 18 | Modelo ML malicioso/pickle | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 19 | CI/CD poisoning/PPE | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 20 | Conta bot/GitHub roubada | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 21 | KEV sem patch | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 22 | Container/K8s privilegiado | N/A | superfície inexistente neste repo (docker) — nunca por improbabilidade |
| 23 | Cloud IAM/rede exposta | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 24 | IoT credencial/OTA/debug | N/A | superfície inexistente neste repo (iot) — nunca por improbabilidade |
| 25 | Mobile storage/pinning | N/A | superfície inexistente neste repo (mobile) — nunca por improbabilidade |
| 26 | Desktop auto-update/segredo binário | N/A | superfície inexistente neste repo (desktop) — nunca por improbabilidade |
| 27 | Insider/offboarding | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 28 | Físico: tela/dispositivo | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 29 | Privacidade/LGPD/RIPD | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 30 | Webhook replay/pagamento | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 31 | Race/TOCTOU | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 32 | DNS/domain takeover/email spoof | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 33 | Localhost/dev server exposto | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 34 | Extensão editor/navegador | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 35 | Malware que chama LLM/agente atacante | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 36 | Data poisoning/backdoor | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 37 | Roubo de modelo/inferência | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 38 | Backup/ransomware/restore | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 39 | Log forjado/ausente | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |
| 40 | Licença/acessibilidade/performance | aplicável | controles da baseline A1–A69 + evidência em CI (ver acima) |


Canário de detecção (baseline A49): https://canarytokens.com/feedback/about/hu3hl6a924j32qz5exfmtyxue/index.html — URL única deste repositório; se acessada, dispara alerta ao mantenedor. Nunca acessar para testar.
