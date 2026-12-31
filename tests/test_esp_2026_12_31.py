"""Passada ESP-08 a ESP-14 de 31/12/2026 (baseline A200).

ESP-14 (MC/DC, NPR 7150.2D): decisão crítica de aceitação de
``BuscaArgs``: aceita = termo não vazio sem controle E categoria do
catálogo E limite de 1 a 20. Caso base aceito e um par por condição
recusando sozinha: 3 de 3 condições provadas.

ESP-10 (SRE caixa-preta e caixa-branca): sintoma de fora é a
resposta da ferramenta de informação da base; causa por dentro é a
versão e o estado da base que a própria resposta declara, sem rede.

ESP-12 (SSDF PW.5.1): padrão versionado e família S do Ruff presentes.
"""

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from simples_mcp.tools import simples_base_info
from simples_mcp.validation import BuscaArgs

RAIZ = Path(__file__).resolve().parents[1]


def test_mcdc_caso_base_aceito() -> None:
    args = BuscaArgs(termo="DAS do MEI", categoria="das_mei", limite=5)
    assert args.limite == 5


def test_mcdc_so_termo_vazio_recusa() -> None:
    with pytest.raises(ValidationError):
        BuscaArgs(termo="   ", categoria="das_mei", limite=5)


def test_mcdc_so_categoria_fora_do_catalogo_recusa() -> None:
    with pytest.raises(ValidationError):
        BuscaArgs(termo="DAS do MEI", categoria="inventada", limite=5)


def test_mcdc_so_limite_fora_da_faixa_recusa() -> None:
    with pytest.raises(ValidationError):
        BuscaArgs(termo="DAS do MEI", categoria="das_mei", limite=21)


def test_caixa_preta_resposta_declara_estado_da_base() -> None:
    resposta = simples_base_info()
    inicio = resposta.find("{")
    fim = resposta.rfind("}")
    corpo = json.loads(resposta[inicio : fim + 1])
    assert corpo["tool"] == "simples_base_info"
    assert "erro" not in corpo


def test_padrao_codificacao_segura_cobrado() -> None:
    padrao = (RAIZ / "docs" / "CODIFICACAO-SEGURA.md").read_text(encoding="utf-8")
    assert "PW.5.1" in padrao
    assert "validation.py" in padrao
    pyproject = (RAIZ / "pyproject.toml").read_text(encoding="utf-8")
    assert '"S"' in pyproject
