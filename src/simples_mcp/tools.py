"""Implementações das tools MCP (lógica pura, sem acoplamento ao protocolo).

Validação (M1) chega pronta; aqui valem rate limit (M2), teto de resposta
(M3) e saída marcada como dado/sanitizada (M4). Conteúdo é dado, nunca
instrução. Nenhuma tool coleta dado de contribuinte.
"""

from __future__ import annotations

import json
from datetime import date

from .rate_limit import LIMITER, RateLimitError
from .sanitize import sanitize_obj, sanitize_text, wrap_dados
from .snapshot import SnapshotStore, acerto_caixa, cortar_resposta, das_mei, prazos, resumir_registro
from .validation import AcertoArgs, BuscaArgs, ChecklistArgs, DasMeiArgs, PrazosArgs

_STORE: SnapshotStore | None = None
AVISO = (
    "Orientação a partir das Resoluções CGSN 190/194/196 de 2026 e fontes datadas — "
    "não é consultoria tributária. Confira a fonte de cada item e o seu contador."
)


def get_store() -> SnapshotStore:
    global _STORE
    if _STORE is None:
        _STORE = SnapshotStore()
    return _STORE


def _erro(tool: str, mensagem: str) -> str:
    return wrap_dados(json.dumps({"tool": tool, "erro": sanitize_text(mensagem)}, ensure_ascii=False, indent=2))


def _ok(tool: str, payload: dict) -> str:
    texto = json.dumps(
        {"tool": tool, **sanitize_obj(payload)}, ensure_ascii=False, indent=2
    )
    return wrap_dados(cortar_resposta(texto))


def _gate(tool: str) -> str | None:
    try:
        LIMITER.check(tool)
    except RateLimitError as e:
        return _erro(tool, str(e))
    return None


def _fontes(store: SnapshotStore, ids: tuple[str, ...]) -> list[dict]:
    return [resumir_registro(store.por_id(i)) for i in ids if store.por_id(i)]


def simples_buscar_regra(args: BuscaArgs) -> str:
    if erro := _gate("simples_buscar_regra"):
        return erro
    store = get_store()
    achados = store.buscar(args.termo, categoria=args.categoria, limite=args.limite)
    return _ok(
        "simples_buscar_regra",
        {
            "termo": sanitize_text(args.termo),
            "categoria": args.categoria,
            "encontrados": len(achados),
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in achados],
        },
    )


def simples_das_mei(args: DasMeiArgs) -> str:
    if erro := _gate("simples_das_mei"):
        return erro
    store = get_store()
    return _ok(
        "simples_das_mei",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            **das_mei(args.atividade, args.ano, args.salario_minimo),
            "fontes": _fontes(
                store, ("das-mei-estrutura", "das-mei-2026-valores", "das-mei-2027-cbs-ibs", "inpc-novembro-2026")
            ),
        },
    )


def simples_prazos(args: PrazosArgs) -> str:
    if erro := _gate("simples_prazos"):
        return erro
    store = get_store()
    ref = args.data_referencia or date.today()
    return _ok(
        "simples_prazos",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            **prazos(ref),
            "fontes": [resumir_registro(r) for r in store.por_categoria("prazo")],
        },
    )


def simples_acerto_caixa(args: AcertoArgs) -> str:
    if erro := _gate("simples_acerto_caixa"):
        return erro
    store = get_store()
    return _ok(
        "simples_acerto_caixa",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            **acerto_caixa(args.recebido_dezembro, args.a_receber_31_12, args.aliquota_efetiva_pct),
            "fontes": _fontes(
                store,
                (
                    "acerto-144c-regra",
                    "acerto-sem-dupla-inclusao",
                    "acerto-devolucao-ajuste",
                    "prazo-das-dezembro-2027-01-20",
                ),
            ),
        },
    )


def simples_checklist(args: ChecklistArgs) -> str:
    if erro := _gate("simples_checklist"):
        return erro
    store = get_store()
    cl = store.checklist(args.perfil)
    if cl is None:
        return _erro("simples_checklist", "perfil desconhecido")
    return _ok("simples_checklist", {"versao_base": store.dados.get("versao"), "aviso": AVISO, **cl})


def simples_opcao_regime() -> str:
    if erro := _gate("simples_opcao_regime"):
        return erro
    store = get_store()
    return _ok(
        "simples_opcao_regime",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "resumo_decisao": (
                "Padrão: CBS e IBS dentro do DAS. Alternativa semestral: regime regular fora do DAS "
                "(débitos e créditos). Para o 1º semestre de 2027 a opção fechou em 30/10/2026 e o "
                "cancelamento vai até 20/12/2026; a próxima janela é março de 2027."
            ),
            "registros": [resumir_registro(r) for r in store.por_categoria("opcao_regime")],
        },
    )


def simples_nfse_mudancas() -> str:
    if erro := _gate("simples_nfse_mudancas"):
        return erro
    store = get_store()
    return _ok(
        "simples_nfse_mudancas",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in store.por_categoria("nfse")],
        },
    )


def simples_base_info() -> str:
    if erro := _gate("simples_base_info"):
        return erro
    return _ok("simples_base_info", get_store().info())
