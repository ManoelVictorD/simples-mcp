# Padrão de codificação segura: simples-mcp

Versão 1, 31/12/2026. Referência: NIST SP 800-218 (SSDF 1.1),
prática PW.5.1, padrão de codificação segura por linguagem.

## Python do servidor MCP (src/simples_mcp/, tests/)

1. Nenhum argumento chega à lógica sem Pydantic: `validation.py`
   confere termo, categoria, limite, ano e faixa de valor, e campo
   fora do esquema é recusado antes da ferramenta.
2. Nenhuma ferramenta aceita dado fiscal pessoal: não existe campo
   para CNPJ, CPF, nome de empresa ou certificado, por desenho.
3. Saída é dado marcado e sanitizado em `sanitize.py`, com teto de
   resposta; conteúdo da base nunca vira instrução para o agente.
4. Item sem confirmação sai marcado como a verificar e fora das
   respostas como fato; projeção sai rotulada como projeção.
5. Erro de ferramenta é texto curto e sanitizado, sem pilha, sem
   caminho e sem eco de entrada com caractere de controle.

## Ferramenta que cobra o padrão

Ruff com família S no `pyproject.toml`, `ruff check` e
`ruff format --check` no CI. O teste `tests/test_esp_2026_12_31.py`
confere a presença do padrão e da família S.
