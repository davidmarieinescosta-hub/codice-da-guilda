"""Um repositório que guarda os heróis só na memória — um dublê de teste.

**O programa não usa esta classe.** Ela existe para provar uma coisa só: que a
`Guilda` não depende de arquivo. Trocando `RepositorioJson` por este aqui no
`main.py`, o programa roda igual — só que nada persiste entre uma execução e outra.

Foi assim que o Ato IV começou: antes de escrever SQL, o teste da costura provou
que trocar o repositório no `main.py` é mesmo uma linha. O `RepositorioSqlite`
entra do mesmo jeito.
"""

from repositorio import Repositorio


class RepositorioMemoria(Repositorio):
    """Guarda os heróis numa lista, sem tocar em arquivo."""

    def __init__(self):
        self.herois = []
        self.proximo_id = 1

    def carregar(self) -> tuple[list, str | None]:
        """Devolve (lista, aviso) — nunca há aviso, porque não há arquivo."""
        return self.herois, None

    def salvar(self, herois: list) -> None:
        """Guarda a lista e dá id a quem ainda não tem — como o banco faria."""
        self.herois = herois
        for heroi in herois:
            if heroi.id is None:
                heroi.id = self.proximo_id
                self.proximo_id += 1
