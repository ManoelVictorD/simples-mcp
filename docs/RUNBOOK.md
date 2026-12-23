# Runbook de operacao: simples-mcp

O que se opera aqui: servidor MCP local em Python, iniciado por
python -m simples_mcp ou comando simples-mcp, ferramentas
simples_buscar_regra, simples_das_mei, simples_prazos,
simples_acerto_caixa, simples_checklist, simples_opcao_regime,
simples_nfse_mudancas e simples_base_info em src/simples_mcp/tools.py.
A base e o snapshot versionado em src/simples_mcp/data/snapshot.json
com metadados em snapshot.meta.json. Demonstracao no GitHub Pages.

## Sintomas

- DAS do MEI com valor ou vencimento divergente do calendario oficial.
- Prazo de dezembro faltando, ou acerto do regime de caixa explicado
  sem a regra do art. 144-C.
- Resposta sobre opcao pelo regime regular de CBS e IBS sem fonte,
  data e versao, ou mudanca da NFS-e NT 009 desatualizada.
- Ferramenta declarando base vencida, ou workflow de frescor falhando.
- Cliente MCP nao subindo o servidor apos atualizacao do pacote.

## Diagnostico com comandos do repo

```bash
python3 -m pip install -e ".[dev]"
python -c "import simples_mcp"
python scripts/check_frescor.py
python scripts/check_data.py
python -m pytest -q
curl -I https://manoelvictord.github.io/simples-mcp/
```

- Valor divergente: chame simples_base_info no cliente MCP e confira
  fonte, data e versao que o processo carregado usa. Processo antigo
  responde com snapshot antigo mesmo apos atualizar o pacote.
- Prazo faltando: confira simples_prazos e o snapshot antes de mexer
  em src/simples_mcp/tools.py. Regra nova entra como dado versionado
  com fonte, nunca como texto solto na ferramenta.
- Servidor nao sobe: o import acima separa erro de pacote de erro de
  cadastro no cliente MCP. Transporte e stdio local.

## Mitigacao

- Base vencida ou regra nova publicada: atualize com
  python scripts/update_snapshot.py, revise fonte, data e validade,
  rode python scripts/sync_demo_data.py e publique pacote e
  demonstracao juntos.
- Valor de DAS errado: corrija o dado no snapshot com a fonte oficial
  e teste cobrindo o mes afetado. Nunca ajuste o valor na resposta da
  ferramenta sem corrigir a base, porque checklist e prazos leem a
  mesma fonte.
- Usuario decidindo pagamento com base vencida: a ferramenta declara
  a validade em cada resposta. Se a declaracao sumiu, trate como
  defeito bloqueante e corrija antes de qualquer regra nova.
- Contador continua sendo a autoridade final: divergencia entre a
  ferramenta e o documento oficial se resolve a favor do oficial, com
  a base corrigida na mesma passada.

## Rollback

Retorne pacote e snapshot juntos a tag boa anterior, reinicie o
servidor no cliente MCP e confira simples_base_info e um DAS conhecido.
A demonstracao volta com o redeploy do commit anterior no Pages,
conforme docs/ROLLBACK.md. Rollback nao prorroga validade: base
vencida continua declarada vencida.

## Subida e verificacao de saude

Saude pede pytest verde, frescor e dados conferidos pelos scripts,
servidor subindo no cliente, simples_base_info vigente, simples_das_mei
retornando valor e vencimento conferidos e demonstracao em HTTP 200.
O workflow uptime.yml confere a demonstracao.

## Limiares do SLO

O docs/SLO.md reserva 1% de orcamento de erro mensal sobre as
verificacoes de uptime da demonstracao. Regra tributaria vencida nao espera o
orcamento: o frescor falha antes e a resposta carrega fonte, data e
versao para quem decide nao decidir no escuro.

## Escalacao e contato

Dono: ManoelVictorD. Regra faltando ou valor divergente entra por
issue com o template do repo (SUPPORT.md), citando a regra e a fonte
oficial, sem dado fiscal de empresa real. Falha de seguranca segue o
relato privado do SECURITY.md. Pos-incidente sem culpa: causa,
impacto, correcao e trava nova no CHANGELOG na mesma passada.
