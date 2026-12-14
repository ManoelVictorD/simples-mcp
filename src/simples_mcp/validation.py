"""Validação de entrada de cada tool (baseline M1).

Nenhum argumento chega à lógica sem Pydantic. Nenhuma tool aceita dado
fiscal pessoal (CNPJ, CPF, nome da empresa, certificado): as tools só
recebem termo de busca, categoria, perfil, atividade, ano, valores
agregados da simulação e data de referência — por desenho, não há campo
para identificar contribuinte.
"""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator

MAX_TEXTO = 200
MAX_LIMITE = 20
MAX_VALOR = 100_000_000.0

Categoria = Literal["contexto", "das_mei", "prazo", "regime_caixa", "opcao_regime", "nfse", "limite_mei", "tabelas"]
Atividade = Literal["comercio_industria", "servicos", "comercio_e_servicos", "transportador_cargas"]
Perfil = Literal["mei", "me_epp_regime_caixa", "me_epp_competencia", "optante_regime_regular", "emissor_nfse"]


def _sem_controle(v: str) -> str:
    v = v.strip()
    if not v:
        raise ValueError("não pode ser vazio")
    if any(ord(c) < 32 and c not in ("\t",) for c in v):
        raise ValueError("contém caracteres de controle")
    return v


class BuscaArgs(BaseModel):
    termo: str = Field(min_length=1, max_length=MAX_TEXTO)
    categoria: Categoria | None = None
    limite: int = Field(default=10, ge=1, le=MAX_LIMITE)

    @field_validator("termo")
    @classmethod
    def _termo(cls, v: str) -> str:
        return _sem_controle(v)


class DasMeiArgs(BaseModel):
    atividade: Atividade = "servicos"
    ano: int = Field(default=2027, ge=2026, le=2033)
    salario_minimo: float | None = Field(default=None, gt=0, le=100_000)


class PrazosArgs(BaseModel):
    data_referencia: date | None = None

    @field_validator("data_referencia")
    @classmethod
    def _data(cls, v: date | None) -> date | None:
        if v is not None and not (date(2025, 1, 1) <= v <= date(2035, 12, 31)):
            raise ValueError("data_referencia fora da faixa 2025–2035")
        return v


class AcertoArgs(BaseModel):
    recebido_dezembro: float = Field(ge=0, le=MAX_VALOR)
    a_receber_31_12: float = Field(ge=0, le=MAX_VALOR)
    aliquota_efetiva_pct: float = Field(gt=0, le=40)


class ChecklistArgs(BaseModel):
    perfil: Perfil
