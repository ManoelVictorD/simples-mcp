"""E2E MCP real — handshake com cliente oficial do SDK, stdio + Streamable HTTP."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client

REPO = Path(__file__).resolve().parent.parent
ENV = {**os.environ, "PYTHONPATH": str(REPO / "src")}
FERRAMENTAS = {
    "simples_buscar_regra",
    "simples_das_mei",
    "simples_prazos",
    "simples_acerto_caixa",
    "simples_checklist",
    "simples_opcao_regime",
    "simples_nfse_mudancas",
    "simples_base_info",
}


def _texto(result) -> str:
    return "\n".join(b.text for b in result.content if b.type == "text")


def _json(result) -> dict:
    texto = _texto(result)
    assert texto.startswith("[DADOS DO SIMPLES NACIONAL/MEI")
    return json.loads(texto.split("\n", 1)[1])


@pytest.mark.asyncio
async def test_e2e_stdio():
    params = StdioServerParameters(command=sys.executable, args=["-m", "simples_mcp", "--transport", "stdio"], env=ENV)
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            lista = await sessao.list_tools()
            assert {t.name for t in lista.tools} == FERRAMENTAS
            # Nenhuma tool expõe campo para dado de contribuinte.
            for tool in lista.tools:
                props = set((tool.input_schema or {}).get("properties", {}))
                assert not props & {"cnpj", "cpf", "nome", "empresa", "certificado", "senha"}
            dados = _json(await sessao.call_tool("simples_base_info", {}))
            assert dados["versao"] == "2026.12.14" and dados["confirmadas"] == 30
            dados = _json(
                await sessao.call_tool(
                    "simples_acerto_caixa",
                    {"recebido_dezembro": 50000, "a_receber_31_12": 120000, "aliquota_efetiva_pct": 10.56},
                )
            )
            assert dados["diferenca_a_reservar"] == 12672
            dados = _json(await sessao.call_tool("simples_prazos", {"data_referencia": "2026-12-14"}))
            assert dados["proximo_marco"]["data"] == "2026-12-20"
            resultado = await sessao.call_tool("simples_checklist", {"perfil": "inexistente"})
            assert "Argumentos inválidos" in _texto(resultado)


@pytest.mark.asyncio
async def test_e2e_streamable_http():
    porta = 18767
    proc = subprocess.Popen(  # noqa: S603 — comando fixo, sem entrada externa
        [sys.executable, "-m", "simples_mcp", "--transport", "streamable-http", "--port", str(porta)],
        cwd=REPO,
        env=ENV,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", porta), timeout=1):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("servidor streamable-http não subiu")
        async with streamable_http_client(f"http://127.0.0.1:{porta}/mcp") as (leitura, escrita):
            async with ClientSession(leitura, escrita) as sessao:
                await sessao.initialize()
                assert {t.name for t in (await sessao.list_tools()).tools} == FERRAMENTAS
                dados = _json(await sessao.call_tool("simples_das_mei", {"atividade": "servicos", "ano": 2027}))
                assert dados["projecao_nao_oficial"]["total_projetado"] == 93.15
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
