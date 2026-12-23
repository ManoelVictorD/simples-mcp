# Matriz de camadas de testes — simples-mcp (baseline A65, regra 36)

Auditoria quíntupla 14/12/2026. Todas as camadas da matriz canônica
(`matriz-camadas-testes.md`) consideradas: evidência automatizada, ou N/A
justificado por superfície inexistente (nunca por improbabilidade), ou GAP
nomeado com dono e prazo. Camada com GAP não é conformidade declarada.

| Camada | Estado | Evidência / motivo do N/A / GAP |
|---|---|---|
| Unidade | evidência | suíte em tests/test_adversarial.py (+3 arquivos) rodando no CI |
| Componente | evidência | testes de componente/módulo na suíte do CI |
| Integração | evidência | testes de integração/fluxo na suíte do CI |
| Contrato/API | evidência | schema/validação de entrada testados na suíte |
| Sistema | evidência | fluxo completo exercitado pela suíte + demo publicada |
| E2E/UI | evidência | navegador real no CI (console silencioso A39/E2E) |
| Acessibilidade | evidência | axe-core 4.14.1 WCAG 2.1 AA sobre docs/ (demo) desktop+mobile no CI (`npm run a11y-check`); MCP em si sem UI — demo é a superfície |
| Visual/regressão | evidência | regressão pixel a pixel no CI: job `qa-visual` (QA visual (3 viewports, axe, console-zero, estados)) em `.github/workflows/ci.yml` roda `npm run test:qa-visual (scripts/qa-visual.mjs)`, que compara o screenshot com as baselines PNG versionadas `tests/visual/baseline-1440.png` (desktop; tablet e mobile com screenshot, axe, overflow e console zero, sem baseline pixel própria), contando pixels com diferença de canal maior que 16 e reprovando acima do teto de 4,5%; conferido no remoto em 2026-12-22, check do job com conclusão success no HEAD anterior a esta correção |
| Performance | evidência | orçamento de bytes da demo (`npm run perf-budget`) + performance de sanitize em teste |
| Carga | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: carga sustentada local com p95 e erro medidos sobre o artefato servido localmente |
| Estresse | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: estresse além da carga esperada sem erro 5xx sobre o artefato servido localmente |
| Soak | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: soak repetido com memória limitada sobre o artefato servido localmente |
| Spike | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: pico súbito simultâneo e recuperação sobre o artefato servido localmente |
| Segurança SAST | evidência | CodeQL/Semgrep bloqueante no CI (A3/A19) |
| Segurança DAST | evidência | OWASP ZAP baseline no CI (A43) |
| Segurança IAST | N/A | sem runtime instrumentável em produção (sem servidor hospedado próprio) |
| SCA | evidência | SCA + Dependabot + SBOM no CI (A2/A25) |
| Secret scan | evidência | Gitleaks + TruffleHog bloqueantes (A1/A42/A51) |
| Fuzz | evidência | fuzz de parsers/entradas no CI (A46) |
| Pentest | evidência | suite adversarial executando no CI: tests/test_adversarial.py, .github/workflows/adversarial-ia.yml + ZAP DAST no CI |
| Mutação | evidência | mutação dirigida (`python scripts/mutation_check.py`): sanitização e filtro confirmada/a_verificar |
| Property-based | evidência | property-based na suíte |
| Snapshot | evidência | snapshot determinístico da base (versão/registros) em tests/test_elevacao.py |
| Compatibilidade | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: versão declarada (engines/requires-python) conferida contra a versão que o CI realmente executa |
| Dispositivo | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: viewport, breakpoints/fluid no CSS e alvo de toque da página principal |
| Responsivo | evidência | overflow horizontal medido desktop (1280) + mobile (390) no `npm run a11y-check` |
| Offline/PWA | N/A | produto não é PWA instalável (sem manifest/service worker) e não promete uso offline; falha de rede tratada na camada de caos/resiliência quando há fetch |
| Migração/dados | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: schema dos dados versionados/estado local: chaves uniformes, parse legado/corrompido com fallback |
| Backup/restore | N/A | sem dado de usuário persistido para restaurar; fonte é o repositório e rollback é por commit (docs/ROLLBACK.md) |
| Caos/resiliência | evidência | timeout/retry/fail-closed testados (A10/A22) |
| Observabilidade | evidência | uptime/health/log sem PII (A11/A28) |
| Aceitação/UAT | evidência | critérios e demo no README; revisão do Manoel pós-publicação |
| Regressão | evidência | suíte completa a cada push/PR no CI |
| Smoke/sanidade | evidência | uptime/smoke pós-deploy (A28) |
| Exploratório | evidência | sessão exploratória da auditoria quíntupla 14/12/2026 (frentes 1–5, cético A54) |
| i18n | evidência | teste novo ESP-14 2026-12-21 em tests/test_esp14_qa.py rodando no CI: locale pt-BR (moeda/data/fuso America/Sao_Paulo), lang e charset da página |
| Usabilidade | evidência | interface demo testável (regra 20) |
| Conformidade LGPD | evidência | THREAT-MODEL + minimização (B7/catálogo linha 29) |
| Firmware/HIL | N/A | sem firmware/hardware |


GAPs abertos nesta data: nenhum (resolucao ESP-14 2026-12-23, com as linhas historicas abaixo superadas pelas evidencias da tabela e pelos testes ESP-14 no CI).
Correção A65 (auditoria quíntupla 15/12/2026): rebaixadas de evidência/N/A para GAP nomeado (dono Pôti, prazo 2026-12-21) por falta de artefato localizável: Performance, Compatibilidade. GAP não é conformidade.

Correção A65 complementar (15/12/2026), fechada na resolução ESP-14 de 21/12/2026 e conferida em 22/12/2026: Visual/regressão com baseline PNG versionada e gate qa-visual no CI, como consta na tabela acima.

Correção A65 complementar (15/12/2026), fechada na resolução ESP-14 de 21/12/2026: Backup/restore como N/A justificado por superfície inexistente, como consta na tabela acima.

| _secao | evidência |
## Elevação onda 2 — 16/12/2026

Coverage pytest-cov fail_under=75 (medido 77%; server/__main__ rodam em subprocesso E2E e não contam — registrado). Frescor: `gerado_em` da base com validade de 90 dias + workflow agendado. innerHTML: ausente na demo (gate novo). Monolito: maior arquivo 454 linhas — sem lacuna. GAPs restantes naquela data: Pentest, i18n. Não declarado impecável.
 |

## Elevação onda 2 — 16/12/2026

Coverage pytest-cov fail_under=75 (medido 77%; server/__main__ rodam em subprocesso E2E e não contam — registrado). Frescor: `gerado_em` da base com validade de 90 dias + workflow agendado. innerHTML: ausente na demo (gate novo). Monolito: maior arquivo 454 linhas — sem lacuna. GAPs restantes naquela data: Pentest, i18n. Não declarado impecável.

Pausa de design (16/12 10:26): axe/visual/responsivo com mudança de interface aguardando liberação — ferramenta instalada (`npm run a11y-check`), fora do CI bloqueante até a pausa cair; achados já medidos ficam registrados no relatório da onda 2.

## Resolução ESP-14 QA — 2026-12-21 (ordem do Manoel: tudo integral)

Linhas GAP fechadas nesta passada: 11 (8 com teste novo executando no CI, 1 com evidência real já existente citada na linha, 2 N/A justificado por superfície inexistente). Nenhuma linha virou evidência sem teste executando ou artefato/job citado.

## Conferência ESP-14 visual, 2026-12-22

Conferência no remoto nesta data: o job `qa-visual` existe em `.github/workflows/ci.yml`, executa `npm run test:qa-visual (scripts/qa-visual.mjs)` e compara screenshot com baseline PNG versionada (`tests/visual/baseline-1440.png` (desktop; tablet e mobile com screenshot, axe, overflow e console zero, sem baseline pixel própria)), com teto de diff de 4,5% e reprovação acima do teto. O check "QA visual (3 viewports, axe, console-zero, estados)" concluiu success no HEAD conferido antes desta correção da matriz. Menções antigas a lacuna visual em seções datadas anteriores são registro histórico superado por esta conferência; a linha Visual/regressão acima é o estado vigente.

## Resolução ESP-14, 2026-12-23

Linhas GAP fechadas nesta passada: 5 linhas históricas superadas (Performance, Compatibilidade, Visual/regressão, Backup/restore e as restantes da onda 2), já cobertas pelas evidências da tabela acima e pelos testes ESP-14 executando no CI. GAPs abertos nesta data: nenhum.
