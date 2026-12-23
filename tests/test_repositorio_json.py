import pytest

from repositorio import RepositorioJson

PERGAMINHOS_DEFEITUOSOS = [
    ("zero bytes", ""),
    ("null", "null"),
    ("chaves vazias", "{}"),
    ("dicionário com conteúdo", '{"Aldric": 42}'),
    ("herói sem nível", '[{"nome": "Aldric", "classe": "Mago", "nivel": 42}, {"nome": "Bryn", "classe": "Ladino"}]'),
    ("nível como texto", '[{"nome": "Aldric", "classe": "Mago", "nivel": "10"}]'),
    ("missão incompleta", '[{"nome": "Aldric", "classe": "Mago", "nivel": 42, "missoes": [{"nome": "Caçar o dragão"}]}]'),
]


@pytest.mark.parametrize("nome,conteudo", PERGAMINHOS_DEFEITUOSOS)
def test_pergaminho_defeituoso_e_recusado(nome, conteudo, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "herois.json").write_text(conteudo, encoding="utf-8")

    herois, aviso = RepositorioJson().carregar()

    assert herois == []
    assert aviso is not None