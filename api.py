"""api.py — a ponte: a guilda como serviço HTTP.

Rodar:  uvicorn api:app --reload
Docs:   http://127.0.0.1:8000/docs

A API não tem regra de negócio: ela só chama a Guilda, igual a CLI. Toda a
regra mora no domínio (guilda.py, heroi.py, relatorios.py).
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

from guilda import Guilda
from heroi import Heroi
from repositorio_sqlite import RepositorioSqlite

app = FastAPI(title="Codice da Guilda", version="1.0")


def pegar_guilda() -> Guilda:
    """Abre a guilda — carrega os heróis do banco."""
    return Guilda(RepositorioSqlite())


class HeroiEntrada(BaseModel):
    """O corpo que a API aceita para criar ou atualizar um herói."""

    nome: str = Field(min_length=1)
    classe: str = Field(min_length=1)
    nivel: int


def para_resposta(heroi: Heroi) -> dict:
    """Transforma um Heroi no dicionário que a API devolve."""
    return {
        "id": heroi.id,
        "nome": heroi.nome,
        "classe": heroi.classe,
        "nivel": heroi.nivel,
    }


@app.get("/herois")
def listar_herois():
    """Lista todos os heróis da guilda."""
    return [para_resposta(h) for h in pegar_guilda().listar()]


@app.post("/herois", status_code=status.HTTP_201_CREATED)
def criar_heroi(dados: HeroiEntrada):
    """Cria um herói e devolve o herói com o id novo."""
    guilda = pegar_guilda()
    heroi = Heroi(dados.nome, dados.classe, dados.nivel)
    guilda.cadastrar(heroi)
    return para_resposta(heroi)


@app.get("/herois/{heroi_id}")
def buscar_heroi(heroi_id: int):
    """Devolve um herói pelo id, ou 404."""
    heroi = pegar_guilda().buscar_por_id(heroi_id)
    if heroi is None:
        raise HTTPException(status_code=404, detail="Herói não encontrado")
    return para_resposta(heroi)


@app.put("/herois/{heroi_id}")
def atualizar_heroi(heroi_id: int, dados: HeroiEntrada):
    """Troca os dados de um herói, ou 404."""
    heroi = pegar_guilda().atualizar(heroi_id, dados.nome, dados.classe, dados.nivel)
    if heroi is None:
        raise HTTPException(status_code=404, detail="Herói não encontrado")
    return para_resposta(heroi)


@app.delete("/herois/{heroi_id}", status_code=status.HTTP_204_NO_CONTENT)
def remover_heroi(heroi_id: int):
    """Apaga um herói, ou 404."""
    if not pegar_guilda().remover(heroi_id):
        raise HTTPException(status_code=404, detail="Herói não encontrado")
