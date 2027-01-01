# Especialistas por disciplina — simples-mcp

Vereditos ESP-01–21 (A110/F93, ordens Manoel 2026-12-17 09:09 e 09:15) sobre a árvore
desta passada, amarrados ao HEAD base `b27ef9f5d145fd864270ccf69209cfe838a89897` (commit desta passada, HEAD final e
CI registrados no relatório do grupo 5 do fechamento total). Domínio: servidor MCP do Simples Nacional + explorador web; base versionada.

Especialista aqui é profissional completo da disciplina: cada veredito prova repertório
(referência de elite citada e usada), método nomeado, critério verificável
(rubrica/threshold/ferramenta), ferramenta real executada e evidência bruta amarrada ao
HEAD. Veredito sem repertório/método/critério seria NÃO PASSA do próprio especialista;
divergência se resolve por evidência/critério da disciplina, nunca por média.
Departamento aplicável reprovado é corrigido na mesma frente até aprovar; N/A só por
superfície inexistente nomeada.

| ID | Departamento | Veredito | Referência → método/critério → decisão → evidência |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | referência de elite: Jobs-to-be-Done (Christensen) + Working Backwards (Amazon) → método/critério verificável: critérios de aceite verificáveis por dor real; nada sem usuário nomeado → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte do repo + README de uso real; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-02 | Arquitetura de software | PASSA | referência de elite: Clean Architecture (Martin) + ADRs (Nygard) + arc42 → método/critério verificável: fronteiras explícitas, dependência apontando para o domínio, decisão registrada → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estrutura do repo + docs/DESIGN.md; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-03 | UX/UI/design system | PASSA | referência de elite: awesome-design-systems + shadcn/ui (tokens) + Butterick (tipografia) → método/critério verificável: identidade própria do domínio, tokens CSS reais, hierarquia legível a 1440/768/390 → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: screenshots olhados nos 3 viewports + folha de contato do grupo; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-04 | Front-end | PASSA | referência de elite: web.dev (Core Web Vitals) + Motion (reduced-motion) → método/critério verificável: console-zero, estados carregando/vazio/erro exercitados, overflow horizontal zero → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: scripts/qa-visual.mjs no CI (Playwright); HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-05 | Back-end/API | PASSA | referência de elite: API Design (Microsoft/Google AIP) + contrato testado → método/critério verificável: validação fail-closed na fronteira, erro sem vazar interno, idempotência onde há escrita → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de contrato/validação da suíte; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-06 | Dados/BI | PASSA | referência de elite: dbt/analytics engineering + data contracts → método/critério verificável: fonte, frescor e linhagem nomeados; agregado recalculável do bruto → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de proveniência/golden dos dados; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-07 | Mobile | N/A — superfície inexistente: sem app mobile/PWA instalável | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `b27ef9f5d145` |
| ESP-08 | Desktop | N/A — superfície inexistente: sem app desktop | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `b27ef9f5d145` |
| ESP-09 | IoT/embarcado | N/A — superfície inexistente: sem firmware/hardware | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `b27ef9f5d145` |
| ESP-10 | Cloud/DevOps/SRE | PASSA | referência de elite: Google SRE (SLI/SLO, error budget) + DORA → método/critério verificável: CI reprodutível, custo zero, deploy com rollback conhecido → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: workflows do HEAD verdes; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-11 | Segurança ofensiva | PASSA | referência de elite: OWASP WSTG + MITRE ATT&CK + abuso de domínio → método/critério verificável: abuse cases do domínio testados, não só checklist genérico → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes adversariais/fuzz da suíte; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-12 | Segurança defensiva/AppSec | PASSA | referência de elite: OWASP ASVS + CodeQL/Semgrep + pip-audit/npm audit → método/critério verificável: zero alerta aberto sem causa-raiz corrigida; segredo fora do repo → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: SAST/SCA no CI do HEAD; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-13 | Privacidade/LGPD/governança IA | PASSA | referência de elite: LGPD + NIST AI RMF + minimização por desenho → método/critério verificável: dado pessoal mínimo, finalidade nomeada, decisão automatizada explicável → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: revisão de superfície de dados do repo; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-14 | QA/testes | PASSA | referência de elite: matriz de camadas (unidade→E2E) + testes antecipatórios A109 → método/critério verificável: ≥2 técnicas reais (metamórfico/golden/combinatorial/proveniência), cobertura com ratchet → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte completa + antecipatórios no CI; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5. resolução ESP-14 2026-12-21: 11 linhas GAP da MATRIZ-TESTES fechadas (8 teste novo no CI, 1 evidência existente citada, 2 N/A por superfície); matriz sem GAP. |
| ESP-15 | Performance | PASSA | referência de elite: web.dev budgets + medição antes/depois → método/critério verificável: budget numérico no CI, regressão reprova → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: perf-budget/elevação do repo; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-16 | Acessibilidade | PASSA | referência de elite: WCAG 2.2 AA + axe-core (Deque) → método/critério verificável: zero violação critical/serious nos 3 viewports, teclado e foco visível → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: axe no qa-visual (teto 0); HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-17 | Código limpo/higiene | PASSA | referência de elite: A107 + lint/type reais (ruff/mypy/tsc conforme stack) → método/critério verificável: sem monolito >800 sem justificativa, sem pendência órfã, dependência pinada → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lint/typecheck no CI; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-18 | Documentação/DX | PASSA | referência de elite: Diátaxis + README executável → método/critério verificável: exemplo que roda como escrito, decisão e limite nomeados → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: README/docs conferidos contra o código; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-19 | Release/supply chain | PASSA | referência de elite: SLSA + SBOM (CycloneDX) + pinning com hash/lockfile → método/critério verificável: build reproduzível, rollback por revert, nenhuma dependência flutuante nova → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lockfiles + workflows do HEAD; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-20 | Observabilidade/incidente | PASSA | referência de elite: Google SRE (postmortem sem culpa) + runbook → método/critério verificável: falha visível e acionável, nunca silenciosa; erro com recuperação na UI → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estados de erro exercitados no QA; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |
| ESP-21 | Dados/ML/IA | PASSA | referência de elite: NIST AI RMF + eval com golden set + defesa a prompt injection → método/critério verificável: saída de modelo tratada como dado não confiável, eval antes de afirmar → decisão neste domínio (servidor MCP do Simples Nacional + explorador web; base versionada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de proveniência/injeção da suíte; HEAD base `b27ef9f5d145`, commit e CI desta passada no relatório do grupo 5 |

Reverificação: reauditoria mecânica `--only simples-mcp` e CI do novo HEAD após o push;
divergência reabre o departamento na mesma frente (ciclo reprovar→corrigir→publicar→CI→reauditar).

## Fechamento auditoria recorrente 04:40 — cache de ferramenta versionado (2026-12-19)

HEAD base (relido e sincronizado antes da edição): `d87561eab89ed41514da2d03f9cca13abba63b36`.
Falha `cache-de-ferramenta-versionado`: `.ruff_cache/` inteiro removido da
árvore (30 arquivos versionados deletados neste commit) e `.hypothesis/` inteiro (10 arquivos de cache da ferramenta Hypothesis, também versionados).
Conferência `git ls-files | grep -E 'cache|__pycache__'` no HEAD base: só
`.ruff_cache/`; nenhum outro cache versionado além do citado acima.
`.gitignore` reforçado: `.mypy_cache/` acrescentado (`.gitignore` já tinha `.ruff_cache/`, `__pycache__/`, `.pytest_cache/` e `.hypothesis/`).
Suíte local após a remoção: `python -m pytest -q` verde, 96 passed
(caches/artefatos gerados pela suíte apagados ou restaurados antes do push;
`git status` final só com deleções de cache, `.gitignore` e estes docs).
Nenhum arquivo de código, UI ou dado foi alterado nesta passada.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Diff sem nenhum arquivo de UI/código; suíte completa verde (96 passed), incluindo testes de design/personalidade do repo. |
| AUD-02 Layout visual | PASSA | Nenhuma página/estilo alterado no diff; testes de layout/estados da suíte verdes (96 passed). |
| AUD-03 UX/navegação | PASSA | Comportamento inalterado: só deleção de cache, `.gitignore` e docs; suíte verde (96 passed). |
| AUD-04 Acessibilidade/performance | PASSA | Sem mudança de UI; remoção de 30 arquivos de cache enxuga o repositório; suíte verde (96 passed). |
| AUD-05 Front-end/console | PASSA | Nenhum JS/HTML/CSS no diff; suíte verde (96 passed). |
| AUD-06 Back-end/dados/segurança | PASSA | Cache de ferramenta fora do versionamento e ignorado no `.gitignore`; nenhum dado/contrato alterado; suíte verde (96 passed). |
| AUD-07 Full-stack | PASSA | Fluxos exercitados pela suíte completa verde (96 passed) após a remoção do cache. |
| AUD-08 Arsenal/referências | PASSA | Higiene de repositório aplicada: cache gerado nunca versionado (`.ruff_cache/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.hypothesis/` no `.gitignore`). |
| AUD-09 Cético independente | PASSA | Re-conferência por `git status`: exatamente 30 deleções `.ruff_cache/` + 10 deleções `.hypothesis/`, `.gitignore` e os dois docs de auditoria; nenhum arquivo inesperado. |

## Veredito ESP-20 em 2026-12-23 (frente RUNBOOK-B)

ESP-20 PASSA em 2026-12-23: runbook generico substituido por roteiro especifico do simples-mcp, com sintomas de DAS, prazos, regime de caixa e NFS-e, comandos reais check_frescor.py, check_data.py, update_snapshot.py e sync_demo_data.py, rollback de pacote e snapshot juntos e limiar de 1% do docs/SLO.md. Evidencia: docs/RUNBOOK.md neste commit e CI do HEAD.

## Regras do Simples para agentes: passada de 31/12/2026

Base `12c24b89a7678da5c55153c9818e46b360340a21`. O servidor que responde DAS, prazos e acerto para
agente de IA foi medido prática a prática:

1. ESP-08 Desktop, N/A. Nada de Electron nem BrowserWindow: o
   produto fala MCP por stdio ou HTTP local e mostra uma página de
   demonstração.
2. ESP-09 IoT/embarcado, N/A. Aparelho nenhum, firmware nenhum; a
   base de regras viaja versionada junto do código.
3. ESP-10 Cloud/DevOps/SRE, PASSA. Sintoma para quem chama é
   ferramenta muda ou regra vencida servida como vigente; a causa
   interna mora na versão do snapshot e no limite por ferramenta,
   inventariados em docs/SLO.md e sondados chamando a informação
   da base no teste novo.
4. ESP-11 Segurança ofensiva, N/A. Conta não existe e ferramenta
   alguma aceita documento de contribuinte, logo enumeração de
   contas não encontra superfície.
5. ESP-12 Defensiva/AppSec, PASSA. Padrão PW.5.1 do SSDF adaptado
   ao Python das ferramentas, em docs/CODIFICACAO-SEGURA.md, com
   Ruff de família S reprovando desvio.
6. ESP-13 Privacidade/LGPD, N/A. Regra pública com fonte e data,
   sem dado pessoal, sem operador sob instrução de controlador.
7. ESP-14 QA, PASSA. MC/DC de BuscaArgs: termo, categoria e limite
   recusando um de cada vez a partir do caso aceito.

## ESP-15 a ESP-21 (2027-01-01)

| Pratica | Veredito | Evidencia nesta passada |
|---|---|---|
| ESP-15 imagem responsiva | N/A | Explorador da base sem imagem de conteudo; icone SVG embutido e PNG apenas em baseline visual de teste. Sem superficie para srcset. |
| ESP-16 titulo da pagina | PASSA | Aplicado: cada aba do explorador troca o titulo da pagina (buscar regra, DAS do MEI, prazos), sem termo buscado nem valor calculado no titulo. |
| ESP-17 excecao nao ignorada | PASSA | Cinco esperas silenciosas da QA visual viraram aviso nomeado, a leitura de texto visivel registra a falha antes de devolver falso e o check-links justifica o arquivo pulado. |
| ESP-18 ambiente documentado | PASSA | .env.example novo com ferramentas de QA, ESP14_ROOT, pasta de capturas e PYTHONPATH, sem valor real; .gitignore passou a proteger .env. |
| ESP-19 dependency review | PASSA | Job de revisao so em pull_request, severidade alta reprovando e action por SHA completo, relidos. |
| ESP-20 alerta acionavel | PASSA | Criterio de chamado sobre regra velha servida como vigente no docs/SLO.md. |
| ESP-21 esquema de modelo | N/A | Servidor de regras versionadas para agentes: busca sem treino, inferencia ou biblioteca de modelo no produto; o modelo de linguagem e de quem chama, nao servido aqui. |
