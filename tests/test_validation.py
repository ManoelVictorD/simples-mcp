from __future__ import annotations

import pytest
from pydantic import ValidationError

from simples_mcp.validation import AcertoArgs, BuscaArgs, ChecklistArgs, DasMeiArgs, PrazosArgs


@pytest.mark.parametrize(
    "kwargs",
    [
        {"termo": ""},
        {"termo": "   "},
        {"termo": "x" * 201},
        {"termo": "a\x00b"},
        {"termo": "das", "categoria": "inexistente"},
        {"termo": "das", "limite": 0},
        {"termo": "das", "limite": 21},
        {"termo": "das", "limite": -1},
    ],
)
def test_busca_invalida(kwargs):
    with pytest.raises(ValidationError):
        BuscaArgs(**kwargs)


@pytest.mark.parametrize("perfil", ["", "cassino", "MEI", "me-epp", None, 42])
def test_checklist_invalido(perfil):
    with pytest.raises(ValidationError):
        ChecklistArgs(perfil=perfil)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"atividade": "industria_pesada"},
        {"ano": 2025},
        {"ano": 2034},
        {"ano": "dois mil e vinte e sete"},
        {"salario_minimo": 0},
        {"salario_minimo": -100},
    ],
)
def test_das_mei_invalido(kwargs):
    with pytest.raises(ValidationError):
        DasMeiArgs(**kwargs)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"recebido_dezembro": -1, "a_receber_31_12": 0, "aliquota_efetiva_pct": 10},
        {"recebido_dezembro": 0, "a_receber_31_12": -5, "aliquota_efetiva_pct": 10},
        {"recebido_dezembro": 0, "a_receber_31_12": 0, "aliquota_efetiva_pct": 0},
        {"recebido_dezembro": 0, "a_receber_31_12": 0, "aliquota_efetiva_pct": 41},
        {"recebido_dezembro": 10**12, "a_receber_31_12": 0, "aliquota_efetiva_pct": 10},
    ],
)
def test_acerto_invalido(kwargs):
    with pytest.raises(ValidationError):
        AcertoArgs(**kwargs)


@pytest.mark.parametrize("data", ["2024-12-31", "2036-01-01", "20/01/2027", "amanha"])
def test_prazos_data_invalida(data):
    with pytest.raises(ValidationError):
        PrazosArgs(data_referencia=data)


def test_sem_campo_para_dado_de_contribuinte():
    # Por desenho: nenhum modelo aceita CNPJ/CPF/nome/certificado.
    for modelo in (BuscaArgs, ChecklistArgs, DasMeiArgs, AcertoArgs, PrazosArgs):
        campos = set(modelo.model_fields)
        assert not campos & {"cnpj", "cpf", "nome", "empresa", "certificado", "senha", "documento"}
