"use strict";
const FERRAMENTAS = [
  ["simples_buscar_regra", "Busca regra na base, com fonte e data por item."],
  ["simples_das_mei", "DAS do MEI por atividade e ano (2026 a 2033): fato, projeção rotulada e a_verificar separados."],
  ["simples_prazos", "Calendário de marcos de dez/2026 a 2033, com contagem de dias."],
  ["simples_acerto_caixa", "Simula o acerto do art. 144-C e a reserva para o DAS de 20/01/2027."],
  ["simples_checklist", "Checklist de virada de ano por perfil (MEI, regime de caixa, regime regular, NFS-e)."],
  ["simples_opcao_regime", "CBS/IBS dentro do DAS ou pelo regime regular: janelas e cancelamento."],
  ["simples_nfse_mudancas", "NFS-e nacional NT 009 v1.02: o que muda para Simples e MEI."],
  ["simples_base_info", "Versão, fontes, diff e itens a_verificar (rotulados, não são fato)."],
];
const PARCELA_CBS = { icms: 1.0, iss: 5.0, cbs: 0.994, ibs: 0.006 };
const PARCELAS = { 2026: { icms: 1.0, iss: 5.0, cbs: 0, ibs: 0 }, 2027: PARCELA_CBS, 2028: PARCELA_CBS };
let base = null;
const $ = (id) => document.getElementById(id);

function el(tag, texto, classe) {
  const n = document.createElement(tag);
  if (classe) n.className = classe;
  if (texto != null) n.textContent = texto;
  return n;
}
function norm(s) {
  return s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
}
function confirmados() {
  return base.registros.filter((r) => r.status === "confirmada");
}
function mostrar(itens, vazio) {
  const box = $("resultado");
  box.replaceChildren();
  if (!itens.length) {
    box.append(el("p", vazio, "nota"));
    return;
  }
  for (const r of itens) {
    const card = el("article", null, "lancamento");
    card.append(el("h4", r.titulo));
    card.append(el("p", r.resumo));
    const fonte = el("p", null, "lancamento-fonte");
    fonte.append(document.createTextNode("Fonte: " + r.fonte_nome + " · " + r.fonte_data + " · base " + r.versao + " · "));
    // Só https vira link (defesa no cliente: a demo lê o JSON direto).
    if (typeof r.fonte_url === "string" && /^https:\/\//.test(r.fonte_url)) {
      const a = el("a", "abrir fonte");
      a.href = r.fonte_url;
      a.rel = "noopener noreferrer";
      fonte.append(a);
    } else {
      fonte.append(document.createTextNode("fonte sem link https"));
    }
    card.append(fonte);
    box.append(card);
  }
}
function mostrarTexto(titulo, linhas) {
  const box = $("resultado");
  box.replaceChildren();
  const card = el("article", null, "lancamento");
  card.append(el("h4", titulo));
  for (const linha of linhas) card.append(el("p", linha));
  box.append(card);
}
function buscar() {
  const termo = norm($("busca").value.trim());
  if (!termo || !base) return;
  const achados = confirmados().filter((r) =>
    norm(r.titulo + " " + r.resumo + " " + (r.temas || []).join(" ")).includes(termo)
  );
  mostrar(achados.slice(0, 10), "Nada confirmado para esse termo na base atual.");
}
function moeda(v) {
  return v.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}
function das() {
  const atividade = $("atividade").value;
  const ano = Number($("ano").value);
  const parcelas = PARCELAS[ano];
  if (!parcelas) {
    mostrarTexto("DAS do MEI em " + ano + ", a_verificar", [
      "As parcelas fixas de " + ano + " não estão confirmadas nas fontes desta base (a partilha muda ano a ano até 2033). Nenhum total é afirmado para este ano.",
    ]);
    return;
  }
  const aliquota = atividade === "transportador_cargas" ? 0.12 : 0.05;
  let fixas = parcelas.cbs + parcelas.ibs;
  if (atividade !== "servicos") fixas += parcelas.icms;
  if (atividade !== "comercio_industria") fixas += parcelas.iss;
  const linhas = [
    "Parcelas fixas confirmadas: " + moeda(fixas) + " (ICMS/ISS por atividade" + (parcelas.cbs ? " + CBS R$ 0,994 + IBS R$ 0,006" : "") + ").",
    "INSS: " + Math.round(aliquota * 100) + "% do salário mínimo do ano. Vencimento: dia 20 do mês seguinte.",
  ];
  if (ano === 2026) {
    const inss = Math.round(1621 * aliquota * 100) / 100;
    linhas.push("Total confirmado de 2026: " + moeda(inss + fixas) + " (INSS " + moeda(inss) + ").");
  } else if (ano === 2027) {
    const inss = Math.round(1743 * aliquota * 100) / 100;
    linhas.push("PROJEÇÃO não oficial (salário mínimo projetado de R$ 1.743, sem decreto): total de " + moeda(inss + fixas) + ". Não apresente como valor oficial.");
  } else {
    linhas.push("O INSS de 2028 depende do salário mínimo de 2028, ainda inexistente, sem total afirmado.");
  }
  mostrarTexto("DAS do MEI em " + ano, linhas);
}
function prazos() {
  if (!base) return;
  mostrar(confirmados().filter((r) => r.categoria === "prazo"), "Sem prazos na base.");
}
const TITULOS_ABA = { busca: "Buscar regra no Simples Nacional: simples-mcp", das: "DAS do MEI: simples-mcp", prazos: "Prazos do Simples Nacional: simples-mcp" };
function ativarAba(nome) {
  document.title = TITULOS_ABA[nome];
  for (const n of ["busca", "das", "prazos"]) {
    $("aba-" + n).classList.toggle("ativa", n === nome);
    $("aba-" + n).setAttribute("aria-selected", n === nome ? "true" : "false");
    $("painel-" + n).classList.toggle("oculto", n !== nome);
  }
}
async function iniciar() {
  const grade = $("grade-ferramentas");
  grade.replaceChildren();
  for (const [nome, desc] of FERRAMENTAS) {
    const card = el("li", null, "linha-indice");
    card.append(el("code", nome));
    card.append(el("p", desc));
    grade.append(card);
  }
  for (const n of ["busca", "das", "prazos"]) {
    $("aba-" + n).addEventListener("click", () => ativarAba(n));
  }
  $("btn-busca").addEventListener("click", buscar);
  $("busca").addEventListener("input", buscar);
  $("btn-das").addEventListener("click", das);
  $("btn-prazos").addEventListener("click", prazos);
  try {
    const resp = await fetch("data/snapshot.json");
    if (!resp.ok) throw new Error("snapshot indisponível");
    base = await resp.json();
  } catch {
    const box = $("resultado");
    box.replaceChildren();
    const erro = el("div", null, "estado-erro");
    erro.setAttribute("data-estado", "erro");
    erro.setAttribute("role", "alert");
    erro.append(el("p", "Erro: não foi possível carregar a base do Simples Nacional. Nenhuma regra é afirmada sem a base, tente de novo."));
    const botao = el("button", "Tentar carregar de novo", "botao botao-verde");
    botao.type = "button";
    botao.addEventListener("click", () => { erro.remove(); iniciar(); });
    erro.append(botao);
    box.append(erro);
    return;
  }
  $("num-confirmados").textContent = String(confirmados().length);
  $("num-versao").textContent = base.versao;
  $("rodape-versao").textContent = base.versao;
  const dias = Math.ceil((new Date("2026-12-20T23:59:59-03:00") - new Date()) / 86400000);
  $("num-dias").textContent = dias >= 0 ? String(dias) : "vencido";
  $("busca").value = "regime de caixa";
  buscar();
}
iniciar();
