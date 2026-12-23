"""RepositorioSqlite — guarda os heróis num banco SQLite.

Cumpre o mesmo contrato do `RepositorioJson`: `carregar()` devolve
(lista de Heroi, aviso) e `salvar(herois)` grava a lista inteira.

Duas decisões de desenho:

1. O `salvar` **limpa e reescreve** as três tabelas — mas preserva o `id` de
   quem já tinha: o herói que vem com `id` é regravado com o mesmo número, e
   só o herói novo recebe um id gerado pelo banco. A identidade não muda a
   cada gravação.
2. Se o banco não existir, ele é **criado vazio** a partir do `schema.sql` — sem
   aviso. Um banco vazio é uma estrutura nova, não um dado perdido.
"""

import sqlite3
from pathlib import Path

from heroi import Heroi
from missao import Missao
from repositorio import PergaminhoInvalido, Repositorio, validar_heroi, validar_missao

BASE = Path(__file__).parent
BANCO = BASE / "guilda.db"
SCHEMA = BASE / "schema.sql"


class RepositorioSqlite(Repositorio):
    """Guarda os heróis num banco SQLite com três tabelas."""

    def __init__(self, caminho: Path | None = None):
        self.caminho = Path(caminho) if caminho else BANCO
        self._garantir_schema()

    def _conectar(self) -> sqlite3.Connection:
        """Abre a conexão já com as chaves estrangeiras ligadas."""
        con = sqlite3.connect(self.caminho)
        con.execute("PRAGMA foreign_keys = ON")
        return con

    def _garantir_schema(self) -> None:
        """Cria as tabelas se o banco ainda estiver vazio."""
        con = self._conectar()
        try:
            existe = con.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'heroi'"
            ).fetchone()
            if existe is None:
                con.executescript(SCHEMA.read_text(encoding="utf-8"))
        finally:
            con.close()

    def carregar(self) -> tuple[list, str | None]:
        """Lê o banco e devolve (lista de Heroi, aviso)."""
        con = self._conectar()
        try:
            linhas = con.execute(
                "SELECT id, nome, classe, nivel FROM heroi ORDER BY id"
            ).fetchall()

            herois = []
            for heroi_id, nome, classe, nivel in linhas:
                validar_heroi(nome, classe, nivel)
                missoes = []
                for nome_missao, dificuldade in con.execute(
                    "SELECT m.nome, m.dificuldade"
                    " FROM heroi_missao hm"
                    " JOIN missao m ON m.id = hm.missao_id"
                    " WHERE hm.heroi_id = ?"
                    " ORDER BY m.id",
                    (heroi_id,),
                ):
                    validar_missao(nome_missao, dificuldade)
                    missoes.append(Missao(nome_missao, dificuldade))
                herois.append(Heroi(nome, classe, nivel, missoes, id=heroi_id))
            return herois, None
        except PergaminhoInvalido as erro:
            return [], f"O banco tem um herói com defeito ({erro}) — a guilda começa vazia."
        except sqlite3.DatabaseError as erro:
            return [], f"O banco não pôde ser lido ({erro}) — a guilda começa vazia."
        finally:
            con.close()

    def salvar(self, herois: list) -> None:
        """Limpa as tabelas e reescreve tudo com a lista que chegou."""
        con = self._conectar()
        try:
            with con:  # transação: ou grava tudo, ou não grava nada
                con.execute("DELETE FROM heroi_missao")
                con.execute("DELETE FROM missao")
                con.execute("DELETE FROM heroi")

                for heroi in herois:
                    if heroi.id is None:
                        # Herói novo: o banco gera o id, e ele fica guardado
                        # no próprio objeto.
                        cursor = con.execute(
                            "INSERT INTO heroi (nome, classe, nivel) VALUES (?, ?, ?)",
                            (heroi.nome, heroi.classe, heroi.nivel),
                        )
                        heroi.id = cursor.lastrowid
                    else:
                        # Herói que já existia: regrava com o MESMO id — a
                        # identidade não pode mudar a cada gravação.
                        con.execute(
                            "INSERT INTO heroi (id, nome, classe, nivel) VALUES (?, ?, ?, ?)",
                            (heroi.id, heroi.nome, heroi.classe, heroi.nivel),
                        )
                    heroi_id = heroi.id

                    for missao in heroi.missoes:
                        missao_id = self._achar_ou_criar_missao(con, missao)
                        con.execute(
                            "INSERT OR IGNORE INTO heroi_missao (heroi_id, missao_id)"
                            " VALUES (?, ?)",
                            (heroi_id, missao_id),
                        )
        finally:
            con.close()

    def _achar_ou_criar_missao(self, con: sqlite3.Connection, missao: Missao) -> int:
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
