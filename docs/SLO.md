# SLO e recuperação — simples-mcp — Regras do Simples Nacional e do MEI para agentes de IA

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Caixa-preta combinada à caixa-branca: 31/12/2026 (ESP-10)

Inventário na leitura do capítulo Monitoring Distributed Systems do
Google SRE Book. Sintoma de fora: ferramenta MCP sem responder,
resposta de erro ou regra velha entregue ao agente. Causa por
dentro: versão da base e estado do snapshot declarados pela
ferramenta de informação da base, limite de chamadas por
ferramenta e marca de item a verificar fora das respostas como
fato. Chamado imediato só para sintoma ativo: servidor fora do ar
para quem chama ou base vencida servindo como vigente. Detalhe
interno sem sintoma, como item novo aguardando confirmação, fica
registrado na base, sem chamado. Prova executável:
`tests/test_esp_2026_12_31.py` chama a ferramenta e confere o
estado declarado na resposta.

## Quando chamar uma pessoa (ESP-20, 2027-01-01)

Chamar alguem quando regra vencida estiver sendo servida como vigente ao agente ou a ferramenta parar de responder, com acao imediata disponivel (atualizar o snapshot, desligar a resposta velha ou reiniciar o servidor) e risco visivel de conselho fiscal errado. Item aguardando confirmacao na base e recusa isolada por limite ficam em registro e painel.
