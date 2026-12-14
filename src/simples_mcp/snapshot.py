"""Store da base versionada das regras do Simples Nacional e do MEI.

Somente leitura. Regra de procedência: item `a_verificar` NUNCA entra em
resposta como fato — consultas de conteúdo filtram só `confirmada`; a lista
de a_verificar só aparece, rotulada, em `info()`. O mesmo vale para número
projetado (salário mínimo de 2027 sem decreto): ele sai rotulado como
projeção, nunca como valor oficial.
"""

from __future__ import annotations

import json
import re
import unicodedata
from datetime import date

# Falso positivo provado: requires-python >=3.12 (pyproject) e
# .python-version 3.12.16 — importlib.resources é stdlib desde o 3.7;
# o backport importlib_resources só serviria a Python <3.7, fora do
# suporte declarado, e seria dependência nova sem função.
# nosemgrep: python.lang.compatibility.python37.python37-compatibility-importlib2
from importlib import resources
from pathlib import Path

from .sanitize import sanitize_text

MAX_RESPONSE_BYTES = 1_000_000
CATEGORIAS_VALIDAS = {
    "contexto",
    "das_mei",
    "prazo",
    "regime_caixa",
    "opcao_regime",
    "nfse",
    "limite_mei",
    "tabelas",
}
STATUS_VALIDOS = {"confirmada", "a_verificar"}

# Parcelas fixas do DAS do MEI confirmadas nas fontes da base.
# 2026: ICMS R$ 1,00 / ISS R$ 5,00. 2027–2028: idem + CBS R$ 0,994 + IBS R$ 0,006.
# 2029–2033: valores ano a ano NÃO confirmados nas fontes lidas (a_verificar).
PARCELAS_FIXAS: dict[int, dict[str, float] | None] = {
    2026: {"icms": 1.00, "iss": 5.00, "cbs": 0.0, "ibs": 0.0},
    2027: {"icms": 1.00, "iss": 5.00, "cbs": 0.994, "ibs": 0.006},
    2028: {"icms": 1.00, "iss": 5.00, "cbs": 0.994, "ibs": 0.006},
    2029: None,
    2030: None,
    2031: None,
    2032: None,
    2033: None,
}
SALARIO_MINIMO_2026 = 1621.00
# Projeção pela fórmula legal (INPC nov/2026 4,89% + ganho real 2,5%):
# R$ 1.743 — SEM decreto presidencial na data da base. Nunca fato.
SALARIO_MINIMO_2027_PROJETADO = 1743.00
LIMITE_MEI = {2026: 81_000, 2027: 110_000, 2028: 140_000}

MARCOS: list[dict] = [
    {
        "data": "2026-10-15",
        "fato": "Fim da opção pelo Simples Nacional para 2027 (CGSN 194/2026).",
        "id": "opcao-simples-2027-encerrada",
    },
    {
        "data": "2026-10-30",
        "fato": "Fim da opção pelo regime regular de CBS/IBS para o 1º semestre de 2027.",
        "id": "opcao-regime-regular-semestre",
    },
    {
        "data": "2026-11-24",
        "fato": "Resolução CGSN 196/2026 publicada no DOU (acerto do regime de caixa, art. 144-C).",
        "id": "cgsn-196-publicacao",
    },
    {
        "data": "2026-12-07",
        "fato": "NFS-e NT 009 v1.02 em novas interfaces; sem IBS/CBS não rejeita em dezembro.",
        "id": "nfse-sem-ibs-cbs-dezembro",
    },
    {
        "data": "2026-12-20",
        "fato": "Último dia para cancelar a opção pelo regime regular de CBS/IBS de 2027.",
        "id": "prazo-cancelamento-opcao-2026-12-20",
    },
    {
        "data": "2026-12-31",
        "fato": "Foto do saldo a receber: tudo que não entrou até aqui entra na base de dezembro (regime de caixa).",
        "id": "prazo-fechamento-2026-12-31",
    },
    {
        "data": "2027-01-01",
        "fato": "Novas tabelas com CBS/IBS, fim do regime de caixa, teto do MEI de R$ 110 mil.",
        "id": "prazo-vigencia-2027-01-01",
    },
    {
        "data": "2027-01-20",
        "fato": "PGDAS-D e DAS de dezembro/2026 (com o acerto do art. 144-C).",
        "id": "prazo-das-dezembro-2027-01-20",
    },
    {
        "data": "2027-02-20",
        "fato": "Primeiro DAS do MEI com o valor de 2027 (competência janeiro).",
        "id": "prazo-das-mei-janeiro-2027-02-20",
    },
    {
        "data": "2027-03-31",
        "fato": "Defis de 2026; fecha a janela de opção pelo regime regular para o 2º semestre.",
        "id": "prazo-defis-2027-03-31",
    },
    {
        "data": "2027-05-31",
        "fato": "DASN-SIMEI de 2026; último dia para cancelar a opção de março.",
        "id": "prazo-dasn-simei-2027-05-31",
    },
    {"data": "2028-01-01", "fato": "Teto do MEI sobe para R$ 140 mil.", "id": "limite-mei-2027-2028"},
    {
        "data": "2033-01-01",
        "fato": "ICMS e ISS deixam de constar nas tabelas do Simples; a parcela passa ao IBS.",
        "id": "tabelas-anexos-partilha-anos",
    },
]

CHECKLISTS: dict[str, dict] = {
    "mei": {
        "rotulo": "MEI (Simei)",
        "itens": [
            "das-mei-2027-cbs-ibs",
            "das-mei-sem-destaque-nota",
            "limite-mei-2027-2028",
            "mei-dois-empregados",
            "prazo-das-mei-janeiro-2027-02-20",
            "prazo-dasn-simei-2027-05-31",
        ],
        "nota": "Guia fixa continua; muda a parcela CBS/IBS, o teto e o INSS pelo salário mínimo.",
    },
    "me_epp_regime_caixa": {
        "rotulo": "ME/EPP no regime de caixa em 2026",
        "itens": [
            "acerto-144c-regra",
            "acerto-sem-dupla-inclusao",
            "acerto-devolucao-ajuste",
            "prazo-fechamento-2026-12-31",
            "prazo-das-dezembro-2027-01-20",
            "regime-caixa-fim",
            "prazo-defis-2027-03-31",
        ],
        "nota": "Levantar o saldo a receber de 31/12/2026 e reservar o caixa do DAS de 20/01/2027 antes da virada.",
    },
    "me_epp_competencia": {
        "rotulo": "ME/EPP no regime de competência",
        "itens": [
            "prazo-vigencia-2027-01-01",
            "tabelas-anexos-partilha-anos",
            "opcao-regime-regular-semestre",
            "credito-compra-simples",
            "prazo-defis-2027-03-31",
        ],
        "nota": "Sem acerto de caixa; o foco é a nova partilha das tabelas e a decisão dentro/fora do DAS.",
    },
    "optante_regime_regular": {
        "rotulo": "Optante pelo regime regular de CBS/IBS (Simples híbrido)",
        "itens": [
            "opcao-regime-regular-semestre",
            "prazo-cancelamento-opcao-2026-12-20",
            "receita-bruta-exclusoes",
            "credito-compra-simples",
            "prazo-opcao-marco-2027",
        ],
        "nota": "A opção vale por semestre; dezembro é a última chance de cancelar a de 2027 antes dos efeitos.",
    },
    "emissor_nfse": {
        "rotulo": "Emissor de NFS-e nacional",
        "itens": ["nfse-nt009-leiaute-102", "nfse-sem-ibs-cbs-dezembro", "nfse-campos-simples", "nfse-adequacao-2027"],
        "nota": "Leiaute 1.02 nas novas interfaces; 1.01 segue na transição, sem data de desligamento confirmada.",
    },
}


def _data_dir() -> Path:
    """Pasta da base: primeiro a cópia dentro do pacote (wheel instalado),
    depois o layout do checkout (data/ na raiz) como fallback."""
    pacote = Path(__file__).resolve().parent / "data"
    if (pacote / "snapshot.json").is_file():
        return pacote
    return Path(__file__).resolve().parent.parent.parent / "data"


def _ler_json(nome: str, data_dir: Path | None) -> dict:
    if data_dir is not None:
        with open(data_dir / nome, encoding="utf-8") as f:
            return json.load(f)
    # importlib.resources: funciona em wheel/sdist instalado, fora do repo.
    try:
        texto = resources.files("simples_mcp").joinpath("data", nome).read_text(encoding="utf-8")
        return json.loads(texto)
    except (FileNotFoundError, ModuleNotFoundError, TypeError):
        with open(_data_dir() / nome, encoding="utf-8") as f:
            return json.load(f)


def _norm(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()


def validar_registro(registro: dict) -> list[str]:
    if not isinstance(registro, dict):
        return ["registro não é um objeto JSON"]
    rid = registro.get("id", "?")
    problemas: list[str] = []
    for campo in ("id", "categoria", "titulo", "resumo", "fonte_nome", "fonte_data", "status", "versao"):
        if not registro.get(campo) or not isinstance(registro.get(campo), str):
            problemas.append(f"registro {rid}: campo obrigatório ausente ou inválido: {campo}")
    if registro.get("categoria") not in CATEGORIAS_VALIDAS:
        problemas.append(f"registro {rid}: categoria inválida: {registro.get('categoria')}")
    if registro.get("status") not in STATUS_VALIDOS:
        problemas.append(f"registro {rid}: status inválido: {registro.get('status')}")
    url = str(registro.get("fonte_url", ""))
    if registro.get("status") == "confirmada" and not url.startswith("https://"):
        problemas.append(f"registro {rid}: confirmada exige fonte_url HTTPS")
    if url and not url.startswith("https://"):
        problemas.append(f"registro {rid}: fonte_url deve ser HTTPS")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(registro.get("fonte_data", ""))):
        problemas.append(f"registro {rid}: fonte_data fora do formato AAAA-MM-DD")
    return problemas


def validar_snapshot(dados: dict) -> list[str]:
    problemas: list[str] = []
    if dados.get("formato") != "simples-mcp-base/1":
        problemas.append(f"formato desconhecido: {dados.get('formato')}")
    if not dados.get("versao"):
        problemas.append("base sem versao")
    registros = dados.get("registros")
    if not isinstance(registros, list) or not registros:
        return problemas + ["base sem registros"]
    ids = [r.get("id") for r in registros if isinstance(r, dict)]
    if len(ids) != len(set(ids)):
        problemas.append("ids duplicados na base")
    for registro in registros:
        problemas.extend(validar_registro(registro))
    confirmados = {r["id"] for r in registros if isinstance(r, dict) and r.get("status") == "confirmada"}
    for perfil, cl in CHECKLISTS.items():
        for item in cl["itens"]:
            if item not in confirmados:
                problemas.append(f"checklist {perfil}: item não confirmado/inexistente: {item}")
    for marco in MARCOS:
        if marco["id"] not in confirmados:
            problemas.append(f"marco {marco['data']}: registro não confirmado/inexistente: {marco['id']}")
    return problemas


class SnapshotStore:
    def __init__(self, data_dir: Path | None = None) -> None:
        self.data_dir = data_dir or _data_dir()
        self.dados: dict = _ler_json("snapshot.json", data_dir)
        self.meta: dict = _ler_json("snapshot.meta.json", data_dir)
        problemas = validar_snapshot(self.dados)
        if problemas:
            raise ValueError("base inválida: " + "; ".join(problemas))
        self.registros: list[dict] = self.dados["registros"]
        self.confirmados = [r for r in self.registros if r["status"] == "confirmada"]
        self.a_verificar = [r for r in self.registros if r["status"] == "a_verificar"]
        self._por_id = {r["id"]: r for r in self.confirmados}

    def buscar(self, termo: str, categoria: str | None = None, limite: int = 10) -> list[dict]:
        termo_norm = _norm(termo.strip())
        achados = []
        for r in self.confirmados:
            if categoria and r["categoria"] != categoria:
                continue
            hay = _norm(" ".join([r["titulo"], r["resumo"], r["fonte_nome"], " ".join(r.get("temas", []))]))
            if termo_norm in hay:
                achados.append(r)
        return achados[:limite]

    def por_categoria(self, categoria: str) -> list[dict]:
        return [r for r in self.confirmados if r["categoria"] == categoria]

    def por_id(self, rid: str) -> dict | None:
        return self._por_id.get(rid)

    def checklist(self, perfil: str) -> dict | None:
        cl = CHECKLISTS.get(perfil)
        if cl is None:
            return None
        return {
            "perfil": perfil,
            "rotulo": cl["rotulo"],
            "nota": cl["nota"],
            "itens": [resumir_registro(self._por_id[i]) for i in cl["itens"]],
        }

    def info(self) -> dict:
        return {
            "versao": self.dados.get("versao"),
            "gerado_em": self.dados.get("gerado_em"),
            "formato": self.dados.get("formato"),
            "total_registros": len(self.registros),
            "confirmadas": len(self.confirmados),
            "por_categoria": self.meta.get("por_categoria", {}),
            "fontes": self.meta.get("fontes", []),
            "diff": self.meta.get("diff", {}),
            "a_verificar_nao_e_fato": [
                {"id": r["id"], "titulo": r["titulo"], "motivo": r["resumo"]} for r in self.a_verificar
            ],
            "aviso": self.dados.get("aviso"),
        }


def prazos(data_referencia: date) -> dict:
    marcos = []
    for m in MARCOS:
        d = date.fromisoformat(m["data"])
        marcos.append(
            {
                **m,
                "dias_a_partir_da_referencia": (d - data_referencia).days,
                "situacao": "vencido" if d < data_referencia else "hoje" if d == data_referencia else "futuro",
            }
        )
    proximos = [m for m in marcos if m["dias_a_partir_da_referencia"] >= 0]
    return {
        "data_referencia": data_referencia.isoformat(),
        "proximo_marco": proximos[0] if proximos else None,
        "marcos": marcos,
    }


def das_mei(atividade: str, ano: int, salario_minimo: float | None = None) -> dict:
    """Monta o DAS do MEI separando fato, projeção e a_verificar.

    Fato: estrutura (INSS 5%/12% do salário mínimo) e parcelas fixas
    confirmadas de 2026–2028. Projeção rotulada: total de 2027 com o
    salário mínimo projetado de R$ 1.743 (sem decreto na data da base),
    ou com o salário informado pelo chamador. 2029–2033: parcelas ano a
    ano a_verificar — nenhum total é afirmado.
    """
    aliquota_inss = 0.12 if atividade == "transportador_cargas" else 0.05
    parcelas = PARCELAS_FIXAS.get(ano)
    resultado: dict = {
        "atividade": atividade,
        "ano": ano,
        "estrutura": f"INSS de {aliquota_inss:.0%} do salário mínimo do ano + parcelas fixas por atividade",
        "vencimento": "dia 20 do mês seguinte à competência",
        "limite_anual_mei": LIMITE_MEI.get(ano) if ano <= 2028 else 140_000,
    }
    if parcelas is None:
        resultado["parcelas_fixas"] = None
        resultado["status_valores"] = "a_verificar"
        resultado["explicacao"] = (
            f"As parcelas fixas do MEI de {ano} não estão confirmadas nas fontes desta base "
            "(a partilha muda ano a ano até 2033). Nenhum total é afirmado para este ano; "
            "confirme a tabela oficial vigente antes de orientar o cliente."
        )
        return resultado
    fixas = {"cbs": parcelas["cbs"], "ibs": parcelas["ibs"]}
    if atividade in ("comercio_industria", "comercio_e_servicos", "transportador_cargas"):
        fixas["icms"] = parcelas["icms"]
    if atividade in ("servicos", "comercio_e_servicos"):
        fixas["iss"] = parcelas["iss"]
    if atividade == "transportador_cargas":
        fixas["iss"] = parcelas["iss"]
    resultado["parcelas_fixas_confirmadas"] = fixas
    soma_fixas = round(sum(fixas.values()), 3)
    resultado["soma_parcelas_fixas"] = soma_fixas
    if salario_minimo is not None:
        inss = round(salario_minimo * aliquota_inss, 2)
        resultado["calculo_com_salario_informado"] = {
            "salario_minimo_informado": salario_minimo,
            "inss": inss,
            "total": round(inss + soma_fixas, 2),
            "natureza": "cálculo sobre valor informado pelo chamador — confira se é o salário mínimo oficial do ano",
        }
    if ano == 2026:
        inss = round(SALARIO_MINIMO_2026 * aliquota_inss, 2)
        resultado["status_valores"] = "confirmado"
        resultado["salario_minimo"] = SALARIO_MINIMO_2026
        resultado["inss"] = inss
        resultado["total"] = round(inss + soma_fixas, 2)
    elif ano == 2027:
        inss_proj = round(SALARIO_MINIMO_2027_PROJETADO * aliquota_inss, 2)
        resultado["status_valores"] = "parcelas_confirmadas_total_projetado"
        resultado["projecao_nao_oficial"] = {
            "salario_minimo_projetado": SALARIO_MINIMO_2027_PROJETADO,
            "base_da_projecao": "INPC nov/2026 4,89% + ganho real 2,5%; decreto não publicado na data da base",
            "inss_projetado": inss_proj,
            "total_projetado": round(inss_proj + soma_fixas, 2),
            "aviso": "PROJEÇÃO — não apresente como valor oficial do DAS de 2027.",
        }
    else:  # 2028
        resultado["status_valores"] = "parcelas_confirmadas_inss_depende_do_salario_do_ano"
        resultado["explicacao"] = (
            "Parcelas fixas de 2028 confirmadas; o INSS depende do salário mínimo de 2028, ainda inexistente."
        )
    return resultado


def acerto_caixa(recebido_dezembro: float, a_receber_31_12: float, aliquota_efetiva_pct: float) -> dict:
    """Simula o acerto do art. 144-C com a alíquota efetiva informada.

    A alíquota efetiva real depende de RBT12, anexo e faixa — por isso ela
    é entrada da simulação, nunca inventada aqui.
    """
    aliq = aliquota_efetiva_pct / 100
    base_sem = round(recebido_dezembro, 2)
    base_com = round(recebido_dezembro + a_receber_31_12, 2)
    das_sem = round(base_sem * aliq, 2)
    das_com = round(base_com * aliq, 2)
    return {
        "regra": "art. 144-C da Resolução CGSN 140/2018 (incluído pela CGSN 196/2026)",
        "recebido_dezembro": base_sem,
        "a_receber_em_31_12_incluindo_nao_vencido": round(a_receber_31_12, 2),
        "aliquota_efetiva_pct_informada": aliquota_efetiva_pct,
        "base_dezembro_sem_acerto": base_sem,
        "base_dezembro_com_acerto": base_com,
        "das_dezembro_sem_acerto": das_sem,
        "das_dezembro_com_acerto": das_com,
        "diferenca_a_reservar": round(das_com - das_sem, 2),
        "vencimento_das": "2027-01-20",
        "observacoes": [
            "O recebimento posterior não gera nova inclusão na receita (§ 1º).",
            "Devolução/cancelamento a partir de 2027 ajusta o período original (§ 2º).",
            "Simulação com alíquota informada; apuração oficial no PGDAS-D (RBT12, anexo, faixa).",
            "Parcelamento do valor do acerto: a_verificar nesta base — não afirme que existe ou não existe.",
        ],
    }


def resumir_registro(registro: dict) -> dict:
    out = {}
    campos = (
        "id",
        "categoria",
        "titulo",
        "resumo",
        "temas",
        "fonte_nome",
        "fonte_url",
        "fonte_data",
        "status",
        "versao",
    )
    for campo in campos:
        if campo in registro and registro[campo] not in (None, "", [], {}):
            valor = registro[campo]
            out[campo] = sanitize_text(valor) if isinstance(valor, str) else valor
    return out


def cortar_resposta(texto: str) -> str:
    encoded = texto.encode("utf-8")
    if len(encoded) <= MAX_RESPONSE_BYTES:
        return texto
    return encoded[:MAX_RESPONSE_BYTES].decode("utf-8", errors="ignore") + "\n\n[resposta cortada no teto de 1 MB (M3)]"
