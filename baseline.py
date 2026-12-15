"""Congela o que o programa responde hoje, antes da Forja do Ato III.

Roda todos os comandos com os mesmos dados e grava saída, erro e código de
saída em baseline.txt. No fim do Ato III, roda de novo: se o arquivo não mudou,
o comportamento do programa também não mudou.

Uso (da raiz do repositório): python baseline.py
"""

import os
import subprocess
import sys

from heroi import Heroi
from repositorio_sqlite import BANCO, RepositorioSqlite

# Os dados de teste ficam aqui, e não no herois.json: o baseline precisa ser
# reproduzível — os mesmos heróis em toda execução.
DADOS = [
    {"nome": "Aldric", "classe": "Mago", "nivel": 42},
    {"nome": "Bryn", "classe": "Ladino", "nivel": 17},
    {"nome": "Cedric", "classe": "Mago", "nivel": 60},
    {"nome": "Dara", "classe": "Clérigo", "nivel": 8},
]

COM_HEROIS = [
    (["listar"], None),
    (["buscar", "--nome", "Aldric"], None),
    (["buscar", "--nome", "Ninguem"], None),
    (["filtrar", "--classe", "Mago"], None),
    (["filtrar", "--classe", "Bárbaro"], None),
    (["numeros"], None),
    (["cadastrar", "--nome", "Elga", "--classe", "Clérigo", "--nivel", "5"], None),
    (["listar"], None),
    (["numeros"], None),
    (["buscar"], None),  # falta o --nome: o argparse recusa
    (["cadastrar", "--nome", "X", "--classe", "Mago", "--nivel", "abc"], None),
    (["--help"], None),
    ([], "sair\n"),  # o menu: a entrada "sair" faz ele terminar
    # T3: entradas de menu que não são o que o programa espera.
    ([], "voar\nsair\n"),  # opção que não existe
    ([], "cadastrar\nGrimm\nBárbaro\nabc\n5\nlistar\nsair\n"),  # letra no nível
    # Achado no T5: nome e classe digitados com espaço no fim, e depois
    # uma busca/filtro que não acha mas tem um parecido.
    ([], 'cadastrar\nDavid \nMago \n10\nbuscar\nDavid\nfiltrar\nmago\nsair\n'),
]

# A guilda vazia é onde vivem as cláusulas de guarda: cada comando tem que falar.
VAZIA = [
    (["listar"], None),
    (["filtrar", "--classe", "Mago"], None),
    (["numeros"], None),
    (["buscar", "--nome", "Aldric"], None),
]

# Caso da Issue #44: todos os níveis em zero ou abaixo, e o programa
# escolhia o mais forte comparando contra um valor inicial de 0 — que
# nenhum deles supera.
NEGATIVOS = [
    {"nome": "Grimm", "classe": "Bárbaro", "nivel": -3},
    {"nome": "Ivy", "classe": "Clérigo", "nivel": 0},
]

COMANDOS_NEGATIVOS = [
    (["listar"], None),
    (["numeros"], None),
]

CENARIOS = [
    ("guilda com heróis", DADOS, COM_HEROIS),
    ("guilda vazia", [], VAZIA),
    ("guilda com níveis zero ou negativos", NEGATIVOS, COMANDOS_NEGATIVOS),
]

# Os sete pergaminhos defeituosos do T2 saíram daqui: eles testavam o
# RepositorioJson, e o programa agora usa o banco. Viraram um teste da
# classe, em testes_do_pergaminho.py.


def rodar(comando: list, entrada: str | None) -> subprocess.CompletedProcess:
    """Roda o programa com o comando pedido e devolve o processo terminado."""
    ambiente = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(
        [sys.executable, "main.py"] + comando,
        input=entrada,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ambiente,
    )


def escrever_herois(herois: list) -> None:
    """Grava a lista no banco — a mesma fonte que o programa lê."""
    objetos = [Heroi(h["nome"], h["classe"], h["nivel"]) for h in herois]
    RepositorioSqlite().salvar(objetos)


def main() -> None:
    """Grava o baseline e devolve o banco do autor ao que era."""
    original = BANCO.read_bytes() if BANCO.exists() else None
    try:
        with open("baseline.txt", "w", encoding="utf-8") as saida:
            for nome, dados, comandos in CENARIOS:
                escrever_herois(dados)
                saida.write(f"=== {nome} ===\n\n")
                for comando, entrada in comandos:
                    processo = rodar(comando, entrada)
                    saida.write(f"$ python main.py {' '.join(comando)}".rstrip() + "\n")
                    saida.write(processo.stdout)
                    if processo.stderr:
                        saida.write("[erro]\n" + processo.stderr)
                    saida.write(f"[código de saída: {processo.returncode}]\n\n")
    finally:
        if original is None:
            BANCO.unlink(missing_ok=True)
        else:
            BANCO.write_bytes(original)


if __name__ == "__main__":
    main()
