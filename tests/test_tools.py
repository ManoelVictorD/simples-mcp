from __future__ import annotations

import json
from datetime import date

import pytest

from simples_mcp import tools as t
from simples_mcp.rate_limit import LIMITER
from simples_mcp.snapshot import CHECKLISTS, SnapshotStore, acerto_caixa, das_mei, prazos, validar_snapshot
from simples_mcp.validation import AcertoArgs, BuscaArgs, ChecklistArgs, DasMeiArgs, PrazosArgs


@pytest.fixture(autouse=True)
def _reset():
    LIMITER.reset()
    yield
    LIMITER.reset()


def _dados(texto: str) -> dict:
    assert texto.startswith("[DADOS DO SIMPLES NACIONAL/MEI")
    return json.loads(texto.split("\n", 1)[1])


def test_base_carrega_e_valida():
    store = SnapshotStore()
    assert validar_snapshot(store.dados) == []
    assert len(store.confirmados) == 30
    assert len(store.a_verificar) == 4


def test_todo_confirmado_tem_fonte_e_data():
    for r in SnapshotStore().confirmados:
        assert r["fonte_url"].startswith("https://")
        assert r["versao"] == "2026.12.14"


def test_busca_regime_caixa():
    d = _dados(t.simples_buscar_regra(BuscaArgs(termo="regime de caixa")))
    assert d["encontrados"] >= 3
    assert all(r["status"] == "confirmada" for r in d["registros"])


def test_busca_sem_acento():
    d = _dados(t.simples_buscar_regra(BuscaArgs(termo="opcao")))
    assert d["encontrados"] >= 1


def test_busca_categoria():
    d = _dados(t.simples_buscar_regra(BuscaArgs(termo="prazo", categoria="prazo")))
    assert d["registros"] and all(r["categoria"] == "prazo" for r in d["registros"])


def test_busca_vazia_nao_quebra():
    d = _dados(t.simples_buscar_regra(BuscaArgs(termo="xyzzy-inexistente")))
    assert d["encontrados"] == 0


def test_a_verificar_fora_da_busca():
    for termo in ("parcelamento", "decreto"):
        d = _dados(t.simples_buscar_regra(BuscaArgs(termo=termo)))
        assert all(not r["id"].startswith("av-") for r in d["registros"])


@pytest.mark.parametrize(
    ("atividade", "total"),
    [
        ("comercio_industria", 82.05),
        ("servicos", 86.05),
        ("comercio_e_servicos", 87.05),
        ("transportador_cargas", 200.52),
    ],
)
def test_das_mei_2026_confirmado(atividade, total):
    d = das_mei(atividade, 2026)
    assert d["status_valores"] == "confirmado"
    assert d["total"] == total


def test_das_mei_2027_parcelas_e_projecao_rotulada():
    d = _dados(t.simples_das_mei(DasMeiArgs(atividade="servicos", ano=2027)))
    assert d["parcelas_fixas_confirmadas"] == {"cbs": 0.994, "ibs": 0.006, "iss": 5.0}
    assert d["status_valores"] == "parcelas_confirmadas_total_projetado"
    assert "total" not in d  # total oficial não é afirmado sem decreto
    proj = d["projecao_nao_oficial"]
    assert proj["salario_minimo_projetado"] == 1743.0
    assert proj["inss_projetado"] == 87.15
    assert proj["total_projetado"] == 93.15
    assert "PROJEÇÃO" in proj["aviso"]


def test_das_mei_2027_comercio_projecao():
    d = das_mei("comercio_industria", 2027)
    assert d["projecao_nao_oficial"]["total_projetado"] == 89.15


def test_das_mei_2028_sem_total():
    d = das_mei("servicos", 2028)
    assert d["parcelas_fixas_confirmadas"]["cbs"] == 0.994
    assert "total" not in d and "projecao_nao_oficial" not in d


@pytest.mark.parametrize("ano", [2029, 2030, 2031, 2032, 2033])
def test_das_mei_2029_2033_a_verificar(ano):
    d = das_mei("servicos", ano)
    assert d["status_valores"] == "a_verificar"
    assert d["parcelas_fixas"] is None
    assert "total" not in d


def test_das_mei_salario_informado():
    d = das_mei("servicos", 2027, salario_minimo=2000.0)
    calc = d["calculo_com_salario_informado"]
    assert calc["inss"] == 100.0
    assert calc["total"] == 106.0


def test_das_mei_limites():
    assert das_mei("servicos", 2026)["limite_anual_mei"] == 81_000
    assert das_mei("servicos", 2027)["limite_anual_mei"] == 110_000
    assert das_mei("servicos", 2030)["limite_anual_mei"] == 140_000


def test_acerto_exemplo_publicado():
    # Exemplo da análise: R$ 50 mil recebidos + R$ 120 mil a receber,
    # alíquota efetiva de 10,56% => DAS de R$ 5.280 sem acerto e
    # R$ 17.952 com o acerto.
    d = acerto_caixa(50_000, 120_000, 10.56)
    assert d["base_dezembro_com_acerto"] == 170_000
    assert d["das_dezembro_sem_acerto"] == 5_280
    assert d["das_dezembro_com_acerto"] == 17_952
    assert d["diferenca_a_reservar"] == 12_672
    assert d["vencimento_das"] == "2027-01-20"


def test_acerto_zero_a_receber():
    d = acerto_caixa(10_000, 0, 6.0)
    assert d["diferenca_a_reservar"] == 0


def test_acerto_tool_com_fontes():
    d = _dados(
        t.simples_acerto_caixa(AcertoArgs(recebido_dezembro=50000, a_receber_31_12=120000, aliquota_efetiva_pct=10.56))
    )
    assert d["diferenca_a_reservar"] == 12_672
    assert any(f["id"] == "acerto-144c-regra" for f in d["fontes"])


def test_prazos_marcos_e_proximo():
    p = prazos(date(2026, 12, 14))
    assert p["proximo_marco"]["data"] == "2026-12-20"
    assert p["proximo_marco"]["dias_a_partir_da_referencia"] == 6
    datas = {m["data"] for m in p["marcos"]}
    assert {"2026-12-31", "2027-01-20", "2027-02-20", "2027-03-31"} <= datas


def test_prazos_tool():
    d = _dados(t.simples_prazos(PrazosArgs(data_referencia=date(2027, 1, 20))))
    marco = next(m for m in d["marcos"] if m["data"] == "2027-01-20")
    assert marco["situacao"] == "hoje"
    assert d["fontes"]


@pytest.mark.parametrize("perfil", sorted(CHECKLISTS))
def test_checklist_todos_os_perfis(perfil):
    d = _dados(t.simples_checklist(ChecklistArgs(perfil=perfil)))
    assert d["itens"]
    assert all(i["status"] == "confirmada" and i["fonte_url"] for i in d["itens"])


def test_checklist_caixa_tem_144c():
    d = _dados(t.simples_checklist(ChecklistArgs(perfil="me_epp_regime_caixa")))
    assert "acerto-144c-regra" in {i["id"] for i in d["itens"]}


def test_opcao_regime():
    d = _dados(t.simples_opcao_regime())
    assert "20/12/2026" in d["resumo_decisao"]
    assert len(d["registros"]) == 4


def test_nfse_mudancas():
    d = _dados(t.simples_nfse_mudancas())
    assert len(d["registros"]) == 4
    assert all(r["categoria"] == "nfse" for r in d["registros"])


def test_base_info_rotula_a_verificar():
    d = _dados(t.simples_base_info())
    assert d["versao"] == "2026.12.14"
    assert len(d["a_verificar_nao_e_fato"]) == 4
    assert d["fontes"]


def test_rate_limit():
    for _ in range(120):
        t.simples_nfse_mudancas()
    assert "Limite" in t.simples_nfse_mudancas()
