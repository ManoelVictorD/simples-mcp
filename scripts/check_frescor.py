#!/usr/bin/env python3
"""check_frescor.py — elevação onda 2: base curada vence.
gerado_em de data/snapshot.json >90 dias falha: re-curadoria nas fontes
oficiais antes de responder como atual."""

import json
import sys
from datetime import date
from pathlib import Path

dados = json.loads(Path("data/snapshot.json").read_text(encoding="utf-8"))
idade = (date.today() - date.fromisoformat(dados["gerado_em"])).days
print(f"snapshot v{dados['versao']} gerado_em={dados['gerado_em']} idade={idade}d (limite 90d)")
if not 0 <= idade <= 90:
    print("FRESCOR VENCIDO: re-curar a base nas fontes oficiais.")
    sys.exit(1)
print("OK: base dentro da validade de revisão.")
