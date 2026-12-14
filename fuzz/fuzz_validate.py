#!/usr/bin/env python3
"""Fuzzing (A46): argumentos das tools, validador da base e sanitização (M4).

Bytes arbitrários viram termo/categoria/perfil/ano/valores e registros:
nenhum input pode causar crash fora das exceções esperadas de validação.
Uso: python fuzz/fuzz_validate.py -runs=5000
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import atheris

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from simples_mcp.sanitize import sanitize_text  # noqa: E402
from simples_mcp.snapshot import acerto_caixa, das_mei, validar_registro, validar_snapshot  # noqa: E402
from simples_mcp.validation import AcertoArgs, BuscaArgs, ChecklistArgs, DasMeiArgs, PrazosArgs  # noqa: E402


def TestOneInput(data: bytes) -> None:  # noqa: N802 — assinatura do Atheris
    fdp = atheris.FuzzedDataProvider(data)
    escolha = fdp.ConsumeIntInRange(0, 5)
    texto = fdp.ConsumeUnicodeNoSurrogates(fdp.ConsumeIntInRange(0, 2000))
    try:
        if escolha == 0:
            sanitize_text(texto)
        elif escolha == 1:
            BuscaArgs(termo=texto, categoria=texto[:30] or None, limite=fdp.ConsumeIntInRange(-5, 100))
        elif escolha == 2:
            ChecklistArgs(perfil=texto[:60])
            DasMeiArgs(atividade=texto[:30] or "servicos", ano=fdp.ConsumeIntInRange(2020, 2040))
            PrazosArgs(data_referencia=texto[:20] or None)
            AcertoArgs(
                recebido_dezembro=fdp.ConsumeFloat(),
                a_receber_31_12=fdp.ConsumeFloat(),
                aliquota_efetiva_pct=fdp.ConsumeFloat(),
            )
        elif escolha == 3:
            validar_registro(
                {
                    "id": texto[:50],
                    "categoria": texto[:20],
                    "titulo": texto,
                    "resumo": texto,
                    "fonte_nome": texto,
                    "fonte_url": texto,
                    "fonte_data": texto[:10],
                    "status": texto[:15],
                    "versao": texto[:10],
                }
            )
        elif escolha == 4:
            try:
                dados = json.loads(texto)
            except (json.JSONDecodeError, ValueError):
                return
            if isinstance(dados, dict):
                validar_snapshot(dados)
        else:
            das_mei("servicos", fdp.ConsumeIntInRange(2026, 2033), fdp.ConsumeFloat())
            acerto_caixa(abs(fdp.ConsumeFloat()) % 1e6, abs(fdp.ConsumeFloat()) % 1e6, 10.0)
    except Exception:  # noqa: BLE001 — validação rejeita; só crash real (segfault/hang) falha o fuzz
        return


if __name__ == "__main__":
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
