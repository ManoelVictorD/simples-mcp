"""Regressao 19/12/2026: alertas CodeQL 3 e 4 js/file-system-race.

O a11y-check conferia existsSync e statSync por caminho antes de ler, e
o adversarial-ia-check fazia statSync por caminho antes de readFileSync
por caminho. A leitura precisa ser pelo descritor aberto com
O_NOFOLLOW e conferido com fstatSync, sem checagem previa por caminho.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_regressao_race_sistema_arquivos_a11y_check():
    codigo = (ROOT / "scripts" / "a11y-check.mjs").read_text(encoding="utf-8")
    assert "constants.O_RDONLY | constants.O_NOFOLLOW" in codigo
    assert "fstatSync(fd).isFile()" in codigo
    assert "readFileSync(fd)" in codigo
    assert "statSync(arquivo)" not in codigo
    assert "existsSync(arquivo)" not in codigo
    assert "readFileSync(arquivo)" not in codigo


def test_regressao_race_sistema_arquivos_adversarial_ia():
    codigo = (ROOT / "scripts" / "adversarial-ia-check.mjs").read_text(encoding="utf-8")
    assert "withFileTypes:true" in codigo
    assert "constants.O_RDONLY|constants.O_NOFOLLOW" in codigo
    assert "fstatSync(fd).isFile()" in codigo
    assert "readFileSync(fd,'utf8')" in codigo
    assert "statSync(p)" not in codigo


def test_regressao_perf_budget_e_baseline_visual_ci():
    """CI 19/12/2026: perf 22706 > 20400 e diff visual 6,949% > 4,5%.

    A baseline anterior foi gerada fora do runner e a fonte do runner
    muda a largura do texto. A baseline nova e o artefato
    qa-visual-actual do proprio CI (run 50469639794), revisado
    visualmente, e os bytes da UI voltaram para dentro do teto sem
    subir o teto.
    """
    import json

    cfg = json.loads((ROOT / "scripts" / "perf-budget.json").read_text(encoding="utf-8"))
    assert cfg["maxBytes"] == 20400
    total = sum((ROOT / rel).stat().st_size for rel in cfg["paths"])
    assert total <= cfg["maxBytes"]
    baseline = ROOT / "tests" / "visual" / "baseline-1440.png"
    assert baseline.stat().st_size > 100_000
