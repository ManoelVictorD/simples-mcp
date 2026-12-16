#!/usr/bin/env python3
"""mutation_check.py — elevação onda 2 (16/12/2026): mutação dirigida.
Mutantes nomeados em cópias temporárias; a suíte alvo mata cada um."""

import os
import shutil
import subprocess
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COPIAR = ["src", "tests", "data", "docs", "pyproject.toml"]
TEST_CMD = [
    sys.executable,
    "-m",
    "pytest",
    "-q",
    "-p",
    "no:cacheprovider",
    "tests/test_elevacao.py",
    "tests/test_tools.py",
]
MUTANTES = [
    (
        "src/simples_mcp/sanitize.py",
        'lines.append("> " + line)',
        "lines.append(line)",
        "instrução injetada sem citação",
    ),
    (
        "src/simples_mcp/snapshot.py",
        'self.confirmados = [r for r in self.registros if r["status"] == "confirmada"]',
        "self.confirmados = list(self.registros)",
        "a_verificar entra como fato",
    ),
]


def main():
    vivos = []
    for arquivo, original, mutado, descricao in MUTANTES:
        with tempfile.TemporaryDirectory() as tmp:
            for nome in COPIAR:
                origem = os.path.join(RAIZ, nome)
                if os.path.isdir(origem):
                    shutil.copytree(
                        origem, os.path.join(tmp, nome), ignore=shutil.ignore_patterns("__pycache__", "node_modules")
                    )
                elif os.path.exists(origem):
                    shutil.copy(origem, os.path.join(tmp, nome))
            alvo = os.path.join(tmp, arquivo)
            fonte = open(alvo, encoding="utf-8").read()
            if original not in fonte:
                print(f"ERRO: trecho não encontrado em {arquivo}: {original!r}")
                return 2
            open(alvo, "w", encoding="utf-8").write(fonte.replace(original, mutado, 1))
            env = dict(os.environ, PYTHONPATH=os.path.join(tmp, "src"))
            proc = subprocess.run(  # noqa: S603 — comando fixo versionado, sem entrada externa
                TEST_CMD, cwd=tmp, capture_output=True, text=True, timeout=600, env=env, check=False
            )
            morto = proc.returncode != 0
            print(f"{'MORTO' if morto else 'VIVO '} — {descricao}")
            if not morto:
                vivos.append(descricao)
    if vivos:
        print(f"FALHA: {len(vivos)} mutante(s) vivo(s).")
        return 1
    print(f"OK: {len(MUTANTES)}/{len(MUTANTES)} mutantes mortos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
