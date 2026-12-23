"""Testes da API — a ponte HTTP.

Usam o `TestClient` do FastAPI: ele chama a aplicação direto, sem subir um
servidor. Cada teste ganha um banco temporário, longe do `guilda.db` de
verdade.
"""

import pytest
from fastapi.testclient import TestClient

import api
import repositorio_sqlite


@pytest.fixture
def cliente(tmp_path, monkeypatch):
    """Um cliente HTTP apontado para um banco vazio e temporário."""
    monkeypatch.setattr(repositorio_sqlite, "BANCO", tmp_path / "guilda.db")
    return TestClient(api.app)


def test_listar_herois_de_uma_guilda_vazia(cliente):
    resposta = cliente.get("/herois")
    assert resposta.status_code == 200
    assert resposta.json() == []


def test_criar_heroi_devolve_201_e_o_id(cliente):
    resposta = cliente.post("/herois", json={"nome": "Aldric", "classe": "Mago", "nivel": 42})
    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["nome"] == "Aldric"
    assert corpo["id"] is not None


def test_buscar_heroi_por_id(cliente):
    criado = cliente.post("/herois", json={"nome": "Aldric", "classe": "Mago", "nivel": 42}).json()

    resposta = cliente.get(f"/herois/{criado['id']}")

    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Aldric"


def test_buscar_heroi_inexistente_devolve_404(cliente):
    resposta = cliente.get("/herois/999")
    assert resposta.status_code == 404


def test_atualizar_heroi(cliente):
    criado = cliente.post("/herois", json={"nome": "Aldric", "classe": "Mago", "nivel": 42}).json()

    resposta = cliente.put(
        f"/herois/{criado['id']}",
        json={"nome": "Aldric", "classe": "Mago", "nivel": 50},
    )

    assert resposta.status_code == 200
    assert resposta.json()["nivel"] == 50


def test_atualizar_heroi_inexistente_devolve_404(cliente):
    resposta = cliente.put("/herois/999", json={"nome": "X", "classe": "Y", "nivel": 1})
    assert resposta.status_code == 404


def test_remover_heroi_devolve_204(cliente):
    criado = cliente.post("/herois", json={"nome": "Aldric", "classe": "Mago", "nivel": 42}).json()

    assert cliente.delete(f"/herois/{criado['id']}").status_code == 204
    assert cliente.get(f"/herois/{criado['id']}").status_code == 404


def test_remover_heroi_inexistente_devolve_404(cliente):
    assert cliente.delete("/herois/999").status_code == 404


def test_criar_heroi_invalido_devolve_422(cliente):
    resposta = cliente.post("/herois", json={"nome": "Sem nivel"})
    assert resposta.status_code == 422
