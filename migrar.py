"""migrar.py — leva os heróis do `herois.json` para o banco da guilda.

Roda uma vez, a partir da raiz do projeto:

    python migrar.py

O banco `guilda.db` é **gerado** — o script apaga o antigo e cria do zero a
partir do `schema.sql`. Nunca edite o `guilda.db` à mão: ele é o resultado.

A regra da deduplicação: uma missão é a mesma quando **nome e dificuldade**
batem. Só isso se junta; o que difere em qualquer um dos dois vira outra
missão. Juntar o que difere seria o banco inventando que são a mesma coisa.
"""

import sqlite3
from pathlib import Path

from repositorio import RepositorioJson

BASE = Path(__file__).parent
BANCO = BASE / "guilda.db"
SCHEMA = BASE / "schema.sql"


def achar_ou_criar_missao(con: sqlite3.Connection, missao) -> int:
    """Devolve a id da missão, criando-a se ainda não existir."""
    linha = con.execute(
        "SELECT id FROM missao WHERE nome = ? AND dificuldade = ?",
        (missao.nome, missao.dificuldade),
    ).fetchone()
    if linha is not None:
        return linha[0]
    cursor = con.execute(
        "INSERT INTO missao (nome, dificuldade) VALUES (?, ?)",
        (missao.nome, missao.dificuldade),
    )
    return cursor.lastrowid


def migrar() -> None:
    """Lê o pergaminho, recria o banco e copia tudo."""
    herois, aviso = RepositorioJson().carregar()
    if aviso is not None:
        print(f"aviso do pergaminho: {aviso}")
        print("a migração segue com o que foi possível carregar.")

    if BANCO.exists():
        BANCO.unlink()
        print("banco antigo apagado — ele será recriado do schema.sql")

    con = sqlite3.connect(BANCO)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript(SCHEMA.read_text(encoding="utf-8"))

    vinculos = 0
    missoes_do_json = 0

    for heroi in herois:
        cursor = con.execute(
            "INSERT INTO heroi (nome, classe, nivel) VALUES (?, ?, ?)",
            (heroi.nome, heroi.classe, heroi.nivel),
        )
        heroi_id = cursor.lastrowid

        for missao in heroi.missoes:
            missoes_do_json += 1
            missao_id = achar_ou_criar_missao(con, missao)
            con.execute(
                "INSERT OR IGNORE INTO heroi_missao (heroi_id, missao_id) VALUES (?, ?)",
                (heroi_id, missao_id),
            )
            vinculos += 1

    con.commit()

    no_banco_herois = con.execute("SELECT COUNT(*) FROM heroi").fetchone()[0]
    no_banco_missoes = con.execute("SELECT COUNT(*) FROM missao").fetchone()[0]
    no_banco_vinculos = con.execute("SELECT COUNT(*) FROM heroi_missao").fetchone()[0]
    con.close()

    print()
    print(f"heróis no JSON:  {len(herois)}   -> no banco: {no_banco_herois}")
    print(f"missões no JSON: {missoes_do_json}   -> no banco: {no_banco_missoes}")
    print(f"vínculos gravados: {no_banco_vinculos}")

    if no_banco_herois != len(herois):
        print("ATENÇÃO: o número de heróis não bate — algum registro se perdeu.")
    elif no_banco_vinculos < vinculos:
        print("ATENÇÃO: havia missões repetidas no mesmo herói e os pares se juntaram.")
    else:
        print("nenhum registro perdido.")


if __name__ == "__main__":
    migrar()
