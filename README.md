# simples-mcp — Regras do Simples Nacional e do MEI para agentes de IA

> **O problema:** as regras do Simples e do MEI mudaram em novembro e dezembro de 2026 — Resoluções CGSN 190, 194 e 196/2026, DAS do MEI com CBS/IBS a partir de 2027, fim do regime de caixa com acerto em dezembro, prazos de opção que saíram de janeiro para setembro e NFS-e em leiaute novo. O agente de IA que aconselha MEI, ME e EPP, porém, responde com a regra velha: DAS de 2026, "opção em janeiro", nenhum acerto — sem fonte nem data.
>
> **A solução:** um servidor MCP (Python) com as regras como **base de conhecimento versionada** — DAS do MEI 2027–2033, calendário de prazos, acerto do regime de caixa (art. 144-C), opção pelo regime regular de CBS/IBS e NFS-e NT 009 — **cada item com fonte, data e versão**. Item sem confirmação vai marcado `a_verificar` e **fora das respostas como fato**; número projetado sai rotulado como projeção, nunca como valor oficial.

[![CI](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/ci.yml)
[![Secret scan](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/secret-scan.yml)
[![ZAP DAST](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/zap.yml/badge.svg)](https://github.com/ManoelVictorD/simples-mcp/actions/workflows/zap.yml)
[![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-green.svg)](LICENSE)

Demo: **https://manoelvictord.github.io/simples-mcp/** — catálogo das ferramentas + explorador da base, calculadora do DAS do MEI e calendário de marcos.

## O que mudou (resumo)

- **Acerto de caixa (art. 144-C):** ME/EPP no regime de caixa soma à base de dezembro de 2026 tudo que vendeu/prestou e não recebeu até 31/12/2026, inclusive parcela não vencida. O DAS vence em **20/01/2027**; o recebimento posterior não entra de novo. Exemplo: R$ 50 mil recebidos + R$ 120 mil a receber, a 10,56% de alíquota efetiva, o DAS salta de R$ 5.280 para **R$ 17.952**.
- **DAS do MEI 2027:** a guia fixa ganha **CBS de R$ 0,994 + IBS de R$ 0,006** (cerca de R$ 1,00) em 2027–2028, além do INSS de 5% do salário mínimo do ano. Com o salário mínimo projetado de R$ 1.743 (INPC de novembro: 4,89%), o total projetado fica em R$ 89,15 (comércio), R$ 93,15 (serviços) e R$ 94,15 (ambos) — **projeção**, enquanto o decreto não sai.
- **Prazos que andaram:** opção pelo Simples para 2027 foi em setembro–outubro de 2026; cancelar a opção pelo regime regular de CBS/IBS vai até **20/12/2026**; a próxima janela é março de 2027. Defis de 2026 até 31/03/2027; DASN-SIMEI até 31/05/2027.
- **Teto do MEI:** R$ 81 mil em 2026 → **R$ 110 mil em 2027** → R$ 140 mil a partir de 2028 (LC 238/2026), com até dois empregados.
- **NFS-e NT 009:** leiaute 1.02 nas novas interfaces desde 07–08/12/2026, campos próprios do Simples; nota sem IBS/CBS não é rejeitada só por isso em dezembro.

## As 8 ferramentas

| Tool | O que faz |
|---|---|
| `simples_buscar_regra` | Busca na base (só itens confirmados), com filtro por categoria. |
| `simples_das_mei` | DAS do MEI por atividade e ano (2026–2033), separando fato, projeção rotulada e `a_verificar`. |
| `simples_prazos` | Calendário de marcos (dez/2026 a 2033) com contagem de dias e próximo marco. |
| `simples_acerto_caixa` | Simula o acerto do art. 144-C: base com/sem acerto, DAS e diferença a reservar para 20/01/2027. |
| `simples_checklist` | Checklist de virada de ano por perfil: MEI, ME/EPP regime de caixa, ME/EPP competência, optante do regime regular, emissor de NFS-e. |
| `simples_opcao_regime` | CBS/IBS dentro do DAS ou pelo regime regular: janelas, cancelamento, crédito. |
| `simples_nfse_mudancas` | O que muda na NFS-e nacional (NT 009 v1.02) para Simples e MEI. |
| `simples_base_info` | Versão, fontes, diff e itens `a_verificar` (rotulados — não são fato). Use antes de responder. |

**Nenhuma tool aceita dado de contribuinte** — não há campo para CNPJ, CPF, nome da empresa ou certificado, por desenho (testado).

## Instalação e conexão

```bash
pip install -e .          # a partir do código
python -m simples_mcp     # stdio (padrão)
python -m simples_mcp --transport sse --port 8000
python -m simples_mcp --transport streamable-http --port 8000
```

Cliente MCP (Claude Desktop, Cursor e compatíveis — stdio):

```json
{
  "mcpServers": {
    "simples-mcp": {
      "command": "python",
      "args": ["-m", "simples_mcp"],
      "cwd": "<caminho do repositório>"
    }
  }
}
```

Cliente MCP via HTTP (Streamable HTTP em localhost):

```json
{
  "mcpServers": {
    "simples-mcp": {
      "url": "http://127.0.0.1:8000/mcp"
    }
  }
}
```

### Exemplo

> "Sou prestadora no Simples, regime de caixa. Recebi R$ 50 mil em dezembro e tenho R$ 120 mil a receber. Quanto reservo?"

O agente chama `simples_acerto_caixa(recebido_dezembro=50000, a_receber_31_12=120000, aliquota_efetiva_pct=10.56)` e `simples_prazos` — e responde com fonte e data: base de dezembro de R$ 170 mil pelo art. 144-C, DAS de R$ 17.952 vencendo em 20/01/2027, diferença de R$ 12.672 a reservar.

## A base — versionada e com procedência

[`data/`](data/README.md): 34 itens na versão `2026.12.14` — **30 confirmados** (fonte + data em cada um) e **4 `a_verificar`** (decreto do salário mínimo de 2027, parcelas do MEI de 2029–2033, desligamento dos endpoints NFS-e 1.01 e parcelamento do acerto — sem confirmação nas fontes lidas, fora das respostas como fato).

Fontes principais (com data): Receita Federal (gov.br), 12/08/2026; Fairtax (CGSN 196), 24/11/2026; Brasiarte (conferido), 25/11/2026; Adec Contabilidade, 01/12/2026; PBA Contabilidade, 02/12/2026; NFE.io (NT 009), 05/12/2026; Allmaster, 10/12/2026; SB Advocacia (INPC/salário mínimo), 11/12/2026. Lista completa com URLs em [`data/README.md`](data/README.md) e em `simples_base_info`.

Os resumos são paráfrases próprias e curtas; o texto que vale é o das resoluções e das leis (LC 123/2006, LC 214/2025, LC 238/2026). Atualização: `python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."`, depois `check_data.py` + `sync_demo_data.py` + testes.

## Limites

- **Não é consultoria tributária** nem substitui o contador, a leitura das resoluções ou a apuração oficial no PGDAS-D/PGMEI.
- A base é **curada e versionada**, não tempo real: confira `simples_base_info` e a fonte de cada item antes de decidir.
- O total do DAS do MEI de 2027 é **projeção rotulada** até o decreto do salário mínimo; as parcelas de 2029–2033 são `a_verificar` — a tool não afirma total para esses anos.
- A simulação do acerto usa a **alíquota efetiva informada**; a real depende de RBT12, anexo e faixa.
- O transporte HTTP/SSE escuta **só em localhost**; expor na rede exige proxy com autenticação.

## Segurança

Só dado público curado — sem conta, sem dado de usuário, sem dado de contribuinte (ver [`THREAT-MODEL.md`](THREAT-MODEL.md)):

- **Canary token (A49):** tripwire de detecção ainda **não plantada**: 1 tentativa de criação em 14/12/2026 (POST canarytokens.org/generate) travou sem retornar token — nenhuma URL canary foi acessada e nenhuma URL falsa foi plantada. Plantar o token (tipo URL, alerta para o e-mail de monitoramento do mantenedor) na primeira resposta do serviço.

Ver [`SECURITY.md`](SECURITY.md) para reportar vulnerabilidades.

## Desenvolvimento

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt && pip install -e .
pytest -q                        # testes incl. E2E MCP real (stdio + Streamable HTTP)
ruff check src tests fuzz scripts && ruff format --check src tests fuzz scripts
python scripts/check_data.py && python scripts/sync_demo_data.py --check
python scripts/check_console.py  # console 0 mensagens (A39)
```

## Licença

MIT — ver [LICENSE](LICENSE).


Matriz de camadas de testes (baseline A65): [docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md).


Canário de detecção (baseline A49): https://canarytokens.com/feedback/about/hu3hl6a924j32qz5exfmtyxue/index.html — URL única deste repositório; se acessada, dispara alerta ao mantenedor. Nunca acessar para testar.

## Como usar

```bash
npm ci --ignore-scripts
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.
