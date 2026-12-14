import json
from abc import ABC, abstractmethod

from heroi import Heroi
from missao import Missao


class PergaminhoInvalido(Exception):
    """Um herói do pergaminho não tem a forma que o programa espera."""


def validar_heroi(nome, classe, nivel) -> None:
    """Levanta PergaminhoInvalido se um campo obrigatório do herói não serve.

    Fica aqui, e não dentro de um repositório, porque as duas fontes — o JSON
    e o banco — precisam da mesma regra. Se ela morasse num só, o outro
    repositório aceitaria o que este recusa.
    """
    for campo, valor in (("nome", nome), ("classe", classe), ("nivel", nivel)):
        if valor is None:
            raise PergaminhoInvalido(f"herói sem o campo '{campo}'")
    if not isinstance(nivel, int):
        raise PergaminhoInvalido("o campo 'nivel' não é um número")


def validar_missao(nome, dificuldade) -> None:
    """Levanta PergaminhoInvalido se a missão estiver incompleta."""
    if nome is None or dificuldade is None:
        raise PergaminhoInvalido("uma missão do herói está incompleta")


class Repositorio(ABC):
    """O contrato de quem guarda e carrega heróis."""

    @abstractmethod
    def carregar(self) -> tuple[list, str | None]:
        """Devolve (lista de heróis, aviso)."""

    @abstractmethod
    def salvar(self, herois: list) -> None:
        """Grava a lista de heróis."""


class RepositorioJson(Repositorio):
    """Guarda os heróis num arquivo JSON."""

    def salvar(self, herois: list) -> None:
        """Grava a lista de heróis no arquivo."""
        dicionarios = [self._para_dicionario(h) for h in herois]
        with open("herois.json", "w", encoding="utf-8") as arquivo:
            json.dump(dicionarios, arquivo, indent=2, ensure_ascii=False)

    def carregar(self) -> tuple[list, str | None]:
        """Carrega os heróis do pergaminho e devolve (lista, aviso)."""
        try:
            with open("herois.json", "r", encoding="utf-8") as arquivo:
                dicionarios = json.load(arquivo)
        except FileNotFoundError:
            return [], "Nenhum pergaminho encontrado — a guilda começa vazia."
        except json.JSONDecodeError:
            return [], "O pergaminho está rasgado — a guilda começa vazia."
        if not isinstance(dicionarios, list):
            return [], "O pergaminho não é uma lista de heróis — a guilda começa vazia."

        try:
            return [self._para_heroi(d) for d in dicionarios], None
        except PergaminhoInvalido as erro:
            return [], f"O pergaminho tem um herói com defeito ({erro}) — a guilda começa vazia."

    def _para_dicionario(self, heroi: Heroi) -> dict:
        """Transforma um Heroi no dicionário que vai para o JSON."""
        missoes = []
        for missao in heroi.missoes:
            missoes.append({"nome": missao.nome, "dificuldade": missao.dificuldade})
        return {
            "nome": heroi.nome,
            "classe": heroi.classe,
            "nivel": heroi.nivel,
            "missoes": missoes,
        }

    def _para_heroi(self, dicionario: dict) -> Heroi:
        """Transforma um dicionário do JSON num Heroi."""
        if not isinstance(dicionario, dict):
            raise PergaminhoInvalido("um item do pergaminho não é um herói")

        validar_heroi(dicionario.get("nome"), dicionario.get("classe"), dicionario.get("nivel"))

        missoes = []
        for uma_missao in dicionario.get("missoes", []):
            if not isinstance(uma_missao, dict):
                raise PergaminhoInvalido("uma missão do herói não é um objeto")
            validar_missao(uma_missao.get("nome"), uma_missao.get("dificuldade"))
            missoes.append(Missao(uma_missao["nome"], uma_missao["dificuldade"]))
        return Heroi(
            dicionario["nome"],
            dicionario["classe"],
            dicionario["nivel"],
            missoes,
        )

